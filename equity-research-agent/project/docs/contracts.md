# Data, planning and reporting contracts — v1.0

Batch 2 implements strict Pydantic v2 validation only. It is **not** a market-data
client, cache, calculator, graph executor, report generator or investment system.
The versioned [schema inventory](schema-manifest.json) records the validation JSON
Schema SHA-256 of each public model and source-module hashes. JSON Schema by itself
cannot express all Python cross-field checks. Validate the actual Pydantic models.

## Data layer

| Contract | Identity and invariant |
| --- | --- |
| SecurityIdentity | Mode + venue + symbol; issuer/benchmark, trading and reporting currency separate. DEMO symbols/venues are not live names. |
| SourceRef | Mode, provider and locator; explicit rights and attribution. Unknown/denied sources cannot enter captured inventory. |
| RawPayload | Capture status, canonical JSON/text body, content digest, original retrieval UTC. Failed retrieval has no body; malformed is never approved observation input. |
| ProvenanceRecord | Source, artifact, origin and individual call ID/time. Authored fixture has no provider call; cache references original retrieval, not a new source date. |
| FiscalPeriod / PointInTime / DateWindow | Exact inclusion boundaries, frequency and period identity, not assumed calendar fiscal year. |
| Quantity / MetricContext / Observation | Exact signed decimal and compatible unit/scale/currency; raw metric only, explicit status, source pointer, availability cutoff, artifact/source/provenance binding. |
| CorporateAction / NewsEvidence / BusinessEvidence | Split ratio or cash dividend, publication/announcement/effective dates, exact recorded excerpt or business description. Separate source-grounded text from model claims. |
| InputReference / CalculatedMetric | Ordered roles, operation/version, required input record IDs, contextual compatibility and output status; no arithmetic is performed by the schema. |
| ApprovedEvidence / DataBundle | Evidence IDs point to available numeric records or exact textual evidence/event; validates unique items, rights, dates, references, calculations, cycles and mode. |

### Numbers, dates and units

- Wire quantities are signed base-ten strings (minus only if negative), at most
  24 integer and 12 fractional digits, with no exponent or leading zeros. Python
  callers can pass finite Decimal; no implicit int/float/bool coercion.
  Canonical serialization eliminates redundant trailing fractional zeros and
  normalizes negative zero to actual "0". Nonfinite values are rejected.
  No rounding during validation. Later deterministic calculations must use Decimal
  arithmetic and explicitly quantize to at most 12 fractional places using
  ROUND_HALF_EVEN; retain unrounded inputs. Display rounding must not mutate data.
- Monetary units require ISO 4217 codes from the implemented allowlist (USD, EUR,
  GBP, JPY, CAD, AUD, CHF, INR, HKD, SGD, CNY, KRW, SEK, NOK, DKK, NZD).
  Unsupported currencies are not silently recoded. Money uses one/thousand/million/
  billion; per-share, ratios and multiples require scale one. Ratios are fractions
  (0.2 = 20%); relative return is a ratio difference (0.2 = 20 percentage points).
  Conversion must use explicit scale factors; no implicit FX. Negative earnings
  and other signed financial amounts may be observed; nonpositive prices, positive
  valuation multiple inputs with nonpositive earnings/EBITDA, and invalid margin
  denominator are not credited as available.
- Dates ISO YYYY-MM-DD; timestamps UTC including offset (JSON canonical Z).
  Fiscal start/end are inclusive; fiscal year labels end-year; annual/trailing
  350–380 days, quarter 75–110 days. 52/53-week years can fit; shorter transition
  or unknown fiscal dates require retained raw and unavailable section, not invented
  period. Identical fiscal labels with different end dates are not identical periods.
- Snapshot as-of is a point-in-time cutoff, not retrieval or filing time.
  Observations need publication/availability at or before as-of and at or before
  original retrieval; future observation periods and future approved news/actions
  are rejected. A later retrieval may carry genuinely earlier published facts;
  adapters must verify original filing/publication and revision vintage, not assume
  current values were known then. Revised/restated historical values without
  verified vintage are unverified. No automatic timezone or fiscal alignment.
- Price context distinguishes unadjusted close, split-adjusted close, and
  split/dividend-adjusted close. Split-adjusted fixture prices exclude dividend
  reinvestment; not total return. Relative returns require matching dates,
  currency, convention and benchmark kind. Peer valuation needs comparable actual
  period/currency basis; cross-currency data is retained but not silently converted.
