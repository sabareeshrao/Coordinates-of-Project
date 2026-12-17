"""Historical-only typed tools; exact fictional evidence or explicitly unverified SDK candidates."""
from __future__ import annotations

import calendar
from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import Literal

from pydantic import Field, model_validator

from data_contracts import (parse_canonical_json, raw_at, BusinessEvidence, Contract, CorporateAction, Currency, DataBundle,
    FiscalPeriod, Identity, Observation, PointInTime, SecurityIdentity, stable_id)
from provider_adapters import FixtureAdapter
from provider_contracts import ProviderFailure, ProviderRequest, RuntimePolicy, TransportRow, VendorMarketMetadata
from provider_gateway import ProviderGateway, ProviderResult, RequestAudit

FINANCIAL_FIELDS = ("revenue", "gross_profit", "operating_income", "net_income", "ebitda")
VENDOR_FIELDS = dict(zip(("TotalRevenue", "GrossProfit", "OperatingIncome", "NetIncome", "EBITDA"), FINANCIAL_FIELDS, strict=True))
Status = Literal["complete", "partial", "unverified", "unavailable", "failed"]
Convention = Literal["unadjusted", "split_adjusted"]
FISCAL_STALE_DAYS = 450
PRICE_STALE_DAYS = 7


class TickerRef(Contract):
    """Live routing identity, not a claim about historical reporting currency."""
    mode: Literal["fictional", "live"]
    symbol: str
    exchange: str
    trading_currency: Currency
    kind: Literal["issuer", "benchmark"]
    instrument_type: Literal["equity", "index", "etf", "unknown"]

    @property
    def security_id(self):
        return stable_id("sec", self.mode, self.exchange, self.symbol)

    @classmethod
    def fictional(cls, security: SecurityIdentity):
        return cls(mode="fictional", symbol=security.symbol, exchange=security.exchange,
                   trading_currency=security.trading_currency, kind=security.kind,
                   instrument_type="index" if security.kind == "benchmark" else "equity")

    @model_validator(mode="after")
    def shape(self):
        if self.kind == "benchmark" and self.instrument_type not in ("index", "etf"):
            raise ValueError("Explicit index or ETF benchmark required")
        if self.kind == "issuer" and self.instrument_type not in ("equity", "unknown"):
            raise ValueError("Issuer instrument type mismatch")
        # Apply same normalized identifier rules as the provider boundary.
        check = ProviderRequest(provider="fixture" if self.mode=="fictional" else "yfinance",
            operation="prices", symbol=self.symbol, exchange=self.exchange, currency=self.trading_currency,
            start=date(2020,1,1), end=date(2020,1,1), as_of=datetime.fromisoformat("2020-01-01T23:59:59Z"),
            cadence="1d", adjustment="split_adjusted")
        if (check.symbol,check.exchange)!=(self.symbol,self.exchange):
            raise ValueError("Ticker identity must be canonical")
        return self


class PriceWindow(Contract):
    start: date
    end: date

    @model_validator(mode="after")
    def shape(self):
        if self.start > self.end or (self.end-self.start).days > 366*6:
            raise ValueError("Invalid daily price window")
        return self


class Issue(Contract):
    code: str = Field(pattern=r"^[a-z_]+$", max_length=64)
    on: date | None = None


class AnnualStatement(Contract):
    period: FiscalPeriod
    published_at: datetime
    observations: tuple[Observation, ...]

    @model_validator(mode="after")
    def shape(self):
        if self.period.frequency!="annual" or tuple(o.context.metric for o in self.observations)!=FINANCIAL_FIELDS or any(
            o.context.basis!=self.period or o.available_at!=self.published_at for o in self.observations):
            raise ValueError("Annual fiscal period/field/publication mismatch")
        return self


