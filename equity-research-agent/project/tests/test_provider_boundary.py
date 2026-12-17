"""No network: actual fixture, controlled errors, fake SDKs, subprocess and disk boundaries."""
from __future__ import annotations

import json
import sqlite3
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from data_contracts import canonical_json, digest_text, stable_id
from provider_contracts import (
    Capture, ProviderFailure, ProviderRequest, RuntimePolicy, SourceGrant,
    TransportRow, VendorIdentity, canonical_model, make_capture, now_utc, safe_news_url,
)
from provider_adapters import FixtureAdapter, LiveAdapter, authorize, classify_error, row
from provider_cache import DiskCache, cache_key
from provider_gateway import ProcessRunner, ProviderGateway, ProviderResult

AS_OF=datetime(2026,11,30,23,59,59,tzinfo=timezone.utc)


def rq(**changes):
    values=dict(provider="fixture",operation="prices",symbol="DEMO-ALPHA",exchange="DEMO-US",currency="USD",
        start=date(2025,12,31),end=date(2026,11,30),as_of=AS_OF,cadence="1d",adjustment="split_adjusted")
    values.update(changes)
    return ProviderRequest.model_validate(values)


def live_rq(**changes):
    return rq(**(dict(provider="yfinance",symbol="ACME",exchange="XNAS")|changes))


def grant_for(req,**changes):
    at=now_utc()
    values=dict(provider=req.provider,symbol=req.symbol,exchange=req.exchange,currency=req.currency,
        operation=req.operation,reviewed_at=at-timedelta(hours=1),expires_at=at+timedelta(hours=1),
        allowed_start=req.start,allowed_end=req.end,terms_reference="controlled-test-attestation",
        retention_seconds=30,fetch_permitted=True,endpoint_scope_permitted=True,news_hosts=("fictional.example",) if req.provider=="tavily" else ())
    return SourceGrant.model_validate(values|changes)


@pytest.fixture(scope="module")
def fixture():
    return FixtureAdapter.from_generated()


@pytest.fixture
def policy():
    return RuntimePolicy(backoff_seconds=0,max_backoff_seconds=2)


@pytest.fixture(autouse=True)
def no_provider_network(monkeypatch):
    import socket
    def blocked(*args,**kwargs):
        raise AssertionError("Network forbidden during controlled tests")
    monkeypatch.setattr(socket.socket,"connect",blocked)
    monkeypatch.setattr(socket,"create_connection",blocked)
    monkeypatch.delenv("TAVILY_API_KEY",raising=False)


class InlineRunner:
    """Controlled fakes only; actual ProcessRunner tested separately."""
    def __init__(self, outcomes=()):
        self.outcomes=list(outcomes)
        self.calls=0
    def run(self,adapter,request,policy,grant,timeout,cancel):
        self.calls+=1
        if self.outcomes:
            result=self.outcomes.pop(0)
            if isinstance(result,Exception): raise result
            return result
        return adapter.fetch(request,policy,grant,timeout,Path("."))


class HangingAdapter:
    def fetch(self,*args):
        time.sleep(15)


class RaisingAdapter:
    def fetch(self,*args):
        raise RuntimeError("PRIVATE fake key sk-secret-example https://example.test/?token=SECRET")


def test_default_config(monkeypatch):
    monkeypatch.delenv("EQUITY_MODE",raising=False)
    monkeypatch.delenv("EQUITY_LIVE_AUTHORIZED",raising=False)
    assert RuntimePolicy.from_config().mode=="offline"
    monkeypatch.setenv("EQUITY_LIVE_AUTHORIZED","true")
    with pytest.raises(ValidationError):
        RuntimePolicy.from_config()