- Available means a quantity and explicit source availability with no error
  reason. Missing, unsupported, stale, unverified, failed require null and a
  reason. Zero, negative, absent and unavailable differ. Empty news payload is a
  successful empty collection, not fabricated news. Multiple conflicting source
  observations may coexist by distinct content IDs; the future normalizer must
  resolve/disclose conflicts, not double count.

### Stable IDs and exact evidence

Canonical JSON is sorted-key, compact UTF-8 JSON with no NaN/Infinity; SHA-256
hex digests use canonicalized validated fields, not Python object hashes. IDs
are namespace + underscore + SHA-256 of a canonical tuple. Source identity
describes locator, raw identity identifies captured body/status (failed capture
also includes retrieval timestamp), observation identity fingerprints normalized
fact + source + payload and excludes call-specific provenance. Distinct run/call/
step/decision identities never substitute for source or observation identity.
Corporate actions, news, and business descriptions identify their content;
repeated capture provenance separately. Raw JSON bodies are canonical captured
representations, not claims of preserving HTTP transport bytes.

Approved available observations must point to the exact numeric scalar in a
captured JSON body; news/business text must match the captured field, and reviewed
news excerpts must be exact substrings of that field. Decimal source numeric
comparison uses a decimal-aware parse. No model claim can populate observation
contracts directly; only source-backed normalized records are allowed by the
bundle. **Structural integrity is not provider authenticity or factual audit**:
schema cannot establish rights from an assertion, prove semantic relevance of
text, prove a raw provider field's date/unit meaning, establish correct adjustment
or calculate figures. Provider adapters must verify metadata, timestamps,
currency/units, provenance, vintage, freshness and allowed transmission/retention;
never pass a fabricated captured body or label model output as observed data.
External live access is not authorized or implemented.

## Agent state and reporting

RunManifest binds architecture (plan-and-execute or plain ReAct), target, peers,
benchmark, cutoff, dataset manifest fingerprint, model and budget. It permits an
incomplete peer set; peer compatibility must be checked by the later tool.
Budget defaults: initial plan 6–10 ordered steps; max 12 total executed steps,
6 calls per step, 60 total calls, 40 model calls, 6 validation retries and 300
seconds. Bounds can be tightened subject to schema constraints. BudgetUsage
counts admitted calls including failures, saved step results, actual recorded
model calls/retries and elapsed milliseconds. It is a validation contract;
runtime enforcement and actual token/cost accounting are later work.

Step IDs and prerequisite **result** IDs are stable within a run, plans use
contiguous revisions, completed prerequisite results must precede consumers.
ToolRequest has one run-call ordinal and hashed canonical arguments; ToolResult
accounts for records, provenance, cache/failure status and elapsed event times.
Requests are metadata only; do not include secrets/full provider responses.
A completed step must have a successful tool result, and earlier failed calls
remain in the record. ReplanDecision continues/modifies/finishes after a step;
replacement plans retain completed results without pretending new results.
ResearchState checks IDs, revisions, order, timestamps, usage caps, terminal
accounting and report consistency. Plain ReAct must not claim planning events.
A completed or partial report needs matching terminal status; unfinished or
failed runs cannot present a completed report.

ModelClaim is separately proposed, accepted as qualitative, or withheld.
Accepted claims require evidence references; schema approval is necessary not
sufficient to verify meaning. Later evidence verification must reject unsupported
numeric prose, speculation and recommendations. FigureReference binds exact
available record, evidence, context and quantity, plus display precision;
reports cannot overwrite the numeric source. ReportSpec contains exactly these
eight typed sections in this order:

1. Business overview
2. Historical revenue
3. Margins
4. Price versus benchmark
5. Peer valuation
6. Recent news/catalysts
7. Risks/limitations
8. Data provenance

Available sections require approved evidence; partial sections need evidence and
explicit reason; unavailable sections have a reason and no credited claims or
figures. The schema checks references, not section-level completeness or
semantic coverage: the future verifier/report builder must establish both.
No verdict, target price, forward prediction, autonomous trading or investment advice.

## Schema evolution and reproduction

Schema v1.0 is strict, frozen and rejects extra fields. Use
`model_validate_json` on wire JSON (tuples/dates are strict Python types otherwise);
do not bypass validators with `model_construct` or unchecked `model_copy(update=...)`.
Any new metrics, currencies, units, operations, or changes to identity semantics
need a reviewed versioned change, compatible fixture migration and updated
schema/fixture manifest tests; never rewrite prior benchmark claims.
Use `uv run --locked --offline python tools/schema_manifest.py` to verify;
`--record` explicitly updates the manifest after intentional schema changes.
Contracts are not an execution trace, and fixture calculations are not live performance.
