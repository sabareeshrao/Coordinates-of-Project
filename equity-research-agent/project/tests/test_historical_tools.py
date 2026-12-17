"""Real pinned fictional source records; controlled live SDK/transport failures only."""
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from data_contracts import canonical_json, raw_at
from historical_tools import (FINANCIAL_FIELDS, HistoricalTools, FinancialHistory, PriceHistory,
    PriceWindow, TickerRef, align_price_history)
from provider_adapters import FixtureAdapter, row, LiveAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy, make_capture, ProviderFailure
from provider_gateway import ProviderGateway
from test_provider_boundary import InlineRunner, AS_OF, rq, live_rq, grant_for

WINDOW=PriceWindow(start=date(2025,12,31),end=date(2026,11,30))


@pytest.fixture(scope="module")
def adapter():
    return FixtureAdapter.from_generated()


@pytest.fixture(autouse=True)
def forbid_network(monkeypatch):
    import socket
    def forbidden(*a,**k): raise AssertionError("Network forbidden")
    monkeypatch.setattr(socket.socket,"connect",forbidden)
    monkeypatch.setattr(socket,"create_connection",forbidden)


@pytest.fixture
def tools(tmp_path,adapter):
    policy=RuntimePolicy(backoff_seconds=0)
    return HistoricalTools(ProviderGateway(policy=policy,fixture=adapter,
        cache=DiskCache(policy,tmp_path),runner=InlineRunner()))


def codes(history):
    return {i.code for i in history.issues}


def quantities(history,metric):
    return tuple(next(o.quantity.amount if o.quantity else None for o in s.observations if o.context.metric==metric)
                 for s in history.statements)


def assert_original(bundle,observations):
    actual={o.observation_id:o for o in bundle.observations}
    payloads={p.payload_id:p for p in bundle.payloads}
    for obs in observations:
        assert actual[obs.observation_id]==obs
        source=raw_at(payloads[obs.payload_id],obs.source_pointer)
        assert Decimal(source)==obs.quantity.amount if obs.quantity else source is None


@pytest.mark.parametrize("symbol,revenue", [
    ("ALPHA",("100","120","144","172.8","207.36")),
    ("GAMMA",("120","110","100","90","85")),
])
def test_five_complete_annual_statements(tools,adapter,symbol,revenue):
    result=tools.get_financials("DEMO-"+symbol)
    assert result.status=="complete" and len(result.allowed_observation_ids)==25
    assert quantities(result,"revenue")==tuple(map(Decimal,revenue))
    assert tuple(s.period.end.year for s in result.statements)==(2021,2022,2023,2024,2025)
    assert result.reporting_currency=="USD" and result.audit.request.currency=="USD"
    for s in result.statements:
        assert s.published_at.date()==s.period.end+timedelta(days=60)
        assert tuple(o.context.metric for o in s.observations)==FINANCIAL_FIELDS
        assert_original(adapter.bundle,s.observations)
    assert result.business in adapter.bundle.businesses
    assert FinancialHistory.model_validate_json(result.model_dump_json())==result
    if symbol=="GAMMA":
        assert quantities(result,"net_income")[-1]==-5
        assert quantities(result,"ebitda")[-1]==-2


def test_partial_negative_zero_noncalendar_and_currency(tools,adapter):
    beta=tools.get_financials("DEMO-BETA")
    assert beta.status=="partial" and quantities(beta,"net_income")[2] is None
    assert quantities(beta,"operating_income")[-1]==0 and len(beta.allowed_observation_ids)==24
    assert "missing_financial_field" in codes(beta)
    delta=tools.get_financials("DEMO-DELTA")
    assert len(delta.statements)==3 and "short_annual_history" in codes(delta)
    echo=tools.get_financials("DEMO-ECHO")
    assert len(echo.statements)==5 and echo.reporting_currency=="EUR"
    assert all(s.period.end.month==6 and s.period.start.month==7 for s in echo.statements)
    assert "stale_fiscal_coverage" in codes(echo)
    for r in (beta,delta,echo):
        assert_original(adapter.bundle,[o for s in r.statements for o in s.observations])


