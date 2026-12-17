# Five-tool numeric boundary (Batch 6)

This is a local, fictional-only calculation and provenance implementation, not
the planning agent, live finance product, valuation advice, or investment
recommendation. All public values derive from the pinned Batch 2 source bundle
`cb6a9bb41370f2f21de7a6e92f89816767b0a92a42857c4c3739883327eb76ab`.
No external model is necessary. No live observations are admitted to this
registry; the earlier authorized-mode adapters remain separate, default-deny,
and their current vendor candidates are unverified. No FX, forecasting, fair
value, dividend reinvestment, or dense daily history is inferred.

## Actual interfaces and data flow

    ToolSuite
      -> HistoricalTools.get_financials / get_price_history
      -> PeerTools.get_peers_metrics / NewsTools.search_news
      -> RecordingGateway -> ProviderGateway -> disk cache / fixture adapter
      <- actual typed result + request, transport audit, capture or failure
      -> append-only ToolRecord (one per admitted invocation)
      -> create_alignment(target_tool_id, benchmark_tool_id) when needed
      -> python_calc(CalcRequest)
      -> CalcResult + exact operand/producer IDs + optional annual chain
      -> RegistrySnapshot: immutable directed consumer-to-dependency DAG
      -> independent verify(snapshot): pinned raw source + identity + Fraction arithmetic

All five ToolSuite methods return a ToolRecord containing the original typed
output; a caller accesses `record.output`. Source argument validation before
transport is the existing Batch 3–5 validation. Invalid pre-admission
arguments/typed contracts raise validation errors without executing a source
request; they are not provider calls or fabricated audit records. A dispatched
source request with a failed result is captured with status, attempts, source
identity and no unsupported value. No partial mode substitution. This is a
synchronous, single-run interface; one ledger holds at most 128 tool calls and
128 alignments, independent of the prior per-request limits. The underlying
gateway owns its cache and retry policy. Its fixture adapter is checked against
the exact versioned dataset hash before the suite admits data.

### Constrained operation registry

`CalcRequest` binds the expression to an explicit expected `MetricContext`
(security identity, expected derived metric, period/window, adjustment) and
**two exact prior tool IDs in operand order**. For price and relative returns
it also binds the actual alignment ID. The grammar accepts only

    gross_margin(obs_<64 hex>,obs_<64 hex>)
    operating_margin(...)
    net_margin(...)
    pe(...)
    ev_ebitda(...)
    revenue_cagr(...)
    price_return(...)
    benchmark_return(...)
    relative_return(calc_<64 hex>,calc_<64 hex>)

The displayed ellipses and placeholders above are documentation, not valid DSL
tokens. Full lowercase names and full stable IDs are required; no whitespace,
numeric literal, nesting, arbitrary functions, arbitrary exponent, attribute
access, variables, Python eval/exec, shell, files, URLs or provider calls.
Maximum 180 characters, exactly two operands. No arbitrary Python arithmetic
feature is exposed. A well-formed bare string is denied as
`explicit_context_required` rather than deriving a security/period merely from
a model-proposed ID. Invalid raw strings record length and (only for bounded
ASCII input) SHA-256, never raw text. Typed contracts reject malformed syntax
before execution. Valid structured requests, including failed ones, retain
their canonical expression, requested context, producer IDs, alignment ID
and a fixed safe reason. Missing/stale/unverified inputs and unacceptable
operations never materialize a valid quantity or imputed zero.

For a concrete working script, see
[`tools/numeric_probe.py`](../tools/numeric_probe.py): it selects each source
record by exact metric, identity and date, constructs the request, and calls
the five real tool methods. Do not pass free-form language or arbitrary source
content to python_calc.

## Numeric rules

All arithmetic uses finite signed Decimal from the approved typed source
record, scale factors one, thousand, million, billion; inputs are not
converted using floating point. Intermediate context precision 80; stored
result at most 12 fractional places, round half-even; result unit ratio or
multiple, scale one, no currency. Results outside the bounded Quantity schema,
non-finite, or rounding of a truly nonzero result to zero are unavailable.
Zero from an actual zero numerator/identical returns is valid. The available
record contains formula type, ordered input IDs and the method version, not a
model-generated claim. Raw IDs name source identity and pointer, not a number.

| Operation | Formula | Preconditions |
|---|---|---|
| Gross/operating/net margin | same annual profit / revenue | same issuer/fiscal period/currency, positive revenue; signed profit allowed |
| P/E | market cap / annual net income | positive operands, latest eligible valuation point and annual earnings published by that point |
| EV/EBITDA | enterprise value / annual EBITDA | same as P/E, positive denominators |
| Revenue CAGR | (end revenue / start revenue)^(1/N) - 1 | same admitted financial history, contiguous annual fiscal intervals (2–5 observations), positive endpoints, currency and units agree; N = number of transitions |
| Price/benchmark return | last / first - 1 | exact first and last valid dates of the same approved comparable alignment, split-adjusted positive prices, same trading currency, no interpolation |
| Relative performance | rounded target return - rounded benchmark return | the two component results from that same alignment, identical window and convention; difference in percentage points |