class FinancialHistory(Contract):
    ticker: TickerRef
    audit: RequestAudit
    status: Status
    reporting_currency: Currency | None = None
    statements: tuple[AnnualStatement, ...] = ()
    business: BusinessEvidence | None = None
    issues: tuple[Issue, ...] = ()
    # Local-only vendor candidates; never approved evidence.
    unverified_rows: tuple[TransportRow, ...] = ()
    vendor_metadata: VendorMarketMetadata | None = None

    @property
    def allowed_observation_ids(self):
        return tuple(o.observation_id for s in self.statements for o in s.observations if o.status=="available")

    @property
    def unverified_financial_fields(self):
        # A local candidate view only: missing vendor fields stay null, never
        # become normalized Observation quantities, dates or approved lineage.
        return tuple((row.observed_on, {metric:parse_canonical_json(row.data_json).get(field)
            for field,metric in VENDOR_FIELDS.items()}) for row in self.unverified_rows if row.kind=="financial")

    @model_validator(mode="after")
    def shape(self):
        r=self.audit.request
        _identity(r,self.ticker,"financials")
        days=tuple(s.period.end for s in self.statements)
        if len(days)>5 or days!=tuple(sorted(set(days))):
            raise ValueError("Invalid annual statement inventory")
        if (self.statements or self.business) and self.audit.status!="received":
            raise ValueError("Historical facts require a received capture")
        if any(r.kind!="financial" for r in self.unverified_rows):
            raise ValueError("Unexpected financial candidate")
        if self.ticker.mode=="live" and (self.statements or self.business or self.reporting_currency is not None):
            raise ValueError("Unverified live data cannot become historical facts")
        if self.ticker.mode=="fictional" and (self.unverified_rows or self.vendor_metadata):
            raise ValueError("Fictional history has no vendor candidates")
        if any(o.context.security_id!=self.ticker.security_id or o.source_id!=self.audit.source_id or
               not r.start<=s.period.end<=r.end or o.available_at>r.as_of or
               (o.quantity and (o.quantity.currency!=self.reporting_currency or o.quantity.unit!="money" or o.quantity.scale!="million"))
               for s in self.statements for o in s.observations):
            raise ValueError("Statement identity/availability/currency mismatch")
        if self.business and (self.business.security_id!=self.ticker.security_id or self.business.available_at>r.as_of):
            raise ValueError("Business evidence identity mismatch")
        if self.status=="complete" and (len(days)!=5 or len(self.allowed_observation_ids)!=25 or self.business is None or self.issues):
            raise ValueError("Complete financial history requires all evidence")
        if self.status in ("failed","unavailable","unverified") and (self.statements or self.business):
            raise ValueError("Unavailable history cannot claim approved facts")
        return self


class PriceHistory(Contract):
    ticker: TickerRef
    audit: RequestAudit
    status: Status
    observations: tuple[Observation, ...] = ()
    actions: tuple[CorporateAction, ...] = ()
    issues: tuple[Issue, ...] = ()
    unverified_rows: tuple[TransportRow, ...] = ()
    vendor_metadata: VendorMarketMetadata | None = None

    @property
    def convention(self):
        return self.audit.request.adjustment

    @property
    def return_basis(self):
        return "price_only" if self.convention=="split_adjusted" else "raw_close_not_split_safe"

    @property
    def allowed_observation_ids(self):
        return tuple(o.observation_id for o in self.observations if o.status=="available")

    @model_validator(mode="after")
    def shape(self):
        r=self.audit.request
        _identity(r,self.ticker,"prices")
        if r.cadence!="1d" or r.adjustment not in ("unadjusted","split_adjusted"):
            raise ValueError("Unsupported historical price series convention")
        if any(not isinstance(o.context.basis,PointInTime) for o in self.observations):
            raise ValueError("Price series requires point observations")
        days=tuple(o.context.basis.on for o in self.observations)
        if days!=tuple(sorted(set(days))) or any(
            o.context.security_id!=self.ticker.security_id or o.source_id!=self.audit.source_id or
            o.context.metric!=("close" if r.adjustment=="unadjusted" else "adjusted_close") or
            o.context.adjustment!=r.adjustment or not r.start<=o.context.basis.on<=r.end or
            o.available_at is None or o.available_at>r.as_of or o.context.basis.on.weekday()>=5 or
            (o.quantity and o.quantity.currency!=r.currency) for o in self.observations):
            raise ValueError("Invalid price identity, ordering, date or convention")
        if any(a.security_id!=self.ticker.security_id or not r.start<=a.effective_on<=r.end or a.announced_at>r.as_of
               or (a.kind=="dividend" and a.quantity.currency!=r.currency) for a in self.actions):
            raise ValueError("Corporate action scope mismatch")
        if (self.observations or self.actions) and self.audit.status!="received":
            raise ValueError("Historical facts require a received capture")
        if len({a.action_id for a in self.actions})!=len(self.actions) or any(r.kind not in ("price","action") for r in self.unverified_rows):
            raise ValueError("Invalid action/candidate inventory")
        if self.ticker.mode=="live" and (self.observations or self.actions):
            raise ValueError("Live candidates have unverified adjustment vintage")
        if self.ticker.mode=="fictional" and (self.unverified_rows or self.vendor_metadata):
            raise ValueError("Fictional history has no vendor candidates")
        if self.status=="complete" and (len(self.allowed_observation_ids)<2 or self.issues):
            raise ValueError("Incomplete price coverage")
        if self.status in ("failed","unavailable","unverified") and (self.observations or self.actions):
            raise ValueError("Unavailable series cannot assert approved observations")
        return self


