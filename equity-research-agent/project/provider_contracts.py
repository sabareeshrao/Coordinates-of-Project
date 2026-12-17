"""Typed transport-only contracts. No arbitrary URL, query, path or credentials in tool arguments."""
from __future__ import annotations

import re
import tomllib
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Annotated, Literal, get_args
from urllib.parse import urlsplit

from pydantic import ConfigDict, Field, TypeAdapter, field_validator, model_validator

from data_contracts import (
    Contract, Currency, Digest, Identity, RawPayload, SourceRef, canonical_json,
    digest_text, parse_canonical_json, require_id, stable_id, utc,
)

Provider = Literal["fixture", "yfinance", "tavily"]
Operation = Literal["financials", "prices", "news"]
FailureCode = Literal["live_disabled", "permission", "authentication", "unsupported", "no_results",
    "malformed", "oversized", "timeout", "rate_limit", "quota", "transient", "cancelled",
    "look_ahead", "identity_mismatch", "internal"]
RETRYABLE = frozenset(("timeout", "rate_limit", "transient"))
# Initial verified routing scope is deliberately narrow. Do not guess vendor suffixes.
VENUES = {"XNAS": ("USD", ("NMS", "NGM", "NCM")), "XNYS": ("USD", ("NYQ",)), "XASE": ("USD", ("ASE",))}
VERSIONS = {"fixture": "fictional-v1", "yfinance": "1.8.0", "tavily": "0.8.5"}
TOOL_NAMES = {"financials": "get_financials", "prices": "get_price_history", "news": "search_news"}
MAX_ROWS = 2000
ROOT = Path(__file__).resolve().parent


def now_utc():
    return datetime.now(timezone.utc)


def canonical_model(model):
    return canonical_json(model.model_dump(mode="json"))


class ProviderFailure(Exception):
    """Only enumerated safe error codes cross the boundary, never SDK exception text."""
    def __init__(self, code: FailureCode, retry_after_seconds: int | None = None, sdk_requests_started: int | None = None):
        safe_code = code if code in get_args(FailureCode) else "internal"
        super().__init__(safe_code)
        self.code = safe_code
        self.retry_after_seconds = min(retry_after_seconds,86400) if type(retry_after_seconds) is int and retry_after_seconds>=0 else None
        self.sdk_requests_started=sdk_requests_started if type(sdk_requests_started) is int and 0<=sdk_requests_started<=32 else None


def safe_news_url(value: str, hosts: tuple[str, ...]) -> bool:
    if not isinstance(value, str) or len(value) > 400 or not re.fullmatch(r"https://[A-Za-z0-9.-]+(?:/[A-Za-z0-9._~/-]*)?", value):
        return False
    try:
        parsed = urlsplit(value)
        if parsed.hostname not in hosts:
            return False
        return not any(segment in (".", "..") or re.search(r"(?:api[_-]?key|token|password|secret|credential)",segment,re.I) for segment in parsed.path.split("/"))
    except ValueError:
        return False


