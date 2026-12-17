"""Fixture and narrow SDK adapters; provider bytes never become approved financial observations."""
from __future__ import annotations

import json
import os
import tempfile
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from email.utils import parsedate_to_datetime
from pathlib import Path

from data_contracts import DataBundle, canonical_json
from provider_contracts import (
    MAX_ROWS, VENUES, VERSIONS, ProviderFailure, ProviderRequest, RuntimePolicy,
    SourceGrant, TransportRow, VendorIdentity, VendorMarketMetadata, NewsExclusion, make_capture, now_utc, safe_news_url, suspicious_news_text,
)


def authorize(request: ProviderRequest, policy: RuntimePolicy, grant: SourceGrant | None, at: datetime):
    if request.as_of > at:
        raise ProviderFailure("look_ahead")
    if request.provider == "fixture":
        if policy.mode != "offline":
            raise ProviderFailure("permission")
        return
    if policy.mode != "live" or not policy.live_authorized:
        raise ProviderFailure("live_disabled")
    if request.exchange not in VENUES or VENUES[request.exchange][0] != request.currency:
        raise ProviderFailure("unsupported")
    if grant is None or not grant.matches(request,at):
        raise ProviderFailure("permission")
    if request.provider == "tavily" and not os.getenv("TAVILY_API_KEY", "").strip():
        raise ProviderFailure("authentication")
    if request.provider == "yfinance" and request.operation=="prices" and request.adjustment!="split_adjusted":
        # The current vendor's Close history is split-adjusted, not raw exchange close.
        raise ProviderFailure("unsupported")


def row(kind, observed, values, available=None, start=None, pointer=None):
    return TransportRow(kind=kind, observed_on=observed, available_at=available, period_start=start,
                        data_json=canonical_json(values),source_pointer=pointer)


def parse_at(text):
    if not isinstance(text,str):
        raise ProviderFailure("malformed")
    try:
        value=datetime.fromisoformat(text)
    except ValueError:
        try:
            value=parsedate_to_datetime(text)
        except (ValueError,TypeError,OverflowError):
            raise ProviderFailure("malformed") from None
    if value.utcoffset()!=timedelta(0):
        raise ProviderFailure("malformed")
    return value


class FixtureAdapter:
    """Reads the actual pinned Batch 2 dataset, not new invented vendor responses."""
    def __init__(self, bundle: DataBundle):
        if bundle.mode!="fictional":
            raise ValueError("Fixture adapter requires fictional bundle")
        self.bundle=bundle

    @classmethod
    def from_generated(cls):
        from fixtures.generate_fixtures import HERE, build
        # Rebuild in private temporary directory and verify actual manifest/hash.
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)
            manifest=build(path)
            if (HERE/"manifest.json").read_text(encoding="utf-8")!=canonical_json(manifest)+"\n":
                raise ValueError("Fictional dataset manifest mismatch")
            return cls(DataBundle.model_validate_json((path/"bundle.json").read_bytes()))

    def fetch(self, request, policy, grant, timeout, scratch):
        authorize(request,policy,grant,now_utc())
        if request.provider!="fixture" or request.as_of!=self.bundle.as_of:
            raise ProviderFailure("unsupported")
        security=next((s for s in self.bundle.securities if s.symbol==request.symbol and s.exchange==request.exchange),None)
        if security is None:
            raise ProviderFailure("unsupported")
        expected=security.reporting_currency if request.operation=="financials" else security.trading_currency
        if request.currency!=expected:
            raise ProviderFailure("identity_mismatch")
        if ((request.operation=="financials" and request.cadence!="annual") or
            (request.operation=="prices" and (request.cadence!="1d" or request.adjustment=="split_dividend_adjusted"))):
            raise ProviderFailure("unsupported")
        source=next((s for s in self.bundle.sources if s.locator==request.locator),None)
        if not source:
            raise ProviderFailure("unsupported")
        original=next((p for p in self.bundle.payloads if p.source_id==source.source_id),None)
        if original is None or original.status!="received":
            raise ProviderFailure("malformed")
        # SourceRef includes the authored attribution; generated capture has the
        # same source ID and its original artifact digest retained separately.
        data=json.loads(original.body)
        rows=[]
        def add(kind, observed, values, available, pointer, start=None):
            observed=date.fromisoformat(observed)
            available=parse_at(available)
            if request.start<=observed<=request.end and available<=request.as_of:
                rows.append(row(kind,observed,values,available,date.fromisoformat(start) if start else None,pointer))
        if request.operation=="financials":
            for i,p in enumerate(data["periods"]):
                add("financial",p["end"],p["values"],p["filed_at"],f"/periods/{i}",p["start"])
            day=data["valuation_date"]
            add("valuation",day,data["valuation"],day+"T20:00:00Z","/valuation")
            business=data["business"]
            add("business",business["available_at"][:10],{"description":business["description"]},business["available_at"],"/business")
        elif request.operation=="prices":
            key="close" if request.adjustment=="unadjusted" else "adjusted_close"
            for i,p in enumerate(data["prices"]):
                add("price",p["date"],{key:p[key]},p["date"]+"T20:00:00Z",f"/prices/{i}")
            for i,a in enumerate(data["actions"]):
                add("action",a["effective_on"],{"kind":a["kind"],"amount":a["amount"]},a["announced_at"],f"/actions/{i}")
        else:
            for i,a in enumerate(data["articles"]):
                add("news",a["published_at"][:10],{k:a[k] for k in ("publisher","title","excerpt","locator")},a["published_at"],f"/articles/{i}")
            rows=rows[:request.max_results]
        return make_capture(request,original.retrieved_at,rows,"received" if rows else "no_results",original)