def test_split_dividend_and_alignment(tools,adapter):
    alpha=tools.get_price_history("DEMO-ALPHA",WINDOW)
    raw=tools.get_price_history("DEMO-ALPHA",WINDOW,adjustment="unadjusted")
    benchmark=tools.get_price_history("DEMO-USINDEX",WINDOW)
    assert tuple(o.quantity.amount for o in alpha.observations)==(50,55,55,60,70)
    assert tuple(o.quantity.amount for o in raw.observations)==(100,110,55,60,70)
    assert tuple(o.quantity.amount for o in benchmark.observations)==(100,105,110,115,120)
    assert {a.kind:a.quantity.amount for a in alpha.actions}=={"split":Decimal(2),"dividend":Decimal(".5")}
    assert all(a in adapter.bundle.actions for a in alpha.actions)
    assert "raw_close_crosses_split" in codes(raw)
    assert alpha.return_basis=="price_only" and raw.return_basis=="raw_close_not_split_safe"
    assert PriceHistory.model_validate_json(alpha.model_dump_json())==alpha
    for r in (alpha,raw,benchmark): assert_original(adapter.bundle,r.observations)
    aligned=align_price_history(alpha,benchmark)
    assert aligned.status=="comparable" and len(aligned.pairs)==5
    assert tuple(p.target_observation_id for p in aligned.pairs)==alpha.allowed_observation_ids
    assert tuple(p.benchmark_observation_id for p in aligned.pairs)==benchmark.allowed_observation_ids
    assert align_price_history(raw,benchmark).status=="incompatible"
    assert align_price_history(raw,tools.get_price_history("DEMO-USINDEX",WINDOW,adjustment="unadjusted")).status=="incompatible"
    assert "sparse_or_gapped_dates" in codes(alpha)


def test_missing_price_not_interpolated_and_no_cross_currency(tools,adapter):
    delta=tools.get_price_history("DEMO-DELTA",WINDOW)
    bench=tools.get_price_history("DEMO-USINDEX",WINDOW)
    assert "missing_quote" in codes(delta) and len(delta.allowed_observation_ids)==4
    assert delta.observations[2].quantity is None
    assert_original(adapter.bundle,delta.observations)
    alignment=align_price_history(delta,bench)
    assert alignment.status=="comparable" and len(alignment.pairs)==4
    assert alignment.benchmark_only_dates==(date(2026,6,30),)
    euro=tools.get_price_history("DEMO-ECHO",WINDOW)
    assert align_price_history(euro,bench).status=="incompatible"
    assert align_price_history(euro,tools.get_price_history("DEMO-EUINDEX",WINDOW)).status=="comparable"


def test_window_limits_nontrading_and_stale(tools):
    r=tools.get_price_history("DEMO-ALPHA",PriceWindow(start=date(2026,9,27),end=date(2026,11,15)))
    assert {"nontrading_window_boundary","stale_last_quote","insufficient_quotes"}<=codes(r)
    assert len(r.allowed_observation_ids)==1
    no=tools.get_price_history("DEMO-ALPHA",PriceWindow(start=date(2026,10,3),end=date(2026,10,4)))
    assert no.status=="unavailable" and not no.allowed_observation_ids
    assert "nontrading_window_boundary" in codes(no)
    with pytest.raises(ValueError): tools.get_price_history("DEMO-ALPHA","1d")
    with pytest.raises(ValueError): tools.get_price_history("DEMO-ALPHA",WINDOW,adjustment="split_dividend_adjusted")
    with pytest.raises(ValidationError):
        tools.get_price_history("DEMO-ALPHA",PriceWindow(start=date(2026,1,1),end=date(2026,12,1)))
    assert tools.get_price_history("DEMO-ALPHA","1mo").audit.request.start==date(2026,10,30)


@pytest.mark.parametrize("operation",["financials","prices"])
def test_cache_source_identity_and_asof(tools,operation):
    def run(t): return t.get_financials("DEMO-ALPHA") if operation=="financials" else t.get_price_history("DEMO-ALPHA",WINDOW)
    first,second=run(tools),run(tools)
    assert first.audit.kind=="fixture_fetch" and second.audit.kind=="cache_hit"
    assert len(first.audit.attempts)==1 and not second.audit.attempts
    assert first.audit.source_retrieved_at==second.audit.source_retrieved_at
    assert first.audit.capture_id==second.audit.capture_id
    assert first.allowed_observation_ids==second.allowed_observation_ids
    assert first.audit.call_id!=second.audit.call_id
    future=HistoricalTools(tools.gateway,as_of=AS_OF+timedelta(days=1))
    blocked=run(future)
    assert blocked.status=="unavailable" and blocked.audit.status=="unsupported"
    assert not blocked.allowed_observation_ids


def altered(tools,request,change):
    capture=tools.gateway.fixture.fetch(request,tools.gateway.policy,None,1,Path("."))
    original=SimpleNamespace(payload_id=capture.original_payload_id,content_sha256=capture.original_content_sha256)
    return make_capture(request,capture.retrieved_at,change(list(capture.rows)),"received",original)