class ProviderRequest(Contract):
    model_config=ConfigDict(hide_input_in_errors=True)
    provider: Provider = "fixture"
    operation: Operation
    symbol: Annotated[str, Field(min_length=1, max_length=24)]
    exchange: Annotated[str, Field(min_length=1, max_length=12)]
    currency: Currency
    start: date
    end: date
    as_of: datetime
    cadence: Literal["annual", "quarterly", "1d", "1wk", "1mo", "news"]
    adjustment: Literal["not_applicable", "unadjusted", "split_adjusted", "split_dividend_adjusted"]
    max_results: Annotated[int, Field(ge=1, le=20)] = 10

    _utc = field_validator("as_of")(utc)

    @field_validator("symbol", "exchange", "currency", mode="before")
    @classmethod
    def normalize(cls, value):
        if not isinstance(value, str) or not value.isascii():
            raise ValueError("Expected an ASCII identity")
        return value.strip().upper()

    @model_validator(mode="after")
    def shape(self):
        if self.provider == "fixture":
            if not re.fullmatch(r"DEMO-[A-Z0-9]{2,20}", self.symbol) or self.exchange not in ("DEMO-US", "DEMO-EU"):
                raise ValueError("Fictional request requires fictional ticker and venue")
        elif (not re.fullmatch(r"[A-Z][A-Z0-9-]{0,9}", self.symbol) or self.symbol.startswith("DEMO-")
              or not re.fullmatch(r"[A-Z0-9]{4}", self.exchange)):
            raise ValueError("Live request requires a plain ticker and explicit MIC venue")
        if self.operation == "news":
            if self.provider == "yfinance" or self.cadence != "news" or self.adjustment != "not_applicable":
                raise ValueError("News request mismatch")
        elif self.provider == "tavily":
            raise ValueError("Tavily is news-only")
        elif self.operation == "financials":
            if self.cadence not in ("annual", "quarterly") or self.adjustment != "not_applicable":
                raise ValueError("Financial request mismatch")
        elif self.cadence not in ("1d", "1wk", "1mo") or self.adjustment == "not_applicable":
            raise ValueError("Price request mismatch")
        if self.start > self.end or self.end > self.as_of.date() or (self.end-self.start).days > 366*6:
            raise ValueError("Invalid or excessive observation window")
        if self.operation == "news" and (self.end-self.start).days > 366:
            raise ValueError("News window exceeds one year")
        return self

    @property
    def mode(self):
        return "fictional" if self.provider == "fixture" else "live"

    @property
    def request_hash(self):
        return digest_text(canonical_model(self))

    @property
    def tool(self):
        return TOOL_NAMES[self.operation]

    @property
    def locator(self):
        if self.provider == "fixture":
            return f"fixture://v1/{self.symbol}/{self.operation}"
        if self.provider == "tavily":
            return "https://api.tavily.com/search"
        return f"https://finance.yahoo.com/quote/{self.symbol}/" + ("history/" if self.operation == "prices" else "financials/")

    def source(self):
        return SourceRef(source_id=stable_id("src", self.mode, self.provider, self.locator),
            mode=self.mode, provider=self.provider, locator=self.locator,
            rights="fictional_authored" if self.mode == "fictional" else "authorized",
            attribution="Authored fictional benchmark v1; not market data." if self.mode == "fictional" else "Local authorized vendor reference; not for publication")


class RuntimePolicy(Contract):
    mode: Literal["offline", "live"] = "offline"
    live_authorized: bool = False
    request_timeout_seconds: Annotated[float, Field(ge=.1, le=120)] = 15.0
    total_deadline_seconds: Annotated[float, Field(ge=.1, le=300)] = 45.0
    max_attempts: Annotated[int, Field(ge=1, le=4)] = 3
    max_sdk_requests: Annotated[int, Field(ge=1, le=32)] = 12
    backoff_seconds: Annotated[float, Field(ge=0, le=10)] = .5
    max_backoff_seconds: Annotated[float, Field(ge=0, le=30)] = 5.0
    retry_classes: tuple[Literal["timeout","rate_limit","transient"], ...] = ("timeout","rate_limit","transient")
    max_payload_bytes: Annotated[int, Field(ge=1024, le=2_000_000)] = 500_000
    cache_max_bytes: Annotated[int, Field(ge=4096, le=64_000_000)] = 8_000_000
    cache_max_entries: Annotated[int, Field(ge=1, le=2000)] = 128
    market_ttl_seconds: Annotated[int, Field(ge=0, le=86400)] = 3600
    news_ttl_seconds: Annotated[int, Field(ge=0, le=86400)] = 900
    fixture_ttl_seconds: Annotated[int, Field(ge=0, le=604800)] = 86400

    @model_validator(mode="after")
    def validate_limits(self):
        if len(set(self.retry_classes))!=len(self.retry_classes):
            raise ValueError("Duplicate retry class")
        if self.backoff_seconds > self.max_backoff_seconds:
            raise ValueError("Backoff exceeds maximum")
        if self.mode == "offline" and self.live_authorized:
            raise ValueError("Offline mode cannot enable live access")
        return self

    @classmethod
    def from_config(cls):
        # Fixed checked-in file; runtime flags are explicit operator configuration.
        import os
        with (ROOT/"config"/"defaults.toml").open("rb") as stream:
            defaults = tomllib.load(stream)
        values = dict(defaults["transport"])
        values["retry_classes"]=tuple(values["retry_classes"])
        values["mode"] = os.getenv("EQUITY_MODE", defaults["mode"])
        flag = os.getenv("EQUITY_LIVE_AUTHORIZED", "false")
        if flag not in ("true", "false"):
            raise ValueError("EQUITY_LIVE_AUTHORIZED must be true or false")
        values["live_authorized"] = flag == "true"
        return cls.model_validate(values)

    def ttl(self, request):
        return self.fixture_ttl_seconds if request.provider == "fixture" else self.news_ttl_seconds if request.operation == "news" else self.market_ttl_seconds