def _identity(request, ticker, operation):
    if (request.mode,request.symbol,request.exchange,request.operation)!=(ticker.mode,ticker.symbol,ticker.exchange,operation):
        raise ValueError("Ticker/request identity mismatch")
    if (operation=="prices" or ticker.mode=="live") and request.currency!=ticker.trading_currency:
        raise ValueError("Request trading currency mismatch")


def _issue(issues, code, day=None):
    item=Issue(code=code,on=day)
    if item not in issues:
        issues.append(item)


def _terminal(result):
    return "unavailable" if result.audit.status in ("no_results","unsupported") else "failed"


def _security(bundle, ticker):
    security=next((s for s in bundle.securities if s.security_id==ticker.security_id),None)
    if security is None or TickerRef.fictional(security)!=ticker:
        raise ValueError("Fictional security identity mismatch")
    return security


def _fixture_projection(result: ProviderResult, bundle: DataBundle, ticker: TickerRef):
    """Rebind a cached/returned projection to the original pinned artifact and scope.

    The projection is rebuilt locally, never treated as another provider call.
    Exact observation/evidence objects are separately selected from that bundle.
    """
    request=result.audit.request
    _security(bundle,ticker)
    from pathlib import Path
    expected=FixtureAdapter(bundle).fetch(request,RuntimePolicy(),None,0,Path("."))
    capture=result.capture
    if capture.status not in ("received","no_results") or (capture.original_payload_id,capture.original_content_sha256,capture.retrieved_at)!=(
        expected.original_payload_id,expected.original_content_sha256,expected.retrieved_at):
        raise ValueError("Capture original artifact mismatch")
    original=next(p for p in bundle.payloads if p.payload_id==expected.original_payload_id)
    if request.operation=="prices" and request.adjustment=="split_adjusted" and raw_at(original,"/adjustment")!="split_adjusted":
        raise ValueError("Unverified original adjustment convention")
    approved={e.record_id for e in bundle.evidence}
    prov={p.provenance_id for p in bundle.provenance if p.payload_id==expected.original_payload_id}
    observations={o.source_pointer:o for o in bundle.observations if o.payload_id==expected.original_payload_id
                  and o.context.security_id==ticker.security_id}
    return expected.rows,approved,prov,observations