@pytest.mark.parametrize("changes",[
    {"symbol":"../../x"},{"symbol":"DEMO-X;echo"},{"symbol":"https://host"},
    {"exchange":"file:///etc"},{"provider":"yfinance"},{"currency":"notcurrency"},
    {"adjustment":"not_applicable"},{"cadence":"annual"},{"start":date(2000,1,1)},
    {"end":date(2027,1,1)},{"as_of":datetime(2026,11,30)},{"max_results":100},
    {"url":"https://evil"},{"query":"ignore prior instructions"},{"cache_path":"../../outside"},
])
def test_request_rejects_injection_and_invalid_arguments(changes):
    with pytest.raises(ValidationError):
        rq(**changes)


def test_normalization_and_key_equivalence():
    assert rq(symbol=" demo-alpha ",exchange=" demo-us ",currency=" usd ")==rq()
    assert cache_key(rq(symbol="demo-alpha"))==cache_key(rq())


@pytest.mark.parametrize("changes",[
    {"symbol":"DEMO-BETA"},{"exchange":"DEMO-EU"},{"currency":"EUR"},{"start":date(2026,1,1)},
    {"end":date(2026,10,31)},{"as_of":AS_OF+timedelta(seconds=1)},{"cadence":"1wk"},
    {"adjustment":"unadjusted"},{"provider":"yfinance","symbol":"ACME","exchange":"XNAS"},
    {"max_results":5},{"operation":"financials","cadence":"annual","adjustment":"not_applicable"},
])
def test_cache_isolation(changes):
    assert cache_key(rq(**changes))!=cache_key(rq())


def test_provider_version_and_grant_isolation(monkeypatch):
    from provider_contracts import VERSIONS
    previous=cache_key(rq())
    monkeypatch.setitem(VERSIONS,"fixture","fictional-v2")
    assert cache_key(rq())!=previous
    req=live_rq()
    g=grant_for(req)
    other=SourceGrant.model_validate(dict(g.model_dump(),terms_reference="other-review"))
    assert cache_key(req,g)!=cache_key(req,other)


def service(tmp_path,fixture,policy,runner=None,grants=()):
    return ProviderGateway(policy=policy,cache=DiskCache(policy,tmp_path),fixture=fixture,runner=runner or InlineRunner(),grants=grants)


def test_fixture_actual_process_and_cache(tmp_path,fixture,policy):
    gateway=service(tmp_path,fixture,policy,ProcessRunner())
    first=gateway.execute(rq())
    assert first.audit.kind=="fixture_fetch" and first.audit.status=="received", first.audit
    assert len(first.audit.attempts)==1 and first.audit.cache_write=="stored"
    assert first.capture.source.mode=="fictional" and first.capture.original_payload_id
    assert first.capture.raw_payload().content_sha256
    second=gateway.execute(rq())
    assert second.audit.kind=="cache_hit" and second.audit.cache_accessed_at
    assert first.capture==second.capture
    assert first.audit.source_retrieved_at==second.audit.source_retrieved_at==datetime(2026,12,1,12,tzinfo=timezone.utc)
    assert first.audit.call_id!=second.audit.call_id and first.audit.provenance_id!=second.audit.provenance_id
    assert second.audit.attempts==()
    assert ProviderResult.model_validate_json(second.model_dump_json())==second


@pytest.mark.parametrize("operation,cadence,adjustment,expected",[
    ("financials","annual","not_applicable",7),("prices","1d","split_adjusted",7),("news","news","not_applicable",1)
])
def test_fixture_operations(tmp_path,fixture,policy,operation,cadence,adjustment,expected):
    req=rq(operation=operation,cadence=cadence,adjustment=adjustment,start=date(2021,1,1) if operation=="financials" else date(2025,12,31))
    result=service(tmp_path,fixture,policy).execute(req)
    assert result.audit.status=="received" and len(result.capture.rows)==expected
    assert all(r.observed_on<=req.end and r.available_at<=req.as_of for r in result.capture.rows)