def decimal_scalar(value):
    # Preserve a finite SDK scalar's decimal spelling; no imputation or rounding.
    if value is None:
        return None
    if isinstance(value,bool):
        raise ProviderFailure("malformed")
    try:
        n=Decimal(str(value))
    except (InvalidOperation,ValueError):
        raise ProviderFailure("malformed") from None
    if n.is_nan():
        return None
    if not n.is_finite() or n.adjusted()>23 or n.as_tuple().exponent < -18:
        # SDK binary floats may exceed our raw wire precision. Do not silently round.
        raise ProviderFailure("malformed")
    return format(n,"f")


def frame_date(value):
    # pandas timestamp-like only, not arbitrary string/object or inferred dates.
    from pandas import Timestamp
    if not isinstance(value,Timestamp) or value is None or str(value)=="NaT":
        raise ProviderFailure("malformed")
    return value.date()


# Per spawned attempt; SDK method calls can issue multiple HTTP session requests.
_HTTP_ATTEMPTS=0


def reset_http_attempts():
    global _HTTP_ATTEMPTS
    _HTTP_ATTEMPTS=0


def http_attempts():
    return _HTTP_ATTEMPTS


def admit_http_attempt(maximum):
    global _HTTP_ATTEMPTS
    if _HTTP_ATTEMPTS>=maximum:
        raise ProviderFailure("quota")
    _HTTP_ATTEMPTS+=1


