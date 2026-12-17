"""Provider-neutral, versioned contracts. Validation only; no network or financial execution."""
from __future__ import annotations

import hashlib
import json
import re
from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_serializer, field_validator, model_validator

SCHEMA_VERSION = "1.0"
Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
ShortText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
Digest = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]
Identity = Annotated[str, StringConstraints(pattern=r"^[a-z]+_[0-9a-f]{64}$")]
Currency = Literal["USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF", "INR", "HKD", "SGD", "CNY", "KRW", "SEK", "NOK", "DKK", "NZD"]
Mode = Literal["fictional", "live"]
ValueStatus = Literal["available", "missing", "unsupported", "stale", "unverified", "failed"]
Unit = Literal["money", "money_per_share", "shares", "ratio", "multiple"]
Scale = Literal["one", "thousand", "million", "billion"]
Adjustment = Literal["not_applicable", "unadjusted", "split_adjusted", "split_dividend_adjusted"]
RawMetric = Literal["revenue", "gross_profit", "operating_income", "net_income", "ebitda",
                    "market_cap", "enterprise_value", "close", "adjusted_close"]
DerivedMetric = Literal["gross_margin", "operating_margin", "net_margin", "revenue_cagr",
                        "price_return", "benchmark_return", "relative_return", "pe", "ev_ebitda"]
Metric = RawMetric | DerivedMetric
ToolName = Literal["get_financials", "get_price_history", "get_peers_metrics", "search_news", "python_calc"]
SCALE_FACTORS = {"one": Decimal(1), "thousand": Decimal(1000), "million": Decimal(1000000), "billion": Decimal(1000000000)}
FISCAL_METRICS = {"revenue", "gross_profit", "operating_income", "net_income", "ebitda", "gross_margin", "operating_margin", "net_margin"}
WINDOW_METRICS = {"revenue_cagr", "price_return", "benchmark_return", "relative_return"}
PRICE_METRICS = {"close", "adjusted_close", "price_return", "benchmark_return", "relative_return"}
RAW_METRICS = {"revenue", "gross_profit", "operating_income", "net_income", "ebitda", "market_cap", "enterprise_value", "close", "adjusted_close"}