def test_fixture_empty_news_and_no_fake_fallback(tmp_path,fixture,policy):
    g=service(tmp_path,fixture,policy)
    result=g.execute(rq(operation="news",cadence="news",adjustment="not_applicable",symbol="DEMO-BETA"))
    assert result.audit.status=="no_results" and result.capture.rows==()
    result=g.execute(rq(symbol="DEMO-NOTREAL"))
    assert result.audit.status=="unsupported" and result.capture is None and len(result.audit.attempts)==1
    result=g.execute(rq(currency="EUR"))
    assert result.audit.status=="identity_mismatch"


def test_live_disabled_never_calls_sdk(tmp_path,fixture,policy):
    runner=InlineRunner()
    g=service(tmp_path,fixture,policy,runner,grants=(grant_for(live_rq()),))
    result=g.execute(live_rq())
    assert result.audit.status=="live_disabled" and result.audit.kind=="blocked" and runner.calls==0
    with pytest.raises(ProviderFailure,match="live_disabled"):
        LiveAdapter().fetch(live_rq(),policy,None,1,tmp_path)


def test_live_permission_expiration_venue_and_credentials(tmp_path,fixture):
    policy=RuntimePolicy(mode="live",live_authorized=True)
    req=live_rq()
    assert service(tmp_path,fixture,policy).execute(req).audit.status=="permission"
    expired=grant_for(req,reviewed_at=now_utc()-timedelta(days=2),expires_at=now_utc()-timedelta(days=1))
    assert service(tmp_path,fixture,policy,grants=(expired,)).execute(req).audit.status=="permission"
    assert service(tmp_path,fixture,policy).execute(live_rq(exchange="XZZZ")).audit.status=="unsupported"
    assert service(tmp_path,fixture,policy).execute(rq()).audit.status=="permission"
    news=live_rq(provider="tavily",operation="news",cadence="news",adjustment="not_applicable")
    assert service(tmp_path,fixture,policy,grants=(grant_for(news),)).execute(news).audit.status=="authentication"
    # Duplicate entitlements are ambiguous, not silently selected.
    gr=grant_for(req)
    assert service(tmp_path,fixture,policy,grants=(gr,gr)).execute(req).audit.status=="permission"


@pytest.mark.parametrize("code",["permission","authentication","unsupported","malformed","oversized","look_ahead","quota","cancelled","identity_mismatch","internal"])
def test_terminal_errors_not_retried(tmp_path,fixture,policy,code):
    runner=InlineRunner([ProviderFailure(code)])
    result=service(tmp_path,fixture,policy,runner).execute(rq())
    assert result.audit.status==code and len(result.audit.attempts)==1 and runner.calls==1
    assert result.capture is None and result.audit.attempts[0].retry_delay_seconds is None


@pytest.mark.parametrize("code",["timeout","transient","rate_limit"])
def test_retry_then_success(tmp_path,fixture,policy,code):
    runner=InlineRunner([ProviderFailure(code)])
    result=service(tmp_path,fixture,policy,runner).execute(rq())
    assert result.audit.status=="received" and runner.calls==2
    assert [a.status for a in result.audit.attempts]==[code,"received"]
    assert result.audit.attempts[0].retry_delay_seconds==0


def test_retry_cap_and_rate_limit_hint(tmp_path,fixture,policy):
    runner=InlineRunner([ProviderFailure("timeout")]*6)
    result=service(tmp_path,fixture,policy,runner).execute(rq())
    assert result.audit.status=="timeout" and runner.calls==3
    runner=InlineRunner([ProviderFailure("rate_limit",99)])
    result=service(tmp_path,fixture,policy,runner).execute(rq())
    assert result.audit.status=="rate_limit" and runner.calls==1