def bounded_sdk_session(provider, maximum, timeout, max_requests=12):
    """SDK-specific bounded sessions; no redirects for Tavily, no user URLs."""
    if provider=="tavily":
        import requests
        class BoundedSession(requests.Session):
            def request(self, method, url, **kwargs):
                if url!="https://api.tavily.com/search" or method.upper()!="POST":
                    raise ProviderFailure("permission")
                kwargs.update(stream=True,allow_redirects=False,timeout=timeout)
                admit_http_attempt(max_requests)
                response=super().request(method,url,**kwargs)
                try:
                    if 300<=response.status_code<400:
                        raise ProviderFailure("permission")
                    if response.status_code==429:
                        delay=response.headers.get("Retry-After","")
                        if delay.isascii() and delay.isdigit() and len(delay)<=5:
                            raise ProviderFailure("rate_limit",int(delay))
                        raise ProviderFailure("quota")
                    content=bytearray()
                    for chunk in response.iter_content(chunk_size=8192):
                        content.extend(chunk)
                        if len(content)>maximum:
                            raise ProviderFailure("oversized")
                    response._content=bytes(content)
                    return response
                finally:
                    response.close()
        session=BoundedSession()
        session.trust_env=False
        return session
    from curl_cffi.requests import Session
    class BoundedSession(Session):
        def request(self, method, url, **kwargs):
            # yfinance manages its own Yahoo cookie/consent transport. Limit its
            # result size and time; subprocess deadline also covers internal calls.
            from urllib.parse import urlsplit
            parsed=urlsplit(url)
            if parsed.scheme!="https" or not parsed.hostname or not (parsed.hostname=="yahoo.com" or parsed.hostname.endswith(".yahoo.com")):
                raise ProviderFailure("permission")
            kwargs.update(timeout=timeout,allow_redirects=False)
            admit_http_attempt(max_requests)
            response=super().request(method,url,**kwargs)
            if len(response.content)>maximum:
                raise ProviderFailure("oversized")
            if 300<=response.status_code<400:
                raise ProviderFailure("permission")
            if response.status_code in (401,403):
                raise ProviderFailure("authentication" if response.status_code==401 else "permission")
            if response.status_code==429:
                delay=response.headers.get("Retry-After","")
                raise ProviderFailure("rate_limit",int(delay) if delay.isascii() and delay.isdigit() and len(delay)<=5 else 86400 if delay else None)
            if response.status_code>=500:
                raise ProviderFailure("transient")
            return response
    return BoundedSession(impersonate="chrome",trust_env=False)


def classify_error(error):
    """Map SDK exceptions without ever persisting their text, body or headers."""
    if isinstance(error,ProviderFailure):
        return error
    name=type(error).__name__
    if name in ("InvalidAPIKeyError","MissingAPIKeyError"):
        return ProviderFailure("authentication")
    if name in ("ForbiddenError","KeylessUnsupportedEndpointError"):
        return ProviderFailure("permission")
    if name in ("UsageLimitExceededError","TavilyKeylessLimitError"):
        return ProviderFailure("quota")
    if name=="YFRateLimitError":
        return ProviderFailure("rate_limit")
    if name in ("YFTickerMissingError","YFTzMissingError","YFInvalidPeriodError","YFNotImplementedError"):
        return ProviderFailure("unsupported")
    if name=="YFPricesMissingError":
        return ProviderFailure("no_results")
    if name in ("Timeout","TimeoutError","ReadTimeout","ConnectTimeout"):
        return ProviderFailure("timeout")
    if name in ("ConnectionError","ConnectError"):
        return ProviderFailure("transient")
    if name in ("JSONDecodeError","ValidationError","BadRequestError","ValueError","TypeError","KeyError","AttributeError"):
        return ProviderFailure("malformed")
    response=getattr(error,"response",None)
    status=getattr(response,"status_code",None)
    if status in (401,403):
        return ProviderFailure("authentication" if status==401 else "permission")
    if status==429:
        return ProviderFailure("rate_limit")
    if type(status) is int and 500<=status<600:
        return ProviderFailure("transient")
    return ProviderFailure("internal")


