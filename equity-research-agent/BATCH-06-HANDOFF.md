# Batch 6 / 15 — Safe Calculations and End-to-End Numeric Provenance

**Status:** completed for the pinned fictional-v1 dataset and local controlled
failure tests. Actual live smoke remains Pending. Project 6 / 20 (source plan
Day 07); no planner, ReAct, report UI, coordinate IDE, catalog or release work.

## Exact source and scope

- Published Batch 5 parent: `7eb32c5e4cb8a5bc5c66846a399857bc8a7139cd`,
  root tree `9be8ae052ef0ceb750e73ed412299de75916e026`. Main verified via the
  GitHub connector. Native HTTPS fetch in this workspace encountered a
  self-signed certificate chain; no TLS verification was disabled.
- Exact enhanced application subtree staged/tested for this handoff:
  `d64bf37b89ef00550a6e5a7a2779afc997403804` (Git tree
  `equity-research-agent/project/` in the commit containing this handoff).
  The containing commit itself supplies the final revision, avoiding a
  self-referential commit hash in its own contents.
- Read current AGENTS.md in full, catalog, actual app and earlier handoffs.
  AGENTS.md blob `a3f2eb969d30289ec08f05b50c1aef59f067cc67` and catalog
  blob `31cd57cbd983eea5482a7276bcf42a8b289c0d8c` unchanged.
  Before modifications Batch 1–5 tests: **233 passed in 11.08s**.
  No edits to archived original, baseline provenance/dependencies, uv.lock,
  fixture generator/manifest/expected answers, original core schema/state
  modules, unrelated projects, visibility or completed-project catalog.

## Changed file inventory

All application paths relative to project/.

| Path | Actual change |
|---|---|
| `numeric_calc.py` | bounded typed two-ID expression registry, explicit requested security/period/alignment, safe denial result, deterministic CAGR, returns and relative difference |
| `peer_tools.py` | reuse existing finite ratio primitive; explicit historical-margin option for financial-history operands only; prior peer/current valuation freshness unchanged |
| `tool_registry.py` | five existing/calculation tool facade, exact request/capture/output ledger, append-only typed records, stable invocation/record-use IDs, immutable alignment and consumer-to-dependency DAG |
| `numeric_verify.py` | pinned raw observation/record and source/artifact/chronology checks, exact projection replay, independent Fraction arithmetic and integer-root half-even rounding, graph reconstruction |
| `tools/numeric_probe.py` | actual offline process/cache probe and exact canonical JSON replay on saved typed artifact |
| `tests/test_numeric_lineage.py` | 42 numeric and lineage cases including failures, independent arithmetic, prior producer/period, cache and forged graph/record checks |
| `docs/numeric-lineage.md` | actual interfaces, formulas, scale/rounding, admission/provenance/failure policies, run/replay instructions and limitations |
| `evals/batch6-numeric-probe.json` | actual 29-tool typed ledger with source and calculated record references, request/response/capture metadata, DAG and example outputs |
| `evals/batch6-test-summary.json` | actual full suite stdout and per-case result inventory; replay counts, fixture examples and live preflight |
| `README.md`, `results.md`, `evals/README.md` | current implementation status, reproducible commands and measured fictional results |
| `../BATCH-06-HANDOFF.md` | this handoff |

## Implementation and numeric evidence

All five tool surfaces are now available through `ToolSuite`: the four
existing real source tools using the actual gateway and the bounded
`python_calc(CalcRequest)` operation registry. Each admits exact typed results
with normalized source requests and transport records. A raw expression alone
is never permitted to select security or dates; rejected input text is not
retained. No eval/exec, literals, dynamic exponent, arbitrary code, shell,
network, unbounded operation or implicit cross-currency conversion. Source
facts and computed metrics are distinct; failures have no numeric value.
Negative numerator in a margin is allowed; denominators must be positive;
nonpositive valuation is inapplicable. An exact stored historical margin does
not mean freshly published data. Partial history is never inflated.