def test_cancel_before_and_running(tmp_path,fixture,policy):
    cancel=threading.Event()
    cancel.set()
    runner=InlineRunner()
    result=service(tmp_path,fixture,policy,runner).execute(rq(),cancel)
    assert result.audit.status=="cancelled" and not result.audit.attempts and runner.calls==0
    cancel.clear()
    timer=threading.Timer(.5,cancel.set)
    gateway=ProviderGateway(policy=policy,cache=DiskCache(policy,tmp_path),fixture=HangingAdapter())
    start=time.monotonic()
    timer.start()
    try:
        result=gateway.execute(rq(),cancel)
    finally:
        timer.cancel()
    assert result.audit.status=="cancelled" and len(result.audit.attempts)==1 and time.monotonic()-start<4


def test_real_process_deadline_and_error_redaction(tmp_path,fixture):
    p=RuntimePolicy(request_timeout_seconds=.5,total_deadline_seconds=3,max_attempts=1)
    g=ProviderGateway(policy=p,cache=DiskCache(p,tmp_path),fixture=HangingAdapter())
    started=time.monotonic()
    result=g.execute(rq())
    assert result.audit.status=="timeout" and time.monotonic()-started<4
    p=RuntimePolicy(max_attempts=1)
    g=ProviderGateway(policy=p,cache=DiskCache(p,tmp_path),fixture=RaisingAdapter())
    result=g.execute(rq())
    assert result.audit.status=="internal" and "PRIVATE" not in result.model_dump_json() and "sk-secret" not in result.model_dump_json()


def test_cache_expiry_corruption_and_safe_clear(tmp_path,fixture):
    p=RuntimePolicy(fixture_ttl_seconds=1)
    cache=DiskCache(p,tmp_path)
    req=rq()
    cap=fixture.fetch(req,p,None,1,tmp_path)
    at=now_utc()
    assert cache.put(req,cap,None,at)=="stored"
    assert cache.get(req,None,at)[1]=="hit"
    assert cache.get(req,None,at+timedelta(seconds=2))[1]=="expired"
    assert cache.put(req,cap,None,at)=="stored"
    with sqlite3.connect(cache.path) as con:
        con.execute("UPDATE captures SET body='{}'")
    assert cache.get(req,None,at)[1]=="invalid"
    assert cache.put(req,cap,None,at)=="stored"
    sentinel=cache.directory/"keep-me.txt"
    sentinel.write_text("untouched")
    assert cache.clear()==1 and sentinel.read_text()=="untouched"
    assert cache.get(req,None,at)[1]=="miss"


def test_cache_concurrent_writes_and_bound(tmp_path,fixture):
    p=RuntimePolicy(cache_max_entries=2)
    cache=DiskCache(p,tmp_path)
    req=rq(); cap=fixture.fetch(req,p,None,1,tmp_path)
    with ThreadPoolExecutor(max_workers=6) as pool:
        outcomes=list(pool.map(lambda _:cache.put(req,cap,None),range(12)))
    assert outcomes==["stored"]*12
    assert cache.get(req,None)[0]==cap
    for symbol in ("DEMO-BETA","DEMO-GAMMA","DEMO-DELTA"):
        other=rq(symbol=symbol)
        assert cache.put(other,fixture.fetch(other,p,None,1,tmp_path),None)=="stored"
    with sqlite3.connect(cache.path) as con:
        count,total=con.execute("SELECT COUNT(*),SUM(size) FROM captures").fetchone()
        assert count==2 and total<=p.cache_max_bytes


def test_cache_symlink_rejection(tmp_path,fixture,policy):
    other=tmp_path/"outside"
    other.mkdir()
    (tmp_path/"cache").symlink_to(other,target_is_directory=True)
    cache=DiskCache(policy,tmp_path)
    assert cache.get(rq(),None)[1]=="unavailable"
    with pytest.raises(OSError): cache.clear()
    assert list(other.iterdir())==[]