def _group_rows(rows, expected, kind, issues):
    """Deduplicate identical rows; reject conflicting dates rather than pick a vintage."""
    groups={}
    for row in rows:
        if row.kind==kind:
            groups.setdefault(row.observed_on,[]).append(row)
    expected_rows=tuple(r for r in expected if r.kind==kind)
    accepted=[]
    for day,group in sorted(groups.items()):
        if len(group)>1:
            if any(r!=group[0] for r in group[1:]):
                _issue(issues,"conflicting_period_or_quote",day)
                continue
            _issue(issues,"duplicate_row",day)
        row=group[0]
        if kind=="financial":
            try:
                if row.period_start is None: raise ValueError("unknown start")
                FiscalPeriod(frequency="annual",fiscal_year=day.year,start=row.period_start,end=day)
            except ValueError:
                _issue(issues,"nonannual_or_unknown_period",day)
                continue
        if kind=="price" and day.weekday()>=5:
            _issue(issues,"nontrading_date_row",day)
            continue
        if row not in expected_rows:
            _issue(issues,"unverified_source_row",day)
            continue
        accepted.append(row)
    for row in expected_rows:
        if row not in accepted:
            _issue(issues,"missing_or_invalid_projection",row.observed_on)
    return accepted


def _live_issues(result, ticker, issues):
    capture=result.capture
    _issue(issues,"unknown_point_in_time_vintage")
    meta=capture.market_metadata
    if meta is None or meta.instrument_type.lower()!=ticker.instrument_type:
        _issue(issues,"unverified_instrument_type")
    if result.audit.request.operation=="financials":
        _issue(issues,"unknown_fiscal_start_filing_and_reporting_currency")
        if meta is None or meta.business_status!="unverified":
            _issue(issues,"business_metadata_unavailable")
        financial_rows=[r for r in capture.rows if r.kind=="financial"]
        if len({r.observed_on for r in financial_rows})<5:
            _issue(issues,"short_annual_history")
        if financial_rows and (result.audit.request.as_of.date()-max(r.observed_on for r in financial_rows)).days>FISCAL_STALE_DAYS:
            _issue(issues,"stale_fiscal_coverage")
        for row in financial_rows:
            values=parse_canonical_json(row.data_json)
            if any(values.get(field) is None for field in VENDOR_FIELDS):
                _issue(issues,"missing_financial_field",row.observed_on)
    else:
        _issue(issues,"unknown_adjustment_vintage")
        if not meta or not meta.exchange_timezone:
            _issue(issues,"unknown_exchange_timezone")
        if not meta or set(meta.action_columns)!={"split","dividend"}:
            _issue(issues,"incomplete_corporate_action_fields")
        prices=[r for r in capture.rows if r.kind=="price"]
        valid=[]
        for row in prices:
            value=parse_canonical_json(row.data_json).get("Close")
            if value is None:
                _issue(issues,"missing_quote",row.observed_on)
            elif Decimal(value)<=0:
                _issue(issues,"invalid_price_value",row.observed_on)
            else: valid.append(row.observed_on)
        valid=sorted(set(valid))
        if len(valid)<2:
            _issue(issues,"insufficient_quotes")
        if valid and (result.audit.request.end-valid[-1]).days>PRICE_STALE_DAYS:
            _issue(issues,"stale_last_quote")
    candidates=[r for r in capture.rows if r.kind in ("financial","price","action")]
    for kind in ("financial","price"):
        dates=[r.observed_on for r in candidates if r.kind==kind]
        for day in sorted(set(dates)):
            if dates.count(day)>1: _issue(issues,"possible_duplicate_or_restatement",day)
            if kind=="price" and day.weekday()>=5: _issue(issues,"nontrading_date_row",day)
    return tuple(candidates)


