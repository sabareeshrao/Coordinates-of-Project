"""Narrow annual peer presentation metrics, not a general calculation engine."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal, ROUND_HALF_EVEN, localcontext
from pathlib import Path
from typing import Literal

from pydantic import Field, model_validator

from data_contracts import (BusinessEvidence, CalculatedMetric, Contract, Currency, DataBundle, Digest,
    FiscalPeriod, Identity, InputReference, MetricContext, Observation, PointInTime, Quantity, SCALE_FACTORS,
    canonical_json, check_calculation_context, digest_text, stable_id)
from historical_tools import (FISCAL_STALE_DAYS, PRICE_STALE_DAYS, HistoricalTools, Issue, TickerRef,
    _fixture_projection, _group_rows, _identity, _issue, _security, normalize_financials)
from provider_contracts import ProviderFailure, VendorMarketMetadata
from provider_gateway import RequestAudit

METRICS = {
    "pe": ("market_cap","net_income"),
    "ev_ebitda": ("enterprise_value","ebitda"),
    "gross_margin": ("gross_profit","revenue"),
    "operating_margin": ("operating_income","revenue"),
    "net_margin": ("net_income","revenue"),
}
MetricName = Literal["pe","ev_ebitda","gross_margin","operating_margin","net_margin"]
MeasureStatus = Literal["available","missing","inapplicable","unverified","stale"]
MeasureReason = Literal["source_inputs_missing","nonpositive_denominator","nonpositive_valuation",
    "incompatible_input_basis","unverified_source","stale_fiscal_period","stale_valuation_point","numeric_precision_limit"]
BLOCKING = frozenset(("conflicting_period_or_quote","missing_or_invalid_projection","unverified_source_row",
                      "nonannual_or_unknown_period","unverified_statement_lineage","unverified_valuation_lineage",
                      "fiscal_gap_or_overlap","unverified_source_artifact"))
MANIFEST_PATH=Path(__file__).resolve().parent/"fixtures"/"peer-selection.json"


class PeerSelection(Contract):
    target_symbol: str
    peer_symbol: str
    comparison_group: str
    reporting_currency: Currency
    fiscal_end_month: int = Field(ge=1,le=12)
    target_business_id: Identity
    peer_business_id: Identity
    rationale: Literal["author_selected_same_fictional_software_group"]
    limitations: tuple[Literal["no_independent_sector_taxonomy","different_issuer_scale","unknown_capital_structure"],...]

    @model_validator(mode="after")
    def shape(self):
        if self.target_symbol==self.peer_symbol or set(self.limitations)!={
            "no_independent_sector_taxonomy","different_issuer_scale","unknown_capital_structure"}:
            raise ValueError("Invalid peer selection rationale")
        return self


class PeerSelectionManifest(Contract):
    version: Literal["fictional-peer-selection-v1"]
    fixture_bundle_sha256: Digest
    as_of: datetime
    selections: tuple[PeerSelection,...]

    @model_validator(mode="after")
    def shape(self):
        pairs=[(s.target_symbol,s.peer_symbol) for s in self.selections]
        if len(set(pairs))!=len(pairs) or any(sum(t==x for t,p in pairs)>3 for x,p in pairs):
            raise ValueError("Duplicate or excess peer selection")
        return self

    def verify(self,bundle: DataBundle):
        if (self.as_of!=bundle.as_of or self.fixture_bundle_sha256!=
            digest_text(canonical_json(bundle.model_dump(mode="json"))+"\n")):
            raise ValueError("Peer manifest snapshot mismatch")
        securities={s.symbol:s for s in bundle.securities}
        businesses={b.business_id:b for b in bundle.businesses}
        approved={e.record_id for e in bundle.evidence if e.kind=="business"}
        for selection in self.selections:
            a,b=(securities.get(x) for x in (selection.target_symbol,selection.peer_symbol))
            if a is None or b is None or any(s.kind!="issuer" or s.comparison_group!=selection.comparison_group
                or s.reporting_currency!=selection.reporting_currency for s in (a,b)):
                raise ValueError("Peer manifest group/identity mismatch")
            for sec,bid in ((a,selection.target_business_id),(b,selection.peer_business_id)):
                evidence=businesses.get(bid)
                periods=[o.context.basis for o in bundle.observations if o.context.security_id==sec.security_id
                    and o.context.metric=="revenue" and isinstance(o.context.basis,FiscalPeriod)]
                if (bid not in approved or evidence is None or evidence.security_id!=sec.security_id or not periods
                    or any(p.end.month!=selection.fiscal_end_month for p in periods)):
                    raise ValueError("Peer manifest evidence/period mismatch")
        return self


def load_peer_manifest(bundle):
    return PeerSelectionManifest.model_validate_json(MANIFEST_PATH.read_bytes()).verify(bundle)


class PeerMeasure(Contract):
    metric: MetricName
    status: MeasureStatus
    numerator_id: Identity | None = None
    denominator_id: Identity | None = None
    calculation: CalculatedMetric | None = None
    reason: MeasureReason | None = None

    @model_validator(mode="after")
    def shape(self):
        if self.status=="available":
            c=self.calculation
            if c is None or c.status!="available" or c.context.metric!=self.metric or self.reason is not None or (
                tuple(r.record_id for r in c.inputs)!=(self.numerator_id,self.denominator_id)):
                raise ValueError("Available peer metric requires exact calculation lineage")
        elif self.calculation is not None or self.reason is None:
            raise ValueError("Unavailable peer metric must not carry a ratio")
        return self


def _calculate(metric, numerator, denominator, as_of, *, blocked=False, historical_margin=False):
    """Shared exact ratio primitive; historical margins do not claim current coverage."""
    base=dict(metric=metric,numerator_id=numerator.observation_id if numerator else None,
              denominator_id=denominator.observation_id if denominator else None)
    def fail(status,reason):
        return PeerMeasure(**base,status=status,reason=reason)
    if blocked:
        return fail("unverified","unverified_source")
    if any(o is None or o.status!="available" or o.quantity is None for o in (numerator,denominator)):
        return fail("missing","source_inputs_missing")
    a,b=numerator,denominator
    x,y=a.context,b.context
    valuation=metric in ("pe","ev_ebitda")
    if (x.metric,y.metric)!=METRICS[metric] or x.security_id!=y.security_id or not isinstance(y.basis,FiscalPeriod) or (
        y.basis.frequency!="annual" or a.available_at is None or b.available_at is None
        or a.available_at>as_of or b.available_at>as_of or y.basis.end>as_of.date()
        or a.quantity.unit!="money" or b.quantity.unit!="money" or a.quantity.currency!=b.quantity.currency):
        return fail("unverified","incompatible_input_basis")
    if valuation:
        if not isinstance(x.basis,PointInTime) or y.basis.end>x.basis.on or b.available_at>a.available_at or x.basis.on>as_of.date():
            return fail("unverified","incompatible_input_basis")
        if (as_of.date()-x.basis.on).days>PRICE_STALE_DAYS:
            return fail("stale","stale_valuation_point")
    elif x.basis!=y.basis:
        return fail("unverified","incompatible_input_basis")
    if b.quantity.amount<=0:
        return fail("inapplicable","nonpositive_denominator")
    if valuation and a.quantity.amount<=0:
        return fail("inapplicable","nonpositive_valuation")
    if (valuation or not historical_margin) and (as_of.date()-y.basis.end).days>FISCAL_STALE_DAYS:
        return fail("stale","stale_fiscal_period")
    with localcontext() as ctx:
        ctx.prec=80
        value=(a.quantity.amount*SCALE_FACTORS[a.quantity.scale])/(b.quantity.amount*SCALE_FACTORS[b.quantity.scale])
        rounded=value.quantize(Decimal("0.000000000001"),rounding=ROUND_HALF_EVEN)
    try:
        if rounded==0 and value!=0: raise ValueError("Rounded nonzero to zero")
        quantity=Quantity(amount=rounded,unit="multiple" if valuation else "ratio")
    except ValueError:
        return fail("inapplicable","numeric_precision_limit")
    context=MetricContext(security_id=x.security_id,metric=metric,basis=x.basis)
    fields=dict(context=context.model_dump(mode="json"),operation="valuation" if valuation else "margin",
                inputs=[InputReference(role=r,record_id=o.observation_id,kind="observation").model_dump(mode="json")
                    for r,o in (("numerator",a),("denominator",b))],
                method_version="1.0", status="available",quantity=quantity.model_dump(mode="json"),reason=None)
    fingerprint=digest_text(canonical_json(fields))
    calculated=CalculatedMetric.model_validate_json(canonical_json(dict(fields,content_sha256=fingerprint,
        calculation_id=stable_id("calc",fingerprint))))
    check_calculation_context(calculated,[a,b],{})
    return PeerMeasure(**base,status="available",calculation=calculated)


class PeerIssuer(Contract):
    ticker: TickerRef
    audit: RequestAudit
    reporting_currency: Currency | None = None
    latest_period: FiscalPeriod | None = None
    business: BusinessEvidence | None = None
    observations: tuple[Observation,...] = ()
    measures: tuple[PeerMeasure,...]
    issues: tuple[Issue,...] = ()
    vendor_metadata: VendorMarketMetadata | None = None

    @model_validator(mode="after")
    def shape(self):
        request=self.audit.request
        _identity(request,self.ticker,"financials")
        if self.ticker.kind!="issuer" or tuple(m.metric for m in self.measures)!=tuple(METRICS):
            raise ValueError("Invalid issuer measure inventory")
        if self.ticker.mode=="live" and (self.observations or self.latest_period or self.business or self.reporting_currency):
            raise ValueError("Unverified live issuer cannot assert facts")
        if self.ticker.mode=="fictional" and self.vendor_metadata:
            raise ValueError("Fictional issuer cannot assert live metadata")
        by_metric={o.context.metric:o for o in self.observations}
        if len(by_metric)!=len(self.observations) or not set(by_metric)<={"market_cap","enterprise_value","revenue","gross_profit","operating_income","net_income","ebitda"}:
            raise ValueError("Invalid issuer observation inventory")
        for o in self.observations:
            if (self.audit.status!="received" or o.context.security_id!=self.ticker.security_id or o.source_id!=self.audit.source_id
                or o.available_at is None or o.available_at>request.as_of):
                raise ValueError("Issuer source/availability mismatch")
            if isinstance(o.context.basis,FiscalPeriod):
                if o.context.basis!=self.latest_period or (o.quantity and o.quantity.currency!=self.reporting_currency):
                    raise ValueError("Issuer fiscal period/currency mismatch")
            elif not isinstance(o.context.basis,PointInTime) or (o.quantity and o.quantity.currency!=self.ticker.trading_currency):
                raise ValueError("Issuer valuation point/currency mismatch")
        if self.business and (self.business.security_id!=self.ticker.security_id or self.business.available_at>request.as_of):
            raise ValueError("Issuer business evidence mismatch")
        blocked=self.ticker.mode=="live" or any(i.code in BLOCKING for i in self.issues)
        expected=tuple(_calculate(m,by_metric.get(a),by_metric.get(b),request.as_of,blocked=blocked)
                       for m,(a,b) in METRICS.items())
        if self.measures!=expected:
            raise ValueError("Peer measure arithmetic or source lineage mismatch")
        return self


class MetricComparison(Contract):
    metric: MetricName
    status: Literal["comparable","incompatible","unavailable"]
    reason: Literal["selection_not_supported","currency_mismatch","fiscal_period_mismatch","valuation_date_mismatch","metric_unavailable"] | None = None
    target_calculation_id: Identity | None = None
    peer_calculation_id: Identity | None = None

    @model_validator(mode="after")
    def shape(self):
        if self.status=="comparable":
            if self.reason is not None or self.target_calculation_id is None or self.peer_calculation_id is None:
                raise ValueError("Comparable pair requires both calculation IDs")
        elif self.reason is None or self.target_calculation_id is not None or self.peer_calculation_id is not None:
            raise ValueError("Noncomparable pair cannot expose comparison inputs")
        return self


class PeerComparison(Contract):
    target_id: Identity
    peer_id: Identity
    selection: PeerSelection | None = None
    metrics: tuple[MetricComparison,...]


def compare_peer(target: PeerIssuer, peer: PeerIssuer, selection: PeerSelection | None):
    """No ranking, median, valuation inference, FX or cross-period normalization."""
    reviewed=selection is not None and target.business is not None and peer.business is not None and (
        selection.target_symbol,selection.peer_symbol,selection.target_business_id,selection.peer_business_id)==(
        target.ticker.symbol,peer.ticker.symbol,target.business.business_id,peer.business.business_id)
    reviewed=reviewed and target.reporting_currency==peer.reporting_currency==selection.reporting_currency and (
        target.latest_period is not None and peer.latest_period is not None and
        target.latest_period.end.month==peer.latest_period.end.month==selection.fiscal_end_month)
    metrics=[]
    for a,b in zip(target.measures,peer.measures,strict=True):
        reason=None
        if target.ticker.mode!=peer.ticker.mode or (
            target.reporting_currency is not None and peer.reporting_currency is not None and
            (target.reporting_currency,target.ticker.trading_currency)!=(peer.reporting_currency,peer.ticker.trading_currency)):
            reason="currency_mismatch"
        elif target.latest_period is not None and peer.latest_period is not None and target.latest_period!=peer.latest_period:
            reason="fiscal_period_mismatch"
        elif not reviewed:
            reason="selection_not_supported"
        elif target.audit.request.as_of!=peer.audit.request.as_of or a.status!="available" or b.status!="available":
            reason="metric_unavailable"
        elif a.metric in ("pe","ev_ebitda") and a.calculation.context.basis!=b.calculation.context.basis:
            reason="valuation_date_mismatch"
        metrics.append(MetricComparison(metric=a.metric,status=("unavailable" if reason=="metric_unavailable" else "incompatible")
             if reason else "comparable",reason=reason,target_calculation_id=a.calculation.calculation_id if not reason else None,
             peer_calculation_id=b.calculation.calculation_id if not reason else None))
    return PeerComparison(target_id=target.ticker.security_id,peer_id=peer.ticker.security_id,
        selection=selection if reviewed else None,metrics=tuple(metrics))


class PeerReport(Contract):
    target: PeerIssuer
    peers: tuple[PeerIssuer,...] = Field(max_length=3)
    comparisons: tuple[PeerComparison,...]
    manifest_sha256: Digest | None = None

    @property
    def comparable_count(self):
        return sum(m.status=="comparable" for pair in self.comparisons for m in pair.metrics)

    @property
    def status(self):
        count=self.comparable_count
        return "no_comparable_result" if count==0 else "comparable" if count==5*len(self.peers) else "partial"

    @model_validator(mode="after")
    def shape(self):
        ids=[r.ticker.security_id for r in (self.target,*self.peers)]
        if len(ids)!=len(set(ids)) or len(self.comparisons)!=len(self.peers) or any(
            p.audit.request.as_of!=self.target.audit.request.as_of for p in self.peers):
            raise ValueError("Invalid peer report identities/cutoff")
        if (any(c.selection is not None for c in self.comparisons) and self.manifest_sha256 is None) or any(
            c!=compare_peer(self.target,p,c.selection) for c,p in zip(self.comparisons,self.peers,strict=True)):
            raise ValueError("Invalid peer comparison report")
        return self


def normalize_peer(result,ticker,bundle):
    financial=normalize_financials(result,ticker,bundle)
    observations=[]
    issues=list(financial.issues)
    latest=financial.statements[-1] if financial.statements else None
    if latest: observations.extend(latest.observations)
    if ticker.mode=="fictional" and result.capture is not None and result.audit.status=="received":
        try:
            security=_security(bundle,ticker)
            expected,approved,prov,original=_fixture_projection(result,bundle,ticker)
            vals=_group_rows(result.capture.rows,expected,"valuation",issues)
            for row in vals[-1:]:
                for metric in ("market_cap","enterprise_value"):
                    obs=original.get(f"{row.source_pointer}/{metric}")
                    if (obs is None or obs.context.metric!=metric or obs.context.basis!=PointInTime(on=row.observed_on) or
                        obs.available_at!=row.available_at or obs.provenance_id not in prov or (
                        obs.status=="available" and (obs.observation_id not in approved or obs.quantity.currency!=security.trading_currency
                                                      or obs.quantity.unit!="money"))):
                        _issue(issues,"unverified_valuation_lineage",row.observed_on)
                    else: observations.append(obs)
        except (ValueError,AttributeError,ProviderFailure):
            _issue(issues,"unverified_source_artifact")
    if not any(o.context.metric=="market_cap" for o in observations):
        _issue(issues,"missing_valuation_inputs")
    by_metric={o.context.metric:o for o in observations}
    blocked=ticker.mode=="live" or any(i.code in BLOCKING for i in issues)
    measures=tuple(_calculate(m,by_metric.get(a),by_metric.get(b),result.audit.request.as_of,blocked=blocked)
                   for m,(a,b) in METRICS.items())
    return PeerIssuer(ticker=ticker,audit=result.audit,reporting_currency=financial.reporting_currency,
        latest_period=latest.period if latest else None,business=financial.business,observations=tuple(observations),
        measures=measures,issues=tuple(issues),vendor_metadata=financial.vendor_metadata)


class PeerTools(HistoricalTools):
    def get_peers_metrics(self,tickers,cancel=None):
        # Explicit target first; no implicit ticker discovery or similarity ranking.
        if not isinstance(tickers,(list,tuple)) or not 1<=len(tickers)<=4:
            raise ValueError("Supply target and at most three explicitly selected peers")
        refs=tuple(self._ticker(t) for t in tickers)
        if any(r.kind!="issuer" or r.mode!=refs[0].mode for r in refs) or len({r.security_id for r in refs})!=len(refs):
            raise ValueError("Unique issuer identities in the same mode required")
        manifest=load_peer_manifest(self.bundle) if refs[0].mode=="fictional" and self.bundle is not None else None
        selections={(s.target_symbol,s.peer_symbol):s for s in manifest.selections} if manifest else {}
        # Stop upstream fetches after a terminal rate/permission failure,
        # while preserving typed no-fetch cancellation audits for remaining peers.
        from threading import Event
        halted=Event()
        class PeerCancel:
            def is_set(self): return halted.is_set() or (cancel is not None and cancel.is_set())
            def wait(self,seconds):
                from time import monotonic
                end=monotonic()+seconds
                while not self.is_set() and monotonic()<end:
                    halted.wait(min(.025,max(0,end-monotonic())))
                return self.is_set()
        records=[]
        for ref in refs:
            raw=self._financial_result(ref,PeerCancel())
            records.append(normalize_peer(raw,ref,self.bundle))
            if raw.audit.status in ("rate_limit","permission","authentication","live_disabled","quota"):
                halted.set()
        records=tuple(records)
        target,*peers=records
        return PeerReport(target=target,peers=tuple(peers),
            comparisons=tuple(compare_peer(target,p,selections.get((target.ticker.symbol,p.ticker.symbol))) for p in peers),
            manifest_sha256=digest_text(MANIFEST_PATH.read_text(encoding="utf-8")) if manifest else None)