class LiveAdapter:
    """Only verified installed SDK methods. Direct entry also checks live authorization."""
    def fetch(self, request, policy, grant, timeout, scratch):
        authorize(request,policy,grant,now_utc())
        if request.provider=="fixture":
            raise ProviderFailure("unsupported")
        try:
            if request.provider=="yfinance":
                return self._market(request,policy,grant,timeout,scratch)
            return self._news(request,policy,grant,timeout)
        except Exception as error:
            raise classify_error(error) from None

    def _market(self, request, policy, grant, timeout, scratch):
        import importlib.metadata
        import pandas as pd
        import yfinance as yf
        if importlib.metadata.version("yfinance")!=VERSIONS["yfinance"]:
            raise ProviderFailure("unsupported")
        yf.set_tz_cache_location(str(scratch)) # disposable SDK cookie/timezone storage
        with bounded_sdk_session("yfinance",policy.max_payload_bytes,timeout,policy.max_sdk_requests) as session:
            ticker=yf.Ticker(request.symbol,session=session)
            # Only an additional source-specific grant may authorize broad get_info.
            if request.operation=="prices":
                frame=ticker.history(start=request.start.isoformat(),end=(request.end+timedelta(days=1)).isoformat(),
                    interval=request.cadence,auto_adjust=False,back_adjust=False,repair=False,actions=grant.corporate_actions_permitted,
                    prepost=False,keepna=True,rounding=False,raise_errors=True,timeout=timeout)
            else:
                frame=ticker.get_income_stmt(as_dict=False,pretty=False,
                    freq="yearly" if request.cadence=="annual" else "quarterly")
            metadata=ticker.get_history_metadata()
            if not isinstance(metadata,dict) or metadata.get("symbol")!=request.symbol or metadata.get("exchangeName") not in VENUES[request.exchange][1]:
                raise ProviderFailure("identity_mismatch")
            if metadata.get("currency")!=request.currency:
                raise ProviderFailure("identity_mismatch")
            if not isinstance(frame,pd.DataFrame):
                raise ProviderFailure("malformed")
            if frame.size>MAX_ROWS*12 or frame.memory_usage(index=True,deep=True).sum()>policy.max_payload_bytes:
                raise ProviderFailure("oversized")
            zone=metadata.get("exchangeTimezoneName")
            from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
            if not isinstance(zone,str) or not zone:
                zone=None
            if zone:
                try: ZoneInfo(zone)
                except (ValueError,ZoneInfoNotFoundError): zone=None
            instrument=metadata.get("instrumentType")
            if instrument not in ("EQUITY","INDEX","ETF"):
                instrument="unknown"
            meta=dict(instrument_type=instrument,exchange_timezone=zone)
            if request.operation=="financials":
                meta["business_status"]="not_authorized"
                meta["valuation_status"]="not_authorized"
                if grant.business_metadata_permitted or grant.valuation_metadata_permitted:
                    info=ticker.get_info()
                    if not isinstance(info,dict) or info.get("symbol")!=request.symbol or (
                        info.get("currency") is not None and info["currency"]!=request.currency):
                        raise ProviderFailure("identity_mismatch")
                    # Broad endpoint output is selectively retained; current hints
                    # are not time-stamped observations and never enter calculations.
                    if grant.business_metadata_permitted:
                        from typing import get_args
                        from data_contracts import Currency
                        hint=info.get("financialCurrency")
                        if hint in get_args(Currency):
                            meta["reporting_currency_hint"]=hint
                        description=info.get("longBusinessSummary")
                        meta["business_status"]="missing"
                        if isinstance(description,str) and description.strip():
                            if len(description)>2000:
                                meta["business_status"]="oversized"
                            else:
                                meta.update(business_status="unverified",business_description=description)
                    if grant.valuation_metadata_permitted:
                        cap=decimal_scalar(info.get("marketCap"))
                        ev=decimal_scalar(info.get("enterpriseValue"))
                        meta.update(market_cap_hint=cap,enterprise_value_hint=ev,
                            valuation_status="unverified" if cap is not None or ev is not None else "missing")
            rows=[]
            if not frame.empty and request.operation=="prices":
                if len(frame)>MAX_ROWS or "Close" not in frame or not frame.columns.is_unique:
                    raise ProviderFailure("malformed")
                action_fields={"Dividends":"dividend","Stock Splits":"split"} if grant.corporate_actions_permitted else {}
                meta["action_columns"]=tuple(kind for name,kind in action_fields.items() if name in frame.columns)
                for idx,values in frame.iterrows():
                    if zone and getattr(idx,"tz",None) is not None:
                        day=frame_date(idx.tz_convert(zone))
                    else:
                        # Date label only; no timezone invented when absent.
                        day=frame_date(idx)
                        if getattr(idx,"tz",None) is None: meta["exchange_timezone"]=None
                    if not request.start<=day<=request.end:
                        raise ProviderFailure("look_ahead")
                    rows.append(row("price",day,{"Close":decimal_scalar(values["Close"])}))
                    for name,kind in action_fields.items():
                        if name in values:
                            amount=decimal_scalar(values[name])
                            if amount is not None and Decimal(amount)!=0:
                                rows.append(row("action",day,{"kind":kind,"amount":amount}))
            elif not frame.empty:
                # Filing dates and actual reporting currency are not supplied by
                # get_income_stmt. Only bounded vendor rows, unverified vintage.
                fields=("TotalRevenue","GrossProfit","OperatingIncome","NetIncome","EBITDA")
                if not any(k in frame.index for k in fields) or not frame.index.is_unique:
                    raise ProviderFailure("malformed")
                for i,idx in enumerate(frame.columns):
                    day=frame_date(idx)
                    if day>request.end:
                        raise ProviderFailure("look_ahead")
                    if day<request.start:
                        continue
                    rows.append(row("financial",day,{k:decimal_scalar(frame.iloc[:,i].loc[k]) for k in fields if k in frame.index}))
            return make_capture(request,now_utc(),rows,"unverified" if rows else "no_results",vendor_identity=VendorIdentity(
                symbol=metadata["symbol"],exchange_code=metadata["exchangeName"],trading_currency=metadata["currency"]),market_metadata=VendorMarketMetadata(**meta))

    def _news(self, request, policy, grant, timeout):
        import importlib.metadata
        from tavily import TavilyClient
        if importlib.metadata.version("tavily-python")!=VERSIONS["tavily"]:
            raise ProviderFailure("unsupported")
        with bounded_sdk_session("tavily",policy.max_payload_bytes,timeout,policy.max_sdk_requests) as session:
            client=TavilyClient(api_key=os.environ["TAVILY_API_KEY"],api_base_url="https://api.tavily.com",
                proxies={"http":"","https":""},session=session)
            # No arbitrary query text, raw content, answer, image or external URL fetch.
            result=client.search(query=f"{request.symbol} {request.exchange} company news",topic="news",search_depth="basic",
                start_date=request.start.isoformat(),end_date=(request.end+timedelta(days=1)).isoformat(),max_results=request.max_results,
                include_domains=list(grant.news_hosts),include_domains_mode="restrict",include_answer=False,
                include_raw_content=False,include_images=False,include_favicon=False,auto_parameters=False,
                include_usage=False,cache_fallback=False,timeout=timeout,include_published_date=True,filter_by_published_date=True)
            if not isinstance(result,dict) or not isinstance(result.get("results"),list):
                raise ProviderFailure("malformed")
            if len(result["results"])>request.max_results:
                raise ProviderFailure("oversized")
            from collections import Counter
            from urllib.parse import urlsplit
            rows=[]
            excluded=Counter()
            for item in result["results"]:
                if not isinstance(item,dict) or not safe_news_url(item.get("url"),grant.news_hosts):
                    raise ProviderFailure("permission")
                published=item.get("published_date")
                if not published:
                    excluded["missing_publication"]+=1
                    continue
                try:
                    # Date-only values have unknown exact availability.
                    if isinstance(published,str) and len(published)==10:
                        day=date.fromisoformat(published)
                        available=None
                    else:
                        available=parse_at(published)
                        day=available.date()
                except (ValueError,TypeError,ProviderFailure):
                    excluded["malformed_publication"]+=1
                    continue
                if day>request.end or (available and available>request.as_of):
                    excluded["future_publication"]+=1
                    continue
                if day<request.start:
                    excluded["outside_window"]+=1
                    continue
                data={"url":item["url"]}
                # Only separately authorized host content; no raw article fetch.
                if urlsplit(item["url"]).hostname in grant.news_excerpt_hosts:
                    for key,field,limit in (("title","title",160),("excerpt","content",240)):
                        value=item.get(field)
                        if not isinstance(value,str) or not value.strip():
                            continue
                        if suspicious_news_text(value):
                            excluded["suspicious_text"]+=1
                            break
                        data[key]=value[:limit]
                    else:
                        rows.append(row("news",day,data,available))
                        continue
                    continue
                rows.append(row("news",day,data,available))
            diagnostics=tuple(NewsExclusion(code=k,count=v) for k,v in sorted(excluded.items()))
            return make_capture(request,now_utc(),rows,"unverified" if rows else "no_results",news_exclusions=diagnostics)