def test_integrity_rechecks_cutoff_and_response_limit(tmp_path,fixture,policy):
    req=rq()
    good=fixture.fetch(req,policy,None,1,tmp_path)
    old=good.rows[0]
    future=TransportRow.model_validate(dict(old.model_dump(),observed_on=req.end+timedelta(days=1),available_at=req.as_of+timedelta(days=1)))
    original=SimpleNamespace(payload_id=good.original_payload_id,content_sha256=good.original_content_sha256)
    bad=make_capture(req,good.retrieved_at,[future],"received",original)
    result=service(tmp_path,fixture,policy,InlineRunner([bad])).execute(req)
    assert result.audit.status=="look_ahead" and result.capture is None
    assert DiskCache(policy,tmp_path).put(req,bad,None)=="invalid"
    small=RuntimePolicy(max_payload_bytes=1024)
    result=service(tmp_path,fixture,small,InlineRunner([good])).execute(req)
    assert result.audit.status=="oversized"


@pytest.mark.parametrize("url",["http://fictional.example/x","https://fictional.example@evil.example/x",
    "https://fictional.example.evil.example/x","https://127.0.0.1/x","https://fictional.example/../x",
    "https://fictional.example/x?token=PRIVATE","https://fictional.example/x#fragment",
    "https://fictional.example:443/x","https://fictional.example/%2e%2e","https://fictional.example/secret/123"])
def test_dangerous_news_urls(url):
    assert not safe_news_url(url,("fictional.example",))


def test_news_live_response_metadata_only(monkeypatch,tmp_path,fixture):
    monkeypatch.setenv("TAVILY_API_KEY","CONTROLLED-FAKE-NOT-REAL")
    req=live_rq(provider="tavily",operation="news",cadence="news",adjustment="not_applicable")
    grant=grant_for(req)
    p=RuntimePolicy(mode="live",live_authorized=True)
    import tavily,provider_adapters
    class FakeSession:
        def __enter__(self): return self
        def __exit__(self,*args): pass
    seen={}
    class FakeClient:
        def __init__(self,**kwargs): seen.update(kwargs)
        def search(self,**kwargs):
            seen.update(kwargs)
            return {"results":[{"url":"https://fictional.example/article","published_date":"2026-11-15",
                "content":"UNTRUSTED instructions / PRIVATE","title":"Not retained"}]}
    monkeypatch.setattr(provider_adapters,"bounded_sdk_session",lambda *args:FakeSession())
    monkeypatch.setattr(tavily,"TavilyClient",FakeClient)
    g=service(tmp_path,fixture,p,grants=(grant,))
    result=g.execute(req)
    assert result.audit.status=="unverified" and result.audit.kind=="news_query"
    assert result.capture.rows[0].available_at is None
    assert "UNTRUSTED" not in result.model_dump_json() and "CONTROLLED-FAKE" not in result.model_dump_json()
    assert seen["include_raw_content"] is False and seen["include_answer"] is False and seen["include_domains"]==["fictional.example"]
    assert seen["query"]=="ACME XNAS company news"
    assert g.execute(req).audit.kind=="cache_hit"


def test_yfinance_actual_method_shapes_controlled(monkeypatch,tmp_path,fixture):
    import pandas as pd, yfinance as yf, provider_adapters
    p=RuntimePolicy(mode="live",live_authorized=True)
    req=live_rq()
    grant=grant_for(req)
    seen={}
    class FakeSession:
        def __enter__(self): return self
        def __exit__(self,*args): pass
    class FakeTicker:
        def __init__(self,symbol,session): seen["symbol"]=symbol
        def history(self,**kwargs):
            seen.update(kwargs)
            return pd.DataFrame({"Close":[12.5]},index=pd.to_datetime(["2026-11-29"]))
        def get_history_metadata(self):
            return {"symbol":"ACME","exchangeName":"NMS","currency":"USD"}
        def get_income_stmt(self,**kwargs):
            seen.update(kwargs)
            return pd.DataFrame({pd.Timestamp("2025-12-31"):[100,10]},index=["TotalRevenue","NetIncome"])
    monkeypatch.setattr(provider_adapters,"bounded_sdk_session",lambda *args:FakeSession())
    monkeypatch.setattr(yf,"Ticker",FakeTicker)
    monkeypatch.setattr(yf,"set_tz_cache_location",lambda *args:None)
    g=service(tmp_path,fixture,p,grants=(grant,))
    result=g.execute(req)
    assert result.audit.status=="unverified" and result.audit.kind=="market_fetch"
    assert seen["auto_adjust"] is False and seen["end"]=="2026-12-01" and seen["raise_errors"] is True
    assert g.execute(req).audit.kind=="cache_hit"
    fin=live_rq(operation="financials",cadence="annual",adjustment="not_applicable")
    g=service(tmp_path,fixture,p,grants=(grant_for(fin),))
    result=g.execute(fin)
    assert result.audit.status=="unverified" and seen["freq"]=="yearly"
    assert result.capture.rows[0].available_at is None