@pytest.mark.parametrize("kind,operation", [("financial","financials"),("price","prices")])
@pytest.mark.parametrize("defect",["duplicate","conflict","wrong_pointer","omission"])
def test_projection_defects(tools,kind,operation,defect):
    ref=tools._ticker("DEMO-ALPHA")
    req=(tools.get_financials(ref) if operation=="financials" else tools.get_price_history(ref,WINDOW)).audit.request
    tools.gateway.cache.clear()
    def modify(rows):
        original=next(r for r in rows if r.kind==kind)
        if defect=="duplicate": rows.append(original)
        if defect=="conflict": rows.append(original.model_copy(update={"data_json":canonical_json(
            {k:"999" for k in __import__("json").loads(original.data_json)})}))
        if defect=="wrong_pointer":
            rows[rows.index(original)]=original.model_copy(update={"source_pointer":"/periods/99" if kind=="financial" else "/prices/99"})
        if defect=="omission": rows.remove(original)
        return rows
    tools.gateway.runner=InlineRunner([altered(tools,req,modify)])
    result=tools.get_financials(ref) if operation=="financials" else tools.get_price_history(ref,WINDOW)
    code={"duplicate":"duplicate_row","conflict":"conflicting_period_or_quote","wrong_pointer":"unverified_source_row",
          "omission":"missing_or_invalid_projection"}[defect]
    assert code in codes(result) and result.status=="partial"
    count=25 if kind=="financial" else 5
    assert len(result.allowed_observation_ids)==count-(0 if defect=="duplicate" else 5 if kind=="financial" else 1)


def test_nonannual_and_future_source_rejected(tools):
    original=tools.get_financials("DEMO-ALPHA")
    req=original.audit.request
    tools.gateway.cache.clear()
    def nonannual(rows):
        r=next(r for r in rows if r.kind=="financial")
        rows[rows.index(r)]=r.model_copy(update={"period_start":r.observed_on-timedelta(days=89)})
        return rows
    tools.gateway.runner=InlineRunner([altered(tools,req,nonannual)])
    invalid=tools.get_financials("DEMO-ALPHA")
    assert "nonannual_or_unknown_period" in codes(invalid) and len(invalid.statements)==4
    tools.gateway.cache.clear()
    def after_cutoff(rows):
        r=next(r for r in rows if r.kind=="financial")
        rows[rows.index(r)]=r.model_copy(update={"available_at":AS_OF+timedelta(days=1)})
        return rows
    tools.gateway.runner=InlineRunner([altered(tools,req,after_cutoff)])
    rejected=tools.get_financials("DEMO-ALPHA")
    assert rejected.audit.status=="look_ahead" and not rejected.allowed_observation_ids


def test_source_hash_mismatch_and_provider_failure(tools):
    r=tools.get_price_history("DEMO-ALPHA",WINDOW)
    tools.gateway.cache.clear()
    request=r.audit.request
    capture=tools.gateway.fixture.fetch(request,tools.gateway.policy,None,1,Path("."))
    original=SimpleNamespace(payload_id=capture.original_payload_id,content_sha256="0"*64)
    fake=make_capture(request,capture.retrieved_at,capture.rows,"received",original)
    tools.gateway.runner=InlineRunner([fake])
    assert "unverified_source_artifact" in codes(tools.get_price_history("DEMO-ALPHA",WINDOW))
    tools.gateway.cache.clear()
    tools.gateway.runner=InlineRunner([ProviderFailure("malformed")])
    bad=tools.get_price_history("DEMO-ALPHA",WINDOW)
    assert bad.status=="failed" and bad.audit.status=="malformed" and not bad.allowed_observation_ids


def test_wrong_currency_blocked_and_ticker_scope(tools):
    result=tools.gateway.execute(rq(currency="EUR"))
    assert result.audit.status=="identity_mismatch"
    with pytest.raises(ValueError): tools.get_financials("DEMO-USINDEX")
    with pytest.raises(ValueError): tools.get_price_history("not-a-demo")
    with pytest.raises(ValueError):
        tools.get_financials(tools._ticker("DEMO-ALPHA").model_copy(update={"trading_currency":"EUR"}))