The fixed cut-off is 2026-11-30T23:59:59Z; original fixture retrieval is
2026-12-01T12:00:00Z. Exact generated bundle SHA-256:
`cb6a9bb41370f2f21de7a6e92f89816767b0a92a42857c4c3739883327eb76ab`
(422 raw observations, 435 approved evidence records across the entire
fixture). Decimal arithmetic with precision 80 and 12 fractional places,
half-even. Exact independent Fraction/integer-root check uses raw scalar + scale
and resolves every admitted numeric record, not just comparisons of values.
No forward estimates, total return, target prices, recommendations or trading.

### Manual expected comparisons from original fictional inputs

Amounts in millions for statements/multiples; prices per share. These are
not actual companies or historical market returns.

| Metric | Manual/independent formula | Actual saved result |
|---|---|---|
| ALPHA 2021–2025 CAGR | (207.36 / 100)^(1/4) - 1, 5 observations, 4 elapsed fiscal intervals | 0.2 |
| ALPHA 2025 gross margin | 124.416 / 207.36 | 0.6 |
| ALPHA 2025 operating margin | 41.472 / 207.36 | 0.2 |
| ALPHA 2025 net margin | 20.736 / 207.36 | 0.1 |
| ALPHA 2021 gross margin | 60 / 100 | 0.6 |
| ALPHA P/E | 207.36 / 20.736 | 10x |
| ALPHA EV/EBITDA | 518.4 / 51.84 | 10x |
| ALPHA 2025-12-31 to 2026-11-30 split-adjusted return | 70 / 50 - 1 | 0.4 |
| USINDEX matched return | 120 / 100 - 1 | 0.2 |
| ALPHA relative price performance | 0.4 - 0.2 | 0.2 ratio = 20 percentage points |
| BETA 2025 operating margin | 0 / 110 | 0 (observed zero) |
| BETA price return | 120 / 100 - 1 | 0.2 |
| DELTA 2023–2025 CAGR | (80/70)^(1/2)-1, three observations, two elapsed intervals | 0.06904496765 |
| BETA 2023 net margin | numerator missing | missing, null |
| GAMMA P/E | earnings -5, not a positive denominator | inapplicable, null |
| Cross-issuer proposed margin | wrong requested identity | invalid, null |
| Raw malicious expression | outside finite DSL | invalid, null |

CAGR validates actual consecutive annual fiscal records; prices require the
same common date window and split-adjusted convention, not total return.
Relative difference is percentage points, not percent of benchmark return.
Every quantity stores unit/scale and exact operand IDs with original source
pointer/artifact, retrieval and observation dates, and its invocation/producer
link. Calculation failure paths retain validated arguments and known
dependencies; invalid expression content/unknown IDs cannot become facts.
The graph is immutable on serialization, unique, deterministic for the saved
events and independently checked for cycles, missing links, source conflict and
same-number-but-wrong-record attacks. Cache uses share original retrieval ID
and date, but have distinct invocation and use nodes; their access date is
checked within the invocation.

### Actually executed and replayed artifact

`project/evals/batch6-numeric-probe.json` is 506,951 bytes, canonical JSON,
SHA-256 `49682ecb67fd5220183d74fa8994a7da4118545b3246f86bfece649279d2d301`.
Actual local process-based fixture adapter, SQLite cache, five real tool
implementations. Separate exact artifact verifier recomputes:

| Metric | Observed |
|---|---:|
| Tool records | 29 |
| Source-tool invocations (includes multi-issuer peers) | 12 |
| Calculator invocations | 17 |
| Actual fixture transport invocation records | 16 |
| Actual fixture fetch attempts | 12 |
| Cache hits (no new attempt) | 4 |
| Alignment records | 2 |
| Numeric original source uses (includes corporate action quantities) | 155 |
| Calculation uses (includes peer derived values) | 41 |
| Unique numeric observation/action/calculation records | 142 |
| DAG nodes | 485 |
| Directed dependency edges | 1,038 |
| Actual live attempts / SDK HTTP starts / model calls | 0 / 0 / 0 |