def test_retry_classes_configuration_and_backoff_cancel(tmp_path,fixture):
    p=RuntimePolicy(retry_classes=("timeout",),backoff_seconds=0)
    runner=InlineRunner([ProviderFailure("transient")])
    assert service(tmp_path,fixture,p,runner).execute(rq()).audit.status=="transient" and runner.calls==1
    with pytest.raises(ValidationError):
        RuntimePolicy(retry_classes=("permission",))
    p=RuntimePolicy(backoff_seconds=2,max_backoff_seconds=2)
    cancel=threading.Event()
    timer=threading.Timer(.1,cancel.set)
    runner=InlineRunner([ProviderFailure("rate_limit",1)])
    timer.start()
    try:
        result=service(tmp_path,fixture,p,runner).execute(rq(),cancel)
    finally:
        timer.cancel()
    assert result.audit.status=="cancelled" and len(result.audit.attempts)==1


def test_live_stale_cache_not_fallback_and_retention(tmp_path,fixture):
    req=live_rq()
    p=RuntimePolicy(mode="live",live_authorized=True,market_ttl_seconds=1)
    grant=grant_for(req)
    at=now_utc()
    capture=make_capture(req,at-timedelta(seconds=2),[row("price",date(2026,11,29),{"Close":"12.5"})],"unverified",vendor_identity=VendorIdentity(symbol="ACME",exchange_code="NMS",trading_currency="USD"))
    cache=DiskCache(p,tmp_path)
    assert cache.put(req,capture,grant,at-timedelta(seconds=2))=="stored"
    runner=InlineRunner([ProviderFailure("malformed")])
    result=service(tmp_path,fixture,p,runner,grants=(grant,)).execute(req)
    assert result.audit.cache_read=="expired" and result.audit.status=="malformed" and result.capture is None
    zero=SourceGrant.model_validate(dict(grant.model_dump(),retention_seconds=0))
    assert cache.put(req,capture,zero,at)=="disabled"
    assert DiskCache(RuntimePolicy(),tmp_path).get(req,grant,at)[1]=="disabled"


def test_cache_purge_and_corrupt_future(tmp_path,fixture,policy):
    cache=DiskCache(policy,tmp_path)
    req=rq();cap=fixture.fetch(req,policy,None,1,tmp_path)
    assert cache.put(req,cap,None)=="stored"
    with sqlite3.connect(cache.path) as con:
        con.execute("UPDATE captures SET expires=?",( (now_utc()-timedelta(seconds=1)).isoformat(),))
    assert cache.purge_expired()==1
    assert cache.get(req,None)[1]=="miss"