def test_controlled_live_sdk_financials_metadata_and_prices(tmp_path,monkeypatch):
    import pandas as pd
    import yfinance as yf
    from contextlib import contextmanager
    import provider_adapters
    calls=[]
    @contextmanager
    def fake_session(*a,**k): yield object()
    class FakeTicker:
        def __init__(self,symbol,session): self.symbol=symbol
        def get_history_metadata(self):
            return dict(symbol=self.symbol,exchangeName="NMS",currency="USD",
                        instrumentType="EQUITY",exchangeTimezoneName="America/New_York")
        def get_income_stmt(self,**kwargs):
            calls.append(("annual",kwargs))
            return pd.DataFrame([[120,110],[-5,None]],index=["TotalRevenue","NetIncome"],
                columns=pd.to_datetime(["2025-12-31","2024-12-31"]))
        def get_info(self):
            calls.append(("info",{}))
            return dict(symbol=self.symbol,currency="USD",longBusinessSummary="Controlled fake description",
                        targetMeanPrice=999999) # missing reporting currency, no forecast captured
        def history(self,**kwargs):
            calls.append(("history",kwargs))
            # 01:00 UTC next day is the previous New York date; preserve exchange-local label.
            return pd.DataFrame({"Close":[10,11,None],"Dividends":[0,.5,0],"Stock Splits":[2,0,0]},
                index=pd.to_datetime(["2026-06-16T01:00:00Z","2026-06-17T01:00:00Z","2026-06-18T01:00:00Z"]))
    monkeypatch.setattr(provider_adapters,"bounded_sdk_session",fake_session)
    monkeypatch.setattr(yf,"Ticker",FakeTicker)
    monkeypatch.setattr(yf,"set_tz_cache_location",lambda *a:None)
    ref=TickerRef(mode="live",symbol="ACME",exchange="XNAS",trading_currency="USD",kind="issuer",instrument_type="equity")
    policy=RuntimePolicy(mode="live",live_authorized=True)
    fin=live_rq(operation="financials",start=date(2021,1,1),cadence="annual",adjustment="not_applicable")
    price=live_rq(start=WINDOW.start,end=WINDOW.end)
    gateway=ProviderGateway(policy=policy,cache=DiskCache(policy,tmp_path),grants=(
        grant_for(fin,business_metadata_permitted=True),grant_for(price,corporate_actions_permitted=True)),runner=InlineRunner())
    service=HistoricalTools(gateway,as_of=AS_OF)
    result=service.get_financials(ref)
    assert result.status=="unverified" and result.reporting_currency is None and not result.allowed_observation_ids
    assert result.vendor_metadata.business_status=="unverified" and result.vendor_metadata.reporting_currency_hint is None
    assert result.vendor_metadata.business_description=="Controlled fake description"
    assert "999999" not in result.model_dump_json()
    assert result.unverified_financial_fields[0][1]["revenue"]=="120"
    assert result.unverified_financial_fields[0][1]["gross_profit"] is None
    assert calls[0]==("annual",dict(as_dict=False,pretty=False,freq="yearly"))
    prices=service.get_price_history(ref,WINDOW)
    assert prices.status=="unverified" and not prices.allowed_observation_ids
    assert prices.vendor_metadata.exchange_timezone=="America/New_York"
    assert {r.observed_on for r in prices.unverified_rows}=={date(2026,6,15),date(2026,6,16),date(2026,6,17)}
    assert "missing_quote" in codes(prices)
    assert set(prices.vendor_metadata.action_columns)=={"split","dividend"}
    assert len([r for r in prices.unverified_rows if r.kind=="action"])==2
    assert calls[-1][1]["actions"] is True and calls[-1][1]["auto_adjust"] is False
    assert calls[-1][1]["end"]=="2026-12-01"
    assert calls[-1][1]["keepna"] is True and calls[-1][1]["rounding"] is False
    gateway.cache.clear()
    gateway.grants=(grant_for(fin),)
    before=len([c for c in calls if c[0]=="info"])
    result=service.get_financials(ref)
    assert result.vendor_metadata.business_status=="not_authorized"
    assert len([c for c in calls if c[0]=="info"])==before

    gateway.cache.clear()
    gateway.grants=(grant_for(price),)
    prices=service.get_price_history(ref,WINDOW)
    assert calls[-1][1]["actions"] is False
    assert "incomplete_corporate_action_fields" in codes(prices) and not prices.vendor_metadata.action_columns
    assert all(r.kind=="price" for r in prices.unverified_rows)


def test_weekend_quote_is_never_approved(tools):
    original=tools.get_price_history("DEMO-ALPHA",WINDOW)
    req=original.audit.request
    tools.gateway.cache.clear()
    def weekend(rows):
        r=next(r for r in rows if r.kind=="price")
        rows.append(row("price",date(2026,6,27),{"adjusted_close":"123"},AS_OF-timedelta(days=1),pointer=r.source_pointer))
        return rows
    tools.gateway.runner=InlineRunner([altered(tools,req,weekend)])
    result=tools.get_price_history("DEMO-ALPHA",WINDOW)
    assert "nontrading_date_row" in codes(result) and len(result.allowed_observation_ids)==5
    assert align_price_history(result,tools.get_price_history("DEMO-USINDEX",WINDOW)).status=="insufficient"


def test_price_alignment_rejects_stale_common_end(tools):
    window=PriceWindow(start=date(2026,3,31),end=date(2026,11,15))
    target=tools.get_price_history("DEMO-ALPHA",window)
    benchmark=tools.get_price_history("DEMO-USINDEX",window)
    aligned=align_price_history(target,benchmark)
    assert aligned.status=="insufficient" and "incomplete_common_endpoints" in codes(aligned)
    assert len(aligned.pairs)==3