def canonical_json(value: object) -> str:
    """Canonical JSON for exact UTF-8 hashes; rejects non-finite JSON numbers."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def stable_id(namespace: str, *parts: object) -> str:
    if not re.fullmatch(r"[a-z]+", namespace):
        raise ValueError("Invalid identity namespace")
    return namespace + "_" + digest_text(canonical_json([namespace, *parts]))


def require_id(value: str, expected: str) -> None:
    if value != expected:
        raise ValueError("Identity does not match canonical content")


def parse_canonical_json(body: str) -> object:
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON object key")
            result[key] = value
        return result

    def no_constant(value):
        raise ValueError("Nonfinite JSON constant")

    parsed = json.loads(body, object_pairs_hook=unique_pairs, parse_constant=no_constant)
    if canonical_json(parsed) != body:
        raise ValueError("JSON must be canonical")
    return parsed


def raw_at(payload, pointer: str):
    if payload.status != "received" or not pointer.startswith("/"):
        raise ValueError("Source pointer requires received JSON artifact")
    parse_canonical_json(payload.body)
    node = json.loads(payload.body, parse_float=Decimal)
    for part in pointer[1:].split("/"):
        if re.search(r"~(?![01])", part):
            raise ValueError("Invalid JSON pointer escape")
        token = part.replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict) and token in node:
            node = node[token]
        elif isinstance(node, list) and re.fullmatch(r"0|[1-9][0-9]*", token) and int(token) < len(node):
            node = node[int(token)]
        else:
            raise ValueError("Source pointer does not resolve")
    return node


def raw_number_matches(payload, pointer: str, quantity):
    raw = raw_at(payload, pointer)
    if isinstance(raw, bool) or not isinstance(raw, (str, int, Decimal)):
        raise ValueError("Observation pointer must identify source numeric scalar")
    try:
        value = Decimal(str(raw))
    except Exception as exc:
        raise ValueError("Invalid source numeric scalar") from exc
    if not value.is_finite() or value != quantity.amount:
        raise ValueError("Observation value differs from recorded source scalar")


def utc(value: datetime) -> datetime:
    if value.utcoffset() != timedelta(0):
        raise ValueError("Timestamp must include UTC offset")
    return value


def index_unique(records, id_field: str):
    result = {}
    for record in records:
        key = getattr(record, id_field)
        if key in result:
            raise ValueError(f"Duplicate {id_field}")
        result[key] = record
    return result


def distinct(values, label: str):
    if len(values) != len(set(values)):
        raise ValueError(f"Duplicate {label}")


def lookup(index, key, label: str):
    if key not in index:
        raise ValueError(f"Unknown {label}: {key}")
    return index[key]


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True, revalidate_instances="always", validate_default=True)


class Quantity(Contract):
    amount: Decimal
    unit: Unit
    currency: Currency | None = None
    scale: Scale = "one"

    @field_validator("amount", mode="before")
    @classmethod
    def decimal_only(cls, value):
        # Wire format is a signed, non-exponent decimal string. Python callers may
        # supply Decimal; never accept floats, bools, integers or NaN/Inf silently.
        if isinstance(value, str):
            if not re.fullmatch(r"-?(?:0|[1-9][0-9]{0,23})(?:\.[0-9]{1,12})?", value):
                raise ValueError("Amount must be an exact decimal string (24 integer, 12 fractional digits)")
            value = Decimal(value)
        if not isinstance(value, Decimal) or not value.is_finite():
            raise ValueError("Amount must be finite Decimal, not float or implicit numeric coercion")
        if value.adjusted() > 23 or not -12 <= value.as_tuple().exponent <= 23:
            raise ValueError("Amount exceeds supported decimal precision")
        text = format(value, "f")
        if not re.fullmatch(r"-?(?:0|[1-9][0-9]{0,23})(?:\.[0-9]{1,12})?", text):
            raise ValueError("Amount exceeds supported decimal precision")
        return Decimal("0") if value == 0 else value

    @field_serializer("amount")
    def serialize_amount(self, value: Decimal):
        text = format(value, "f")
        return text.rstrip("0").rstrip(".") if "." in text else text

    @model_validator(mode="after")
    def compatible(self):
        monetary = self.unit in ("money", "money_per_share")
        if monetary != (self.currency is not None):
            raise ValueError("Only monetary quantities require currency")
        if self.unit in ("ratio", "multiple", "money_per_share") and self.scale != "one":
            raise ValueError("Ratio, multiple and per-share units must have scale one")
        return self


class SecurityIdentity(Contract):
    security_id: Identity
    mode: Mode
    kind: Literal["issuer", "benchmark"]
    symbol: ShortText
    exchange: ShortText
    display_name: ShortText
    trading_currency: Currency
    reporting_currency: Currency | None
    comparison_group: ShortText

    @model_validator(mode="after")
    def identity(self):
        if self.mode == "fictional":
            if not re.fullmatch(r"DEMO-[A-Z0-9]{2,20}", self.symbol) or not self.exchange.startswith("DEMO-"):
                raise ValueError("Fictional security requires a DEMO symbol and exchange")
        elif not re.fullmatch(r"[A-Z0-9][A-Z0-9.\-]{0,19}", self.symbol) or self.symbol.startswith("DEMO-") or not re.fullmatch(r"[A-Z0-9]{4}", self.exchange):
            raise ValueError("Live identity requires explicit non-DEMO symbol and four-character venue code")
        if self.kind == "issuer" and self.reporting_currency is None:
            raise ValueError("Issuer reporting currency is required")
        if self.kind == "benchmark" and self.reporting_currency is not None:
            raise ValueError("Benchmark cannot assert issuer reporting currency")
        require_id(self.security_id, stable_id("sec", self.mode, self.exchange, self.symbol))
        return self


class SourceRef(Contract):
    source_id: Identity
    mode: Mode
    provider: ShortText
    locator: ShortText
    rights: Literal["fictional_authored", "authorized", "unknown", "denied"]
    attribution: Text

    @model_validator(mode="after")
    def identity(self):
        if self.mode == "fictional":
            if self.rights != "fictional_authored" or self.provider != "fixture" or not self.locator.startswith("fixture://"):
                raise ValueError("Fictional source must be explicitly authored")
        elif self.rights == "fictional_authored" or self.provider == "fixture" or not self.locator.startswith("https://"):
            raise ValueError("Live source must be separate from fixtures")
        require_id(self.source_id, stable_id("src", self.mode, self.provider, self.locator))
        return self


class FiscalPeriod(Contract):
    kind: Literal["fiscal"] = "fiscal"
    frequency: Literal["annual", "quarter", "trailing"]
    fiscal_year: Annotated[int, Field(ge=1900, le=2200)]
    start: date
    end: date

    @model_validator(mode="after")
    def interval(self):
        if self.start >= self.end or self.end.year != self.fiscal_year:
            raise ValueError("Invalid fiscal period or fiscal year end label")
        days = (self.end - self.start).days + 1
        if not ({"annual": (350, 380), "quarter": (75, 110), "trailing": (350, 380)}[self.frequency][0]
                <= days <= {"annual": (350, 380), "quarter": (75, 110), "trailing": (350, 380)}[self.frequency][1]):
            raise ValueError("Unsupported fiscal duration; preserve as unavailable rather than invent dates")
        return self


class PointInTime(Contract):
    kind: Literal["point"] = "point"
    on: date


class DateWindow(Contract):
    kind: Literal["window"] = "window"
    start: date
    end: date

    @model_validator(mode="after")
    def interval(self):
        if self.start >= self.end:
            raise ValueError("Window requires increasing dates")
        return self


Basis = Annotated[FiscalPeriod | PointInTime | DateWindow, Field(discriminator="kind")]


def basis_end(basis: Basis) -> date:
    return basis.on if isinstance(basis, PointInTime) else basis.end


class MetricContext(Contract):
    security_id: Identity
    metric: Metric
    basis: Basis
    adjustment: Adjustment = "not_applicable"

    @model_validator(mode="after")
    def metric_basis(self):
        expected = "fiscal" if self.metric in FISCAL_METRICS else "window" if self.metric in WINDOW_METRICS else "point"
        if self.basis.kind != expected:
            raise ValueError("Metric/basis mismatch")
        if self.metric in PRICE_METRICS:
            if self.adjustment == "not_applicable":
                raise ValueError("Price convention is required")
            if self.metric == "close" and self.adjustment != "unadjusted":
                raise ValueError("Close is explicitly unadjusted")
            if self.metric == "adjusted_close" and self.adjustment == "unadjusted":
                raise ValueError("Adjusted price requires adjustment convention")
        elif self.adjustment != "not_applicable":
            raise ValueError("Non-price metric cannot carry price adjustment")
        return self


def expected_unit(metric: Metric) -> Unit:
    if metric in ("close", "adjusted_close"):
        return "money_per_share"
    if metric in ("pe", "ev_ebitda"):
        return "multiple"
    if metric in RAW_METRICS:
        return "money"
    return "ratio"


def value_rule(status: ValueStatus, quantity: Quantity | None, reason: str | None, context: MetricContext):
    if status == "available":
        if quantity is None or reason is not None:
            raise ValueError("Available value requires quantity and no missing reason")
        if quantity.unit != expected_unit(context.metric):
            raise ValueError("Quantity has incompatible metric unit")
        if context.metric in ("close", "adjusted_close") and quantity.amount <= 0:
            raise ValueError("Supported price observations require a positive price")
        if context.metric in ("pe", "ev_ebitda") and quantity.amount <= 0:
            raise ValueError("Nonpositive valuation multiple is unsupported")
    elif quantity is not None or reason is None:
        raise ValueError("Unavailable value must be null with explicit reason")


class RawPayload(Contract):
    """Captured raw artifact; body is not a normalized or approved observation."""
    payload_id: Identity
    source_id: Identity
    retrieved_at: datetime
    status: Literal["received", "malformed", "failed"]
    body_format: Literal["json", "text"] | None
    body: Annotated[str, Field(min_length=1, max_length=2_000_000)] | None
    content_sha256: Digest | None
    reason: Text | None = None

    _utc = field_validator("retrieved_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        if self.status == "failed":
            if any(x is not None for x in (self.body_format, self.body, self.content_sha256)) or self.reason is None:
                raise ValueError("Failed retrieval cannot claim captured body")
        else:
            if self.body is None or self.body_format is None or self.content_sha256 != digest_text(self.body):
                raise ValueError("Payload body/digest mismatch")
            if self.status == "received":
                if self.body_format != "json" or self.reason is not None:
                    raise ValueError("Received artifact must be canonical JSON")
                parse_canonical_json(self.body)
            elif self.reason is None:
                raise ValueError("Malformed payload needs a reason")
        # Receipt time belongs to the capture event; successful body identity
        # is independent of receipt time (identical cached bodies deduplicate).
        require_id(self.payload_id, stable_id("raw", self.source_id, self.status, self.body_format,
                                             self.content_sha256, self.reason,
                                             self.retrieved_at.isoformat() if self.status == "failed" else None))
        return self


class ProvenanceRecord(Contract):
    provenance_id: Identity
    source_id: Identity
    payload_id: Identity
    origin: Literal["fixture_authored", "provider_call", "cache_hit"]
    call_id: Identity | None = None
    recorded_at: datetime
    source_retrieved_at: datetime

    _utc = field_validator("recorded_at", "source_retrieved_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        if (self.origin == "fixture_authored") != (self.call_id is None):
            raise ValueError("Authored fixtures have no run tool-call ID; execution provenance requires one")
        if self.recorded_at < self.source_retrieved_at:
            raise ValueError("Provenance cannot precede original retrieval")
        require_id(self.provenance_id, stable_id("prov", self.source_id, self.payload_id, self.origin,
                                               self.call_id, self.recorded_at.isoformat()))
        return self


class Observation(Contract):
    observation_id: Identity
    content_sha256: Digest
    context: MetricContext
    source_id: Identity
    payload_id: Identity
    provenance_id: Identity
    available_at: datetime | None
    source_pointer: Text | None = None
    status: ValueStatus
    quantity: Quantity | None
    reason: Text | None = None

    _utc = field_validator("available_at")(lambda v: utc(v) if v is not None else None)

    @model_validator(mode="after")
    def shape(self):
        if self.context.metric not in RAW_METRICS:
            raise ValueError("Calculated metrics cannot be asserted as raw observations")
        value_rule(self.status, self.quantity, self.reason, self.context)
        if self.status == "available" and (self.available_at is None or self.source_pointer is None):
            raise ValueError("Available observation needs source availability and exact raw pointer")
        if self.source_pointer is not None and not self.source_pointer.startswith("/"):
            raise ValueError("Invalid source pointer")
        if self.available_at is not None and self.available_at.date() < basis_end(self.context.basis):
            raise ValueError("Source availability precedes observation/fiscal period")
        # Content identity deliberately excludes incidental tool call and
        # provenance-event ID, but includes source, exact captured artifact and fact.
        content = self.model_dump(mode="json", exclude={"observation_id", "content_sha256", "provenance_id"})
        fingerprint = digest_text(canonical_json(content))
        if self.content_sha256 != fingerprint:
            raise ValueError("Observation fingerprint mismatch")
        require_id(self.observation_id, stable_id("obs", fingerprint))
        return self


class CorporateAction(Contract):
    action_id: Identity
    security_id: Identity
    kind: Literal["split", "dividend"]
    effective_on: date
    announced_at: datetime
    quantity: Quantity
    provenance_id: Identity
    source_pointer: Text

    _utc = field_validator("announced_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        if self.announced_at.date() > self.effective_on:
            raise ValueError("Corporate action announced after effective date")
        unit = "ratio" if self.kind == "split" else "money_per_share"
        if self.quantity.unit != unit or self.quantity.amount <= 0:
            raise ValueError("Invalid split ratio or dividend amount")
        require_id(self.action_id, stable_id("act", self.security_id, self.kind, self.effective_on.isoformat(),
                                           self.announced_at.isoformat(), self.quantity.model_dump(mode="json")))
        return self


class NewsEvidence(Contract):
    news_id: Identity
    security_id: Identity
    publisher: ShortText
    title: Text
    excerpt: Text
    locator: ShortText
    published_at: datetime
    provenance_id: Identity
    excerpt_pointer: Text

    _utc = field_validator("published_at")(utc)

    @model_validator(mode="after")
    def identity(self):
        require_id(self.news_id, stable_id("news", self.security_id, self.publisher, self.locator,
                                         self.published_at.isoformat(), self.title, self.excerpt))
        return self


class BusinessEvidence(Contract):
    """Source-grounded business description; not a model-generated judgment."""
    business_id: Identity
    security_id: Identity
    description: Text
    available_at: datetime
    provenance_id: Identity
    source_pointer: Text

    _utc = field_validator("available_at")(utc)

    @model_validator(mode="after")
    def identity(self):
        require_id(self.business_id, stable_id("business", self.security_id, self.description, self.available_at.isoformat()))
        return self


class InputReference(Contract):
    role: Literal["numerator", "denominator", "start", "end", "target", "benchmark"]
    record_id: Identity
    kind: Literal["observation", "calculation"]


OPERATION_ROLES = {
    "margin": ("numerator", "denominator"),
    "cagr": ("start", "end"),
    "return": ("start", "end"),
    "relative": ("target", "benchmark"),
    "valuation": ("numerator", "denominator"),
}
OPERATION_METRICS = {
    "margin": {"gross_margin", "operating_margin", "net_margin"},
    "cagr": {"revenue_cagr"},
    "return": {"price_return", "benchmark_return"},
    "relative": {"relative_return"},
    "valuation": {"pe", "ev_ebitda"},
}


class CalculatedMetric(Contract):
    calculation_id: Identity
    content_sha256: Digest
    context: MetricContext
    operation: Literal["margin", "cagr", "return", "relative", "valuation"]
    inputs: tuple[InputReference, ...]
    method_version: Literal["1.0"] = SCHEMA_VERSION
    status: ValueStatus
    quantity: Quantity | None
    reason: Text | None = None

    @model_validator(mode="after")
    def shape(self):
        if self.context.metric not in OPERATION_METRICS[self.operation]:
            raise ValueError("Operation/output metric mismatch")
        if tuple(r.role for r in self.inputs) != OPERATION_ROLES[self.operation]:
            raise ValueError("Operation input roles must be explicit and ordered")
        distinct([r.record_id for r in self.inputs], "calculation input")
        value_rule(self.status, self.quantity, self.reason, self.context)
        content = self.model_dump(mode="json", exclude={"calculation_id", "content_sha256"})
        fingerprint = digest_text(canonical_json(content))
        if fingerprint != self.content_sha256:
            raise ValueError("Calculation fingerprint mismatch")
        require_id(self.calculation_id, stable_id("calc", fingerprint))
        return self


class ApprovedEvidence(Contract):
    evidence_id: Identity
    kind: Literal["observation", "calculation", "news", "corporate_action", "business"]
    record_id: Identity
    excerpt: Text | None = None

    @model_validator(mode="after")
    def identity(self):
        if (self.kind == "news") != (self.excerpt is not None):
            raise ValueError("Only news evidence carries a reviewed excerpt")
        require_id(self.evidence_id, stable_id("ev", self.kind, self.record_id, self.excerpt))
        return self


class DataBundle(Contract):
    """Referential integrity of a single authorized/fictional as-of snapshot."""
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    mode: Mode
    as_of: datetime
    securities: tuple[SecurityIdentity, ...]
    sources: tuple[SourceRef, ...]
    payloads: tuple[RawPayload, ...]
    provenance: tuple[ProvenanceRecord, ...]
    observations: tuple[Observation, ...]
    actions: tuple[CorporateAction, ...] = ()
    news: tuple[NewsEvidence, ...] = ()
    businesses: tuple[BusinessEvidence, ...] = ()
    calculations: tuple[CalculatedMetric, ...] = ()
    evidence: tuple[ApprovedEvidence, ...] = ()

    _utc = field_validator("as_of")(utc)

    @model_validator(mode="after")
    def references(self):
        securities = index_unique(self.securities, "security_id")
        sources = index_unique(self.sources, "source_id")
        payloads = index_unique(self.payloads, "payload_id")
        provenance = index_unique(self.provenance, "provenance_id")
        observations = index_unique(self.observations, "observation_id")
        actions = index_unique(self.actions, "action_id")
        news = index_unique(self.news, "news_id")
        businesses = index_unique(self.businesses, "business_id")
        calculations = index_unique(self.calculations, "calculation_id")
        index_unique(self.evidence, "evidence_id")
        if any(x.mode != self.mode for x in (*self.securities, *self.sources)):
            raise ValueError("Cannot mix fictional and live identity")
        for p in self.payloads:
            source = lookup(sources, p.source_id, "source")
            if source.rights not in ("fictional_authored", "authorized"):
                raise ValueError("Unapproved source cannot enter payload inventory")
        for p in self.provenance:
            source = lookup(sources, p.source_id, "provenance source")
            payload = lookup(payloads, p.payload_id, "provenance payload")
            if payload.source_id != source.source_id or p.source_retrieved_at != payload.retrieved_at:
                raise ValueError("Provenance source or original retrieval mismatch")
            if p.origin == "fixture_authored" and self.mode != "fictional":
                raise ValueError("Fixture provenance cannot be used for live data")
        for o in self.observations:
            security = lookup(securities, o.context.security_id, "observation security")
            source = lookup(sources, o.source_id, "observation source")
            payload = lookup(payloads, o.payload_id, "observation payload")
            p = lookup(provenance, o.provenance_id, "observation provenance")
            if payload.source_id != source.source_id or p.payload_id != payload.payload_id or p.source_id != source.source_id:
                raise ValueError("Observation source/payload/provenance mismatch")
            if security.kind == "benchmark" and o.context.metric not in ("close", "adjusted_close"):
                raise ValueError("Benchmark cannot assert issuer financial observations")
            if basis_end(o.context.basis) > self.as_of.date():
                raise ValueError("Future observation period outside as-of")
            if o.available_at is not None and o.available_at > p.source_retrieved_at:
                raise ValueError("Source availability after retrieval")
            if o.status == "available":
                if payload.status != "received" or o.available_at > self.as_of:
                    raise ValueError("Unavailable or look-ahead source cannot produce approved observation")
                required = security.reporting_currency if o.context.metric in FISCAL_METRICS else security.trading_currency
                if o.quantity.currency != required:
                    raise ValueError("Observation currency inconsistent with reporting/trading currency")
                raw_number_matches(payload, o.source_pointer, o.quantity)
        for a in self.actions:
            security = lookup(securities, a.security_id, "action security")
            p = lookup(provenance, a.provenance_id, "action provenance")
            if payloads[p.payload_id].status != "received" or a.effective_on > self.as_of.date() or a.announced_at > min(self.as_of, p.source_retrieved_at):
                raise ValueError("Corporate action is unapproved or after cutoff")
            raw_number_matches(payloads[p.payload_id], a.source_pointer, a.quantity)
            if a.kind == "dividend" and a.quantity.currency != security.trading_currency:
                raise ValueError("Dividend currency mismatch")
        for n in self.news:
            lookup(securities, n.security_id, "news security")
            p = lookup(provenance, n.provenance_id, "news provenance")
            if payloads[p.payload_id].status != "received" or n.published_at > min(self.as_of, p.source_retrieved_at):
                raise ValueError("News not available at cutoff")
            if raw_at(payloads[p.payload_id], n.excerpt_pointer) != n.excerpt:
                raise ValueError("News excerpt differs from source artifact")
            if self.mode == "fictional":
                if not n.locator.startswith("fixture://") or not n.publisher.startswith("Fictional "):
                    raise ValueError("Fictional news must be clearly identified")
            elif not n.locator.startswith("https://"):
                raise ValueError("Live news requires HTTPS source locator")
        for business in self.businesses:
            security = lookup(securities, business.security_id, "business security")
            p = lookup(provenance, business.provenance_id, "business provenance")
            if security.kind != "issuer" or business.available_at > min(self.as_of, p.source_retrieved_at):
                raise ValueError("Business evidence is incompatible or after cutoff")
            if raw_at(payloads[p.payload_id], business.source_pointer) != business.description:
                raise ValueError("Business description differs from source artifact")
        for c in self.calculations:
            lookup(securities, c.context.security_id, "calculation security")
            if basis_end(c.context.basis) > self.as_of.date():
                raise ValueError("Calculation basis outside as-of")
            references = [
                lookup(observations if r.kind == "observation" else calculations, r.record_id, "calculation input")
                for r in c.inputs
            ]
            if c.status == "available" and any(r.status != "available" for r in references):
                raise ValueError("Available calculation cannot consume unavailable value")
            check_calculation_context(c, references, securities)
        # Detect dependency cycles independently of list order.
        visiting, visited = set(), set()

        def visit(key):
            if key in visiting:
                raise ValueError("Cyclic calculation lineage")
            if key not in visited:
                visiting.add(key)
                for ref in calculations[key].inputs:
                    if ref.kind == "calculation":
                        visit(ref.record_id)
                visiting.remove(key)
                visited.add(key)

        for key in calculations:
            visit(key)
        records = {"observation": observations, "calculation": calculations, "corporate_action": actions, "news": news, "business": businesses}
        for e in self.evidence:
            r = lookup(records[e.kind], e.record_id, "evidence record")
            if e.kind in ("observation", "calculation") and r.status != "available":
                raise ValueError("Unavailable record cannot be approved evidence")
            if e.kind == "news" and e.excerpt not in r.excerpt:
                raise ValueError("Evidence excerpt must be exact source substring")
        return self


def check_calculation_context(calc: CalculatedMetric, inputs, securities):
    """Validate identity, role, period, unit and currency compatibility; no arithmetic."""
    a, b = inputs
    x, y, out = a.context, b.context, calc.context
    if x.security_id != out.security_id:
        raise ValueError("Calculation first input from wrong security")
    if calc.operation != "relative" and y.security_id != out.security_id:
        raise ValueError("Calculation mixes security identifiers")
    if a.quantity and b.quantity and (a.quantity.currency != b.quantity.currency or a.quantity.unit != b.quantity.unit):
        raise ValueError("Calculation inputs have incompatible units/currencies")
    if calc.operation == "margin":
        numerator = {"gross_margin": "gross_profit", "operating_margin": "operating_income", "net_margin": "net_income"}[out.metric]
        if (x.metric, y.metric) != (numerator, "revenue") or x.basis != y.basis or out.basis != x.basis:
            raise ValueError("Margin requires matched financial period")
        if calc.status == "available" and b.quantity.amount <= 0:
            raise ValueError("Revenue denominator must be positive")
    elif calc.operation == "cagr":
        if x.metric != "revenue" or y.metric != "revenue" or x.basis.frequency != "annual" or y.basis.frequency != "annual":
            raise ValueError("CAGR requires annual revenues")
        if (out.basis.start, out.basis.end) != (x.basis.end, y.basis.end):
            raise ValueError("CAGR output window must match input period ends")
        if calc.status == "available" and (a.quantity.amount <= 0 or b.quantity.amount <= 0):
            raise ValueError("CAGR requires positive endpoint revenue")
    elif calc.operation == "return":
        if x.metric != y.metric or x.metric not in ("close", "adjusted_close") or x.adjustment != y.adjustment or out.adjustment != x.adjustment:
            raise ValueError("Return requires comparable price convention")
        if (out.basis.start, out.basis.end) != (x.basis.on, y.basis.on):
            raise ValueError("Return window mismatch")
        expected = "benchmark_return" if securities[out.security_id].kind == "benchmark" else "price_return"
        if out.metric != expected:
            raise ValueError("Return metric does not match security kind")
    elif calc.operation == "relative":
        if (x.metric, y.metric) != ("price_return", "benchmark_return") or x.basis != y.basis or out.basis != x.basis or x.adjustment != y.adjustment or out.adjustment != x.adjustment:
            raise ValueError("Relative performance requires aligned return windows and adjustment")
        if securities[y.security_id].kind != "benchmark" or securities[x.security_id].trading_currency != securities[y.security_id].trading_currency:
            raise ValueError("Relative benchmark must have matching currency")
    elif calc.operation == "valuation":
        expected = ("market_cap", "net_income") if out.metric == "pe" else ("enterprise_value", "ebitda")
        if (x.metric, y.metric) != expected or out.basis != x.basis or y.basis.frequency != "annual" or y.basis.end > x.basis.on:
            raise ValueError("Valuation multiple requires point value and prior annual denominator")
        if calc.status == "available" and (a.quantity.amount <= 0 or b.quantity.amount <= 0):
            raise ValueError("Valuation inputs need positive numerator and denominator")