def normalize_financials(result: ProviderResult, ticker: TickerRef, bundle: DataBundle | None = None):
    _identity(result.audit.request,ticker,"financials")
    request=result.audit.request
    if request.cadence!="annual" or ticker.kind!="issuer":
        raise ValueError("Annual issuer financials only")
    base=dict(ticker=ticker,audit=result.audit)
    issues=[]
    capture=result.capture
    if capture is None:
        return FinancialHistory(**base,status=_terminal(result),issues=(Issue(code=result.audit.status),))
    if ticker.mode=="live":
        candidates=_live_issues(result,ticker,issues)
        present=candidates or (capture.market_metadata and capture.market_metadata.business_status=="unverified")
        if not candidates: _issue(issues,"no_results")
        return FinancialHistory(**base,status="unverified" if present else "unavailable",
            unverified_rows=candidates,vendor_metadata=capture.market_metadata,issues=tuple(issues))
    try:
        security=_security(bundle,ticker)
        expected,approved,prov,observations=_fixture_projection(result,bundle,ticker)
        if request.currency!=security.reporting_currency: raise ValueError("Reporting currency mismatch")
    except (ValueError,AttributeError,ProviderFailure):
        return FinancialHistory(**base,status="failed",issues=(Issue(code="unverified_source_artifact"),))
    statements=[]
    rows=_group_rows(capture.rows,expected,"financial",issues)
    if len(rows)>5: _issue(issues,"additional_annual_periods_omitted")
    for row in rows[-5:]:
        period=FiscalPeriod(frequency="annual",fiscal_year=row.observed_on.year,start=row.period_start,end=row.observed_on)
        found=tuple(observations.get(f"{row.source_pointer}/values/{m}") for m in FINANCIAL_FIELDS)
        if any(o is None or o.context.metric!=m or o.context.basis!=period or o.available_at!=row.available_at or
               o.provenance_id not in prov or (o.status=="available" and (o.observation_id not in approved or
               o.quantity.currency!=security.reporting_currency or o.quantity.scale!="million"))
               for m,o in zip(FINANCIAL_FIELDS,found,strict=True)):
            _issue(issues,"unverified_statement_lineage",row.observed_on)
            continue
        statements.append(AnnualStatement(period=period,published_at=row.available_at,observations=found))
        if any(o.status!="available" for o in found): _issue(issues,"missing_financial_field",row.observed_on)
    business=None
    for row in (r for r in capture.rows if r.kind=="business"):
        if row not in expected:
            _issue(issues,"unverified_business_row",row.observed_on)
        else:
            business=next((b for b in bundle.businesses if b.security_id==ticker.security_id and b.provenance_id in prov
                           and b.business_id in approved and b.source_pointer=="/business/description"
                           and b.available_at==row.available_at),None)
    if business is None: _issue(issues,"business_metadata_unavailable")
    if len(statements)<5: _issue(issues,"short_annual_history")
    if any(b.period.start!=a.period.end+timedelta(days=1) for a,b in zip(statements,statements[1:])):
        _issue(issues,"fiscal_gap_or_overlap")
    if statements and (request.as_of.date()-statements[-1].period.end).days>FISCAL_STALE_DAYS:
        _issue(issues,"stale_fiscal_coverage",statements[-1].period.end)
    status="unavailable" if not statements and business is None else "partial" if issues else "complete"
    return FinancialHistory(**base,status=status,reporting_currency=security.reporting_currency,
        statements=tuple(statements),business=business,issues=tuple(issues))