The five ratio formulas reuse the actual Batch 5 peer primitive. The
historical-margin flag now permits a period-specific historical margin from
financial-history tools without asserting that it is a current-period
valuation/fiscal coverage. Peer-tool valuation and margin freshness gates are
unchanged (7 calendar days point, 450 days fiscal). Valuation observes the
denominator's publication date relative to the numerator's point. Missing or
unverified raw values never become current facts; no cross-currency ratio,
trailing/quarterly substitution or annual interpolation. CAGR measures elapsed
annual fiscal transitions, not count of observations; a contiguous 52/53-week
fiscal sequence is treated as fiscal years under the existing contract. A
short valid history can yield a shorter explicitly named CAGR (DELTA has two
intervals, not four). Historical intermediate figures must be available for the
interval proof; the formula uses endpoints. The historical dates and cutoff
are distinct from original authored fixture retrieval
(2026-12-01T12:00:00Z); cutoff is 2026-11-30T23:59:59Z.

Split-adjusted prices are price-only, not total return. Both issuer and
benchmark must have adequate common endpoint coverage per Batch 4; sparse
interior dates and corporate action caveats remain visible. Returns are not
computed for raw/unverified or mismatched series. No arbitrary benchmark
substitution. Return ratios are fractions (0.4 = 40%); subtracting .2 from .4
yields .2 ratio units = 20 percentage points, **not** 20% of benchmark return.
Peer multiples are x, not percentage. Stale annual inputs, empty news and
negative earnings are reported as missing/unsupported/inapplicable rather than
a recommendation.

## Provenance, reconstruction and independent checks

ToolRecord identity incorporates exact immutable typed output, ordinal,
normalized request(s), actual ProviderResults and dataset hash. Provider
`call_id`, capture ID, original artifact/source IDs, original retrieval
timestamps and cache access timestamps remain distinct. Reused records and
captures have their same stable ID; a new tool-use node identifies their use,
not another source retrieval. A cache hit has no new fetch attempts. A
non-comparable alignment remains an explicit result without creditable
price calculation. Alignments refer to actual two prior price invocations;
they are metadata, not a sixth source tool.

Snapshot graph edges are directed from consumers to dependencies. The ledger
stores complete typed transports, output and admitted observations; original
raw source bytes are reproducibly regenerated from the versioned fixture
generator, not duplicated as untracked provider data. Node prefixes and edge
labels distinguish: output use -> producing tool and exact record; tool ->
transport -> invocation provenance -> capture -> original artifact/source;
raw record -> original observation provenance -> original artifact/source;
calculation -> exact ordered raw/calculated operands; calculation tool ->
prior producer/use, verified alignment and actual revenue-chain uses.
Peer ratios use precise same-tool original operands, failed peer measures
record their available operand references, and unsuccessful calc requests
link only to known prior producers/values (unresolved requested IDs remain
explicit in the structured failure, never invented graph nodes). A rejected
bare expression or upstream failed request is a terminal record, not a value.
Repeated use never duplicates a source identity. The canonical node/edge
inventory is sorted and checked for duplicates, missing targets and cycles
with an iterative topological traversal.

`numeric_verify.verify` independently reconstructs the pinned source bundle,
checks exact source record equality (even an equal amount from the wrong issuer
or period is not evidence), original source payload/hash/time, raw scalar at
the pointer, approved evidence, units/scale/cutoff, capture/request binding and
invocation chronology. It rebuilds typed source outputs using the earlier
normalizers without source network calls, rebuilds alignment, replays requested
operation/failure with earlier admitted tools only, and separately calculates
every monetary/ratio/multiple result from raw scalars using exact Fraction
arithmetic, integer nth-root midpoint comparisons and exact half-even rounding.
For cached uses the original retrieval time stays intact; the cache access
time must be inside the particular invocation. It reconstructs all DAG
edges and nodes, compares them byte-for-byte after canonical serialization,
and rejects wrong binding, rehashed altered values, orphaned dependencies,
invalid alignment, future or altered record context.

The checker is an independent numerical method, not a separate human audit
or cryptographic attestation of actual source execution. Source re-projection
uses the same verified Batch 4–5 normalizers; malicious/synthetic transport
fixtures can exercise honest fail-closed results. Raw rejected strings are
intentionally not reconstructible; their sanitized terminal denial contract
is checked. A saved artifact can be verified exactly; a new execution has
new invocation timestamps and call IDs even when the stable observations and
computed metrics are unchanged. The caller must run verification before
consuming a persisted ledger; later orchestration and report rendering are
not part of Batch 6.

## Run and replay

From project/:

    uv sync --locked --group dev
    uv run --locked --offline pytest -q
    uv run --locked --offline python tools/numeric_probe.py --output /tmp/numeric-probe.json
    uv run --locked --offline python tools/numeric_probe.py --verify /tmp/numeric-probe.json
    uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json

The versioned artifact is deliberately permitted fictional evaluation evidence,
not real-market/raw-user data. Use an ignored local outputs/ directory or a
temporary file for new runs. Source terms, no real data in Git, live guards,
and provider limitations remain in data-policy.md and provider-boundary.md.
Live verification requires express authorization, exact source rights and
retention grants, credentials where relevant and approved historical
point-in-time/vintage/adjustment evidence. No live smoke was run. Baseline
original trial also remains Pending. No investment recommendation or
automatic trading is produced.