class SourceGrant(Contract):
    """Local operator attestation, never supplied by planner/user tool input."""
    model_config=ConfigDict(hide_input_in_errors=True)
    provider: Literal["yfinance", "tavily"]
    symbol: Annotated[str, Field(pattern=r"^[A-Z][A-Z0-9-]{0,9}$")]
    exchange: Annotated[str, Field(pattern=r"^[A-Z0-9]{4}$")]
    currency: Currency
    operation: Operation
    reviewed_at: datetime
    expires_at: datetime
    allowed_start: date
    allowed_end: date
    terms_reference: Annotated[str, Field(pattern=r"^[A-Za-z0-9_-]{1,80}$")]
    retention_seconds: Annotated[int, Field(ge=0, le=86400)]
    news_hosts: tuple[Annotated[str, Field(pattern=r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")], ...] = ()
    # Terms are checked outside the program; this is not proof of actual rights.
    fetch_permitted: Literal[True]
    endpoint_scope_permitted: Literal[True] # full bounded SDK endpoint, not just selected output dates
    business_metadata_permitted: bool = False # additional broad get_info endpoint review
    corporate_actions_permitted: bool = False # explicit permission for history actions

    _utc = field_validator("reviewed_at", "expires_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        if self.reviewed_at >= self.expires_at or self.allowed_start > self.allowed_end:
            raise ValueError("Invalid authorization window")
        if (self.provider == "tavily") != (self.operation == "news") or (self.operation == "news") != bool(self.news_hosts):
            raise ValueError("News authorization requires exact publisher hosts")
        if self.business_metadata_permitted and (self.provider!="yfinance" or self.operation!="financials"):
            raise ValueError("Business metadata grant applies only to yfinance financials")
        if self.corporate_actions_permitted and (self.provider!="yfinance" or self.operation!="prices"):
            raise ValueError("Corporate-action grant applies only to yfinance prices")
        if len(set(self.news_hosts)) != len(self.news_hosts):
            raise ValueError("Duplicate publisher host")
        return self

    def matches(self, request, at):
        return (self.provider, self.symbol, self.exchange, self.currency, self.operation) == (
            request.provider, request.symbol, request.exchange, request.currency, request.operation
        ) and self.reviewed_at <= at < self.expires_at and self.allowed_start <= request.start <= request.end <= self.allowed_end

    @property
    def fingerprint(self):
        return digest_text(canonical_model(self))


def load_local_grants():
    """Explicit fixed private file, no paths or rights from model/tool requests."""
    import os
    import stat
    folder=ROOT/"private"
    path=folder/"provider-grants.json"
    if folder.is_symlink() or path.is_symlink():
        raise ValueError("Invalid local grant file")
    if not path.exists():
        return ()
    try:
        fd=os.open(path,os.O_RDONLY|getattr(os,"O_NOFOLLOW",0)|getattr(os,"O_NONBLOCK",0))
        with os.fdopen(fd,"rb") as stream:
            info=os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode) or (os.name=="posix" and info.st_mode & 0o077):
                raise ValueError("Grant file requires private permissions")
            body=stream.read(65537)
        if len(body)>65536:
            raise ValueError("Grant file exceeds limit")
        return TypeAdapter(tuple[SourceGrant,...]).validate_json(body,strict=True)
    except (OSError,ValueError):
        raise ValueError("Invalid local grant file; no permissions loaded") from None


class TransportRow(Contract):
    kind: Literal["financial", "valuation", "business", "price", "action", "news"]
    observed_on: date
    period_start: date | None = None
    available_at: datetime | None = None
    data_json: Annotated[str, Field(min_length=2, max_length=12000)]
    # Exact original RFC6901-like pointer for scripted source rows only.
    source_pointer: Annotated[str, Field(pattern=r"^/[a-z_]+(?:/[0-9]+)?$")] | None = None

    _utc = field_validator("available_at")(lambda v: utc(v) if v is not None else None)

    @model_validator(mode="after")
    def validate_row(self):
        data = parse_canonical_json(self.data_json)
        if not isinstance(data, dict) or not data:
            raise ValueError("Expected nonempty row object")
        if self.period_start is not None and self.period_start > self.observed_on:
            raise ValueError("Reversed period")
        if self.kind != "financial" and self.period_start is not None:
            raise ValueError("Only financial rows have fiscal starts")
        return self


class VendorIdentity(Contract):
    symbol: Annotated[str,Field(pattern=r"^[A-Z][A-Z0-9-]{0,9}$")]
    exchange_code: Literal["NMS","NGM","NCM","NYQ","ASE"]
    trading_currency: Currency


class VendorMarketMetadata(Contract):
    """Current vendor metadata, never historical proof of currency, business or vintage."""
    instrument_type: Literal["EQUITY","INDEX","ETF","unknown"] = "unknown"
    exchange_timezone: Annotated[str,Field(pattern=r"^[A-Za-z0-9_+/-]{1,64}$")] | None = None
    reporting_currency_hint: Currency | None = None
    business_status: Literal["not_requested","not_authorized","missing","oversized","unverified"] = "not_requested"
    business_description: Annotated[str,Field(min_length=1,max_length=2000)] | None = None
    action_columns: tuple[Literal["split","dividend"], ...] = ()

    @model_validator(mode="after")
    def shape(self):
        if (self.business_status=="unverified")!=(self.business_description is not None):
            raise ValueError("Business metadata status mismatch")
        if self.exchange_timezone is not None:
            from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
            try:
                ZoneInfo(self.exchange_timezone)
            except (ValueError,ZoneInfoNotFoundError):
                raise ValueError("Unknown exchange timezone") from None
        if len(set(self.action_columns))!=len(self.action_columns):
            raise ValueError("Duplicate action columns")
        return self


class Capture(Contract):
    """Bounded source projection. No financial interpretation or approved observations."""
    request_hash: Digest
    provider_version: str
    source: SourceRef
    retrieved_at: datetime
    status: Literal["received", "no_results", "unverified"]
    rows: Annotated[tuple[TransportRow, ...], Field(max_length=MAX_ROWS)]
    vendor_identity: VendorIdentity | None = None
    market_metadata: VendorMarketMetadata | None = None
    original_payload_id: Identity | None = None
    original_content_sha256: Digest | None = None
    capture_id: Identity

    _utc = field_validator("retrieved_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        if (self.status == "no_results") != (not self.rows):
            raise ValueError("Empty response status mismatch")
        if self.source.mode == "fictional":
            if self.original_payload_id is None or self.original_content_sha256 is None:
                raise ValueError("Fixture requires original artifact")
        elif self.original_payload_id is not None or self.original_content_sha256 is not None:
            raise ValueError("Live response cannot assert fixture lineage")
        if (self.source.provider=="yfinance")!=(self.vendor_identity is not None):
            raise ValueError("Market capture requires exact returned vendor identity")
        if self.market_metadata is not None and self.source.provider!="yfinance":
            raise ValueError("Market metadata applies only to vendor market data")
        if self.status == "received" and any(r.available_at is None for r in self.rows):
            raise ValueError("Unknown publication/vintage cannot be received as verified")
        content = self.model_dump(mode="json", exclude={"capture_id"})
        if self.market_metadata is None:
            content.pop("market_metadata") # preserve prior fixture capture identity
        require_id(self.capture_id, stable_id("capture", content))
        return self

    def raw_payload(self):
        body = canonical_json([row.model_dump(mode="json") for row in self.rows])
        digest = digest_text(body)
        return RawPayload(payload_id=stable_id("raw", self.source.source_id,"received","json",digest,None,None),
            source_id=self.source.source_id,retrieved_at=self.retrieved_at,status="received",
            body_format="json",body=body,content_sha256=digest)

    def check_for(self, request: ProviderRequest, at: datetime, maximum: int, grant: SourceGrant | None):
        if self.request_hash != request.request_hash or self.source != request.source() or self.provider_version != VERSIONS[request.provider]:
            raise ProviderFailure("identity_mismatch")
        if self.vendor_identity is not None and (self.vendor_identity.symbol!=request.symbol or self.vendor_identity.trading_currency!=request.currency or request.exchange not in VENUES or self.vendor_identity.exchange_code not in VENUES[request.exchange][1]):
            raise ProviderFailure("identity_mismatch")
        if self.retrieved_at > at:
            raise ProviderFailure("look_ahead")
        if len(canonical_model(self).encode("utf-8")) > maximum:
            raise ProviderFailure("oversized")
        if request.provider != "fixture" and (grant is None or not grant.matches(request,at)):
            raise ProviderFailure("permission")
        if self.market_metadata and (self.market_metadata.business_status in ("unverified","missing","oversized") or self.market_metadata.reporting_currency_hint is not None):
            if request.operation!="financials" or grant is None or not grant.business_metadata_permitted:
                raise ProviderFailure("permission")
        if self.market_metadata and self.market_metadata.action_columns and (
            grant is None or not grant.corporate_actions_permitted or request.operation!="prices"):
            raise ProviderFailure("permission")
        allowed = {"financials": {"financial","valuation","business"}, "prices":{"price","action"}, "news":{"news"}}[request.operation]
        dates=set()
        for row in self.rows:
            if row.kind not in allowed:
                raise ProviderFailure("malformed")
            if not request.start <= row.observed_on <= request.end or (row.available_at is not None and row.available_at > min(request.as_of,self.retrieved_at)):
                raise ProviderFailure("look_ahead")
            key=(row.kind,row.observed_on,row.data_json)
            if key in dates and row.kind not in ("financial","price"):
                raise ProviderFailure("malformed") # historical duplicates handled explicitly by normalizer
            dates.add(key)
            data=parse_canonical_json(row.data_json)
            if request.provider == "fixture":
                if row.source_pointer is None:
                    raise ProviderFailure("malformed")
            elif row.source_pointer is not None:
                raise ProviderFailure("malformed")
            if row.kind=="action" and request.provider=="yfinance" and (
                self.market_metadata is None or data.get("kind") not in self.market_metadata.action_columns or row.available_at is not None):
                raise ProviderFailure("malformed")
            if row.kind == "news" and request.provider == "tavily":
                if set(data) != {"url"} or not safe_news_url(data["url"], grant.news_hosts):
                    raise ProviderFailure("permission")
            if row.available_at is not None and row.kind!="action" and row.available_at.date()<row.observed_on:
                raise ProviderFailure("malformed")
            if row.kind=="business" and (request.provider!="fixture" or set(data)!={"description"} or not isinstance(data["description"],str) or not data["description"].startswith("Fictional ")):
                raise ProviderFailure("malformed")
            if row.kind=="action" and (set(data)!={"kind","amount"} or data["kind"] not in ("split","dividend") or not isinstance(data["amount"],str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?",data["amount"])):
                raise ProviderFailure("malformed")
            if row.kind=="news" and request.provider=="fixture":
                prefix=f"fixture://v1/{request.symbol}/article-"
                if set(data)!={"publisher","title","excerpt","locator"} or any(not isinstance(v,str) for v in data.values()) or data["publisher"]!="Fictional Desk" or not data["locator"].startswith(prefix) or not data["locator"][len(prefix):].isdigit():
                    raise ProviderFailure("malformed")
            if row.kind in ("financial","price","valuation"):
                allowed_fields = {"financial":{"revenue","gross_profit","operating_income","net_income","ebitda",
                    "TotalRevenue","GrossProfit","OperatingIncome","NetIncome","EBITDA"},
                    "price":{"close","adjusted_close","Close","Adj Close"}, "valuation":{"market_cap","enterprise_value"}}[row.kind]
                if row.kind=="financial":
                    required={"revenue","gross_profit","operating_income","net_income","ebitda"} if request.provider=="fixture" else set()
                    permitted=required if request.provider=="fixture" else {"TotalRevenue","GrossProfit","OperatingIncome","NetIncome","EBITDA"}
                elif row.kind=="price":
                    required={"close" if request.adjustment=="unadjusted" else "adjusted_close"} if request.provider=="fixture" else {"Close"}
                    permitted=required
                else:
                    required=permitted={"market_cap","enterprise_value"}
                if not required <= set(data) <= permitted or not set(data) <= allowed_fields or any(v is not None and (not isinstance(v,str) or not re.fullmatch(r"-?[0-9]{1,24}(?:\.[0-9]{1,18})?",v)) for v in data.values()):
                    raise ProviderFailure("malformed")
        if request.operation == "news" and len(self.rows)>request.max_results:
            raise ProviderFailure("oversized")
        if request.provider != "fixture" and self.rows and self.status != "unverified":
            # Neither SDK guarantees point-in-time vintage for these historical requests.
            raise ProviderFailure("malformed")


def make_capture(request, retrieved, rows, status, original=None, vendor_identity=None, market_metadata=None):
    source=request.source()
    fields=dict(request_hash=request.request_hash,provider_version=VERSIONS[request.provider],
        source=source.model_dump(mode="json"),retrieved_at=retrieved.isoformat().replace("+00:00","Z"),
        rows=[r.model_dump(mode="json") for r in rows],status=status,
        vendor_identity=vendor_identity.model_dump(mode="json") if vendor_identity else None,
        original_payload_id=original.payload_id if original else None,
        original_content_sha256=original.content_sha256 if original else None)
    if market_metadata is not None:
        fields["market_metadata"]=market_metadata.model_dump(mode="json")
    return Capture.model_validate_json(canonical_json(dict(fields,capture_id=stable_id("capture",fields))))