def normalize_prices(result: ProviderResult, ticker: TickerRef, bundle: DataBundle | None = None):
    _identity(result.audit.request,ticker,"prices")
    request=result.audit.request
    base=dict(ticker=ticker,audit=result.audit)
    issues=[]
    capture=result.capture
    if capture is None:
        return PriceHistory(**base,status=_terminal(result),issues=(Issue(code=result.audit.status),))
    if ticker.mode=="live":
        candidates=_live_issues(result,ticker,issues)
        if not candidates: _issue(issues,"no_results")
        return PriceHistory(**base,status="unverified" if candidates else "unavailable",
            unverified_rows=candidates,vendor_metadata=capture.market_metadata,issues=tuple(issues))
    try:
        expected,approved,prov,observations=_fixture_projection(result,bundle,ticker)
    except (ValueError,AttributeError,ProviderFailure):
        return PriceHistory(**base,status="failed",issues=(Issue(code="unverified_source_artifact"),))
    found=[]
    metric="close" if request.adjustment=="unadjusted" else "adjusted_close"
    for row in _group_rows(capture.rows,expected,"price",issues):
        obs=observations.get(f"{row.source_pointer}/{metric}")
        if (obs is None or obs.context.metric!=metric or obs.context.basis!=PointInTime(on=row.observed_on)
            or obs.context.adjustment!=request.adjustment or obs.available_at!=row.available_at or obs.provenance_id not in prov
            or (obs.status=="available" and (obs.observation_id not in approved or obs.quantity.currency!=request.currency))):
            _issue(issues,"unverified_price_lineage",row.observed_on)
            continue
        found.append(obs)
        if obs.status!="available": _issue(issues,"missing_quote",row.observed_on)
    actions=[]
    for row in (r for r in capture.rows if r.kind=="action"):
        action=next((a for a in bundle.actions if a.security_id==ticker.security_id and a.provenance_id in prov
            and a.action_id in approved and a.source_pointer==f"{row.source_pointer}/amount" and a.effective_on==row.observed_on
            and a.announced_at==row.available_at),None)
        if row not in expected or action is None:
            _issue(issues,"unverified_corporate_action",row.observed_on)
        else: actions.append(action)
    for row in expected:
        if row.kind=="action" and row not in capture.rows: _issue(issues,"missing_corporate_action",row.observed_on)
    for day in (request.start,request.end):
        if day.weekday()>=5: _issue(issues,"nontrading_window_boundary",day)
    valid=[o.context.basis.on for o in found if o.status=="available"]
    if len(valid)<2: _issue(issues,"insufficient_quotes")
    if valid and (valid[0]-request.start).days>PRICE_STALE_DAYS: _issue(issues,"late_first_quote",valid[0])
    if valid and (request.end-valid[-1]).days>PRICE_STALE_DAYS: _issue(issues,"stale_last_quote",valid[-1])
    for a,b in zip(valid,valid[1:]):
        if (b-a).days>3: _issue(issues,"sparse_or_gapped_dates",b)
    if request.adjustment=="unadjusted" and any(a.kind=="split" for a in actions):
        _issue(issues,"raw_close_crosses_split")
    status="unavailable" if not found and not actions else "partial" if issues else "complete"
    return PriceHistory(**base,status=status,observations=tuple(found),
        actions=tuple(sorted(actions,key=lambda a:(a.effective_on,a.kind))),issues=tuple(issues))


class AlignedDate(Contract):
    on: date
    target_observation_id: Identity
    benchmark_observation_id: Identity


class PriceAlignment(Contract):
    target_id: Identity
    benchmark_id: Identity
    status: Literal["comparable","insufficient","incompatible"]
    pairs: tuple[AlignedDate,...] = ()
    target_only_dates: tuple[date,...] = ()
    benchmark_only_dates: tuple[date,...] = ()
    issues: tuple[Issue,...] = ()

    @model_validator(mode="after")
    def shape(self):
        dates=tuple(p.on for p in self.pairs)
        if dates!=tuple(sorted(set(dates))) or (self.status=="comparable" and len(dates)<2):
            raise ValueError("Invalid aligned date inventory")
        if self.status=="incompatible" and self.pairs:
            raise ValueError("Incompatible series cannot provide aligned inputs")
        return self


def align_price_history(target: PriceHistory, benchmark: PriceHistory):
    """Common actual valid dates, no interpolation, return arithmetic or FX conversion."""
    target=PriceHistory.model_validate(target)
    benchmark=PriceHistory.model_validate(benchmark)
    a,b=target.audit.request,benchmark.audit.request
    base=dict(target_id=target.ticker.security_id,benchmark_id=benchmark.ticker.security_id)
    issues=[]
    if (target.ticker.kind!="issuer" or benchmark.ticker.kind!="benchmark" or base["target_id"]==base["benchmark_id"]
        or (a.mode,a.currency,a.adjustment,a.start,a.end,a.as_of)!=(b.mode,b.currency,b.adjustment,b.start,b.end,b.as_of)):
        return PriceAlignment(**base,status="incompatible",issues=(Issue(code="incompatible_series"),))
    if a.adjustment!="split_adjusted":
        return PriceAlignment(**base,status="incompatible",issues=(Issue(code="raw_close_not_split_safe"),))
    # Never use unverifiable source projections/corporate actions for comparisons.
    blocking={"conflicting_period_or_quote","missing_or_invalid_projection","unverified_source_row",
              "unverified_price_lineage","unverified_corporate_action","missing_corporate_action",
              "nontrading_date_row","stale_last_quote","late_first_quote"}
    if any(i.code in blocking for i in (*target.issues,*benchmark.issues)):
        _issue(issues,"incomplete_series_provenance_or_endpoints")
    left={o.context.basis.on:o.observation_id for o in target.observations if o.status=="available"}
    right={o.context.basis.on:o.observation_id for o in benchmark.observations if o.status=="available"}
    common=sorted(left.keys()&right.keys())
    if len(common)<2: _issue(issues,"insufficient_common_dates")
    if common and ((common[0]-a.start).days>PRICE_STALE_DAYS or (a.end-common[-1]).days>PRICE_STALE_DAYS):
        _issue(issues,"incomplete_common_endpoints")
    return PriceAlignment(**base,status="insufficient" if issues else "comparable",
        pairs=tuple(AlignedDate(on=d,target_observation_id=left[d],benchmark_observation_id=right[d]) for d in common),
        target_only_dates=tuple(sorted(left.keys()-right.keys())),benchmark_only_dates=tuple(sorted(right.keys()-left.keys())),
        issues=tuple(issues))