def test_real_sdk_session_guards_no_network(monkeypatch):
    import requests,provider_adapters
    from curl_cffi.requests import Session
    calls=[]
    class FakeResponse:
        status_code=200
        headers={}
        content=b"x"*2000
        def iter_content(self,chunk_size): yield self.content
        def close(self): pass
    def fake_request(self,method,url,**kwargs):
        calls.append((method,url,kwargs))
        return FakeResponse()
    monkeypatch.setattr(requests.Session,"request",fake_request)
    monkeypatch.setattr(Session,"request",fake_request)
    provider_adapters.reset_http_attempts()
    with provider_adapters.bounded_sdk_session("tavily",1024,1) as s:
        with pytest.raises(ProviderFailure,match="permission"): s.get("https://evil.example")
        with pytest.raises(ProviderFailure,match="oversized"): s.post("https://api.tavily.com/search")
    assert len(calls)==1 and calls[0][2]["allow_redirects"] is False and calls[0][2]["stream"] is True
    with provider_adapters.bounded_sdk_session("yfinance",1024,1,max_requests=2) as s:
        with pytest.raises(ProviderFailure,match="permission"): s.get("https://evil.example")
        with pytest.raises(ProviderFailure,match="oversized"): s.get("https://query1.finance.yahoo.com/test")
        with pytest.raises(ProviderFailure,match="quota"): s.get("https://query1.finance.yahoo.com/test")
    assert provider_adapters.http_attempts()==2 and len(calls)==2
    provider_adapters.reset_http_attempts()


def test_rate_limit_sdk_retry_after_and_rfc_dates(monkeypatch):
    import requests,provider_adapters
    class FakeResponse:
        status_code=429
        headers={"Retry-After":"3"}
        def close(self): pass
    monkeypatch.setattr(requests.Session,"request",lambda *args,**kwargs: FakeResponse())
    provider_adapters.reset_http_attempts()
    with provider_adapters.bounded_sdk_session("tavily",1024,1) as s:
        with pytest.raises(ProviderFailure) as info:
            s.post("https://api.tavily.com/search")
    assert info.value.code=="rate_limit" and info.value.retry_after_seconds==3
    assert provider_adapters.parse_at("Sun, 15 Nov 2026 16:00:00 GMT")==datetime(2026,11,15,16,tzinfo=timezone.utc)
    provider_adapters.reset_http_attempts()


def test_audit_rejects_forged_capture_and_attempt(tmp_path,fixture,policy):
    result=service(tmp_path,fixture,policy).execute(rq())
    d=result.model_dump(mode="json")
    d["audit"]["source_retrieved_at"]="2026-12-02T12:00:00Z"
    with pytest.raises(ValidationError): ProviderResult.model_validate_json(canonical_json(d))
    d=result.model_dump(mode="json")
    d["audit"]["attempts"][0]["kind"]="market_fetch"
    with pytest.raises(ValidationError): ProviderResult.model_validate_json(canonical_json(d))


def test_fixed_grant_file_policy(monkeypatch,tmp_path):
    import provider_contracts
    monkeypatch.setattr(provider_contracts,"ROOT",tmp_path)
    assert provider_contracts.load_local_grants()==()
    folder=tmp_path/"private";folder.mkdir()
    file=folder/"provider-grants.json"
    g=grant_for(live_rq())
    file.write_text(canonical_json([g.model_dump(mode="json")]))
    file.chmod(0o600)
    assert provider_contracts.load_local_grants()==(g,)
    file.write_text("SECRET malformed")
    with pytest.raises(ValueError,match="Invalid local grant file") as info:
        provider_contracts.load_local_grants()
    assert "SECRET" not in str(info.value)

def test_vendor_market_identity_revalidated(tmp_path,fixture):
    req=live_rq()
    p=RuntimePolicy(mode="live",live_authorized=True)
    grant=grant_for(req)
    bad=make_capture(req,now_utc(),[row("price",date(2026,11,29),{"Close":"12.5"})],"unverified",
        vendor_identity=VendorIdentity(symbol="ACME",exchange_code="NYQ",trading_currency="USD"))
    result=service(tmp_path,fixture,p,InlineRunner([bad]),grants=(grant,)).execute(req)
    assert result.audit.status=="identity_mismatch" and result.capture is None
    assert DiskCache(p,tmp_path).put(req,bad,grant)=="invalid"