Numbers are uses and actual ledger entries: not unique source requests for
each value, not financial or model performance. Artifact data are only
genuinely fictional authored inputs/typed projections, no provider private
data, raw secrets or private settings. Exact replay uses the pinned generated
source artifact and stores no new provider calls. A fresh run has different
invocation IDs/timestamps. Administrative counts, dates and news text are
not treated as calculated monetary values.

## Actual reproducibility commands/results

From `equity-research-agent/project/`:

| Command | Actual result |
|---|---|
| `uv lock --check --offline` | Resolved 96 packages in 2ms |
| `uv sync --locked --offline --group dev` | Resolved 96 packages in 1ms; checked 93 packages in 0.67ms |
| `uv run --locked --offline python verify_baseline.py` | Verified 6 unchanged original source/license blobs |
| `uv run --locked --offline python tools/schema_manifest.py` | 31 model fingerprints and two module hashes |
| `uv run --locked --offline python fixtures/generate_fixtures.py --check` | Two fresh generations match versioned manifest byte-for-byte |
| `uv run --locked --offline python fixtures/check_expected.py` | 20 independent expected-answer checks passed |
| `uv run --locked --offline python tools/peer_manifest.py` | Verified 15 reviewed fictional pairs; SHA-256 `cdd45d7a0629ce8eea4bb71ab25af4e750b1d7fb89b44435656d4e3b8a393c5c` |
| `uv run --locked --offline pytest -q --junitxml=/tmp/batch6-tests.xml` | **275 passed in 13.38s**; 0 failures, errors or skips; 42 new tests. Exact stdout and cases in test-summary JSON |
| `uv run --locked --offline python tools/numeric_probe.py --output evals/batch6-numeric-probe.json` | saved actual script output; successful independent checks |
| `uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json` | exact canonical JSON snapshot round trip, matching graph/counts; 29 tools / 485 nodes / 1,038 edges |
| `uv run --locked --offline python tools/provider_smoke.py --preflight` | offline, explicit_live_flag false, 0 active grants, no Tavily credential; installed yfinance 1.8.0, Tavily 0.8.5 match pin. Pending no fetch |

Controlled-provider tests cover rate-limit exhaustion with two real gateway
attempt records, cache miss/hit/clear, previously tested cache expiry/corruption,
argument validation, incomplete histories, missing/negative/zero, incompatible
periods/currencies/price conventions, exact source identity, orphan/graph
cycle, rehashed forged quantity/producer, misdated cache use, and independent
arithmetic. The separate numeric method uses Fraction and integer nth-root
midpoint comparisons; source re-projection intentionally reuses existing
normalizers and schema identity checks. Not independent human annotation or
external audit. Raw rejected strings are intentionally unavailable; only their
denial metadata can be checked. No actual live authorization or rights
attestation, market/source vintage proof, or model/provider benchmark.

## Next batch prerequisites, no future scope begun

The ledger is a bounded synchronous in-process fixture-only run surface.
Batch 7 may consume ToolSuite records and their explicit terminal statuses,
and must carry actual tool and operand IDs, not infer model-generated numbers.
It must integrate the still-pending bounded planning/executor behavior using
the existing Plan/ResearchState contracts and retain original offline/live
distinctions; never treat a failed calculation as a valid step result or
claim a model executed these local probe operations. Calling the four earlier
source tools directly in a separately approved live mode does not authorize
numeric admission to the public fixture ledger. Real-source calculation
requires independently verified approved observations, explicit authorized
access, local-only retention and point-in-time rights/evidence. Do not add
provider operation from arbitrary model text, source snippets or URLs.
Original baseline two-ticker run Pending (0/2; authorization, source rights,
credentials as applicable and isolated runtime required), no comparison to
agent quality. No live market or Tavily smoke, model calls, cost or real
latency measured. Planner, ReAct comparator, charts/reports, Streamlit,
evaluation and educational IDE are later batches. Stop here.