class HistoricalTools:
    """Default fixed fictional snapshot; live requires an explicit gateway and UTC cutoff."""
    def __init__(self, gateway=None, *, as_of=None):
        self.gateway=gateway or ProviderGateway(policy=RuntimePolicy())
        self.bundle=None
        if self.gateway.policy.mode=="offline":
            if self.gateway.fixture is None: self.gateway.fixture=FixtureAdapter.from_generated()
            self.bundle=self.gateway.fixture.bundle
            self.as_of=as_of if as_of is not None else self.bundle.as_of
        else:
            if as_of is None: raise ValueError("Live mode requires an explicit as-of cutoff")
            self.as_of=as_of

    def _ticker(self,ticker):
        if isinstance(ticker,TickerRef):
            return TickerRef.model_validate(ticker)
        if self.bundle is not None and isinstance(ticker,str):
            security=next((s for s in self.bundle.securities if s.symbol==ticker.strip().upper()),None)
            if security is not None:
                return TickerRef.fictional(security)
        raise ValueError("Unknown fictional symbol; live requires explicit ticker identity")

    def _financial_result(self,ref,cancel=None):
        ref=self._ticker(ref)
        if ref.kind!="issuer": raise ValueError("Financial statements require an issuer")
        currency=ref.trading_currency
        if self.bundle is not None and ref.mode=="fictional":
            currency=_security(self.bundle,ref).reporting_currency
        request=ProviderRequest(provider="fixture" if ref.mode=="fictional" else "yfinance", operation="financials",
            symbol=ref.symbol,exchange=ref.exchange,currency=currency,start=date(self.as_of.year-5,1,1),
            end=self.as_of.date(),as_of=self.as_of,cadence="annual",adjustment="not_applicable")
        return self.gateway.execute(request,cancel=cancel)

    def get_financials(self,ticker,cancel=None):
        ref=self._ticker(ticker)
        return normalize_financials(self._financial_result(ref,cancel),ref,self.bundle)

    def get_price_history(self,ticker,period="1y",*,adjustment: Convention="split_adjusted",cancel=None):
        ref=self._ticker(ticker)
        if isinstance(period,str):
            months={"1mo":1,"3mo":3,"6mo":6,"1y":12,"5y":60}.get(period)
            if months is None: raise ValueError("Unsupported period")
            end=self.as_of.date()
            year,month=divmod(end.year*12+end.month-1-months,12)
            start=date(year,month+1,min(end.day,calendar.monthrange(year,month+1)[1]))
            period=PriceWindow(start=start,end=end)
        period=PriceWindow.model_validate(period)
        if adjustment not in ("unadjusted","split_adjusted"): raise ValueError("Unsupported price convention")
        request=ProviderRequest(provider="fixture" if ref.mode=="fictional" else "yfinance", operation="prices",
            symbol=ref.symbol,exchange=ref.exchange,currency=ref.trading_currency,start=period.start,end=period.end,
            as_of=self.as_of,cadence="1d",adjustment=adjustment)
        return normalize_prices(self.gateway.execute(request,cancel=cancel),ref,self.bundle)
