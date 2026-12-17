# Batch 1 setup verification — measured results only

Date: 2026-12-17. Environment CPython 3.12.16 / uv 0.13.15, Linux x86_64. No downloaded market observations, news or model requests. No benchmark, accuracy, token, cost or latency measurement.

| Check | Actual outcome |
| --- | --- |
| Original file inventory | 5 tracked agent files plus upstream root MIT license; 6 exact blobs and SHA-256 verified |
| Enhanced lock | Resolved 96 packages in 13.67s; 93 installed distributions with dev group |
| Original isolated requirements | 59 packages resolved/installed using generated hash-pinned baseline-resolved.txt |
| Both dependency checks | All installed packages compatible |
| Enhanced lock check | Resolved 96 packages in 1ms, exit 0 |
| Tests | 19 passed in 2.48s (installation/library smoke only) |
| Original CLI help | exit 0; required --ticker option |
| Original import and local format_number helper | actual import plus local numeric and missing-text formatting passed; yfinance available |
| Original live ticker trials | Pending, 0/2 |
| Enhanced live calls / provider usage | 0; enhanced application not built |

Commands executed from project/:
    uv lock --native-tls
    uv sync --native-tls --locked --group dev
    uv venv --python 3.12 baseline/.venv
    uv pip compile --native-tls --python baseline/.venv/bin/python --generate-hashes baseline/requirements.txt -o baseline-resolved.txt
    uv pip sync --native-tls --python baseline/.venv/bin/python --require-hashes baseline-resolved.txt
    uv lock --check --offline
    uv pip check --python .venv/bin/python
    uv pip check --python baseline/.venv/bin/python
    (cd baseline && .venv/bin/python agent.py --help)
    .venv/bin/python verify_baseline.py
    uv run --locked --offline pytest -q

Observed key output:
    Resolved 96 packages in 13.67s
    Resolved 59 packages in 10ms
    enhanced exit=0 baseline exit=0
    Checked 93 packages in 2ms
    All installed packages are compatible
    Checked 59 packages in 1ms
    All installed packages are compatible
    usage: agent.py [-h] --ticker TICKER
    Verified 6 unchanged original source/license blobs
    ...................                                                      [100%]
    19 passed in 2.48s

Original local helper smoke (using baseline/.venv interpreter with credentials unset): import agent, assert HAS_YFINANCE, assert format_number(1500000) == "$1.50M" and format_number("N/A") == "N/A"; it printed "Original import, yfinance availability and local format_number smoke passed; no stock retrieval or LLM invocation". These synthetic scalar examples are formatter tests only, not real market figures.

## Original baseline trial prerequisites

Original source's documented model/settings: ChatOpenAI gpt-4o-mini, temperature=0. It calls yfinance Ticker.info and LLM.invoke and requests a Buy/Hold/Sell verdict. The two requested live trials are Pending; the original AAPL and NVDA CLI examples were selected as candidate reproducibility cases but not executed. OPENAI_API_KEY and TAVILY_API_KEY are absent in process environment (name-only check), no permission to make paid live model calls was supplied, and actual Yahoo data use/retention/onward model transmission rights plus applicable exchange conditions are not confirmed. The original does not need Tavily; Tavily is only for later enhanced execution. No need to request secrets in chat. Given the out-of-scope historical verdict behavior, any separately approved baseline measurement must keep outputs local, not integrate them into the app or publish recommendations. No performance/depth/numeric-accuracy claim is inferred from the local smoke.

No benchmark fixtures, schemas, financial tools, agent logic, reports or IDE are implemented in Batch 1.

Final staged-candidate recheck (same environment): uv lock --check --offline and verify_baseline.py passed; uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch1-pytest.xml reported **19 passed in 3.04s**, zero failures/errors/skips. Sanitized machine-readable aggregate and individual case records: [batch1-test-summary.json](evals/batch1-test-summary.json). Original README's two Markdown hard-line-break spaces are preserved deliberately; whitespace check of new authored files passed.

## Batch 2 — contract and fictional benchmark validation (2026-12-17)

- Verified the published Batch 1 input revision `83a764d073f29b21c94de26e2f6c79819ec885b7`
  and six unchanged original source/license files. Lock check remains 96 packages.
- Offline suite: **95 passed in 5.73s**, 19 prior setup tests plus 76 Batch 2
  schema/fixture tests. Zero failures, errors, skips. Machine-readable
  [actual test results](evals/batch2-test-summary.json).
- [Schema manifest](docs/schema-manifest.json): 31 typed public contracts,
  including data and plan/state/report types, 31 JSON Schema fingerprints.
- [Fixture manifest](fixtures/manifest.json): 5 primary + 6 peer issuers +
  2 benchmarks; 422 numeric observation records (413 available, 4 missing,
  2 failed, 1 stale, 1 unsupported, 1 unverified), 41 source/artifact/provenance
  records each, 11 business descriptions, 9 fictional news items, 2 corporate
  actions and 435 approved evidence references. No calculated application outputs.
- Two fresh generated fixture directories matched each other and versioned
  hashes byte-for-byte. 20 independent literal expected-answer checks passed.
  Calculator/agent/report pipeline **not yet implemented**.
- Live original runs **Pending (0/2)**: authorization, rights and credentials
  not established. Enhanced and comparator provider metrics and economic
  accuracy likewise Pending, not claimed from fictional fixtures.

## Batch 3 — provider authorization, transport and cache (2026-12-17)

- Full offline suite: **171 passed in 8.85s** (95 prior + 76 new), zero
  failures/errors/skips. [Machine-readable evidence](evals/batch3-test-summary.json).
- [Actual offline smoke](evals/batch3-offline-audit.json): 6 invocations,
  4 fixture attempts (3 successful, 1 unsupported), 1 cache hit preserving
  original retrieval/capture identity, 1 live-disabled denial, 0 SDK HTTP
  request starts, 0 actual live provider attempts. No financial output.
- [No-fetch live preflight](evals/batch3-live-preflight.json): offline,
  explicit live flag false, zero loaded grants, no Tavily credential;
  installed yfinance 1.8.0 and tavily-python 0.8.5 match verified API
  shapes. Live smoke **Pending**; no explicit provider-session authorization
  or source-specific rights. No actual stock/news response or API latency,
  token/cost, investment-performance metric, or model result.
- [Provider boundary](docs/provider-boundary.md) describes supported
  scope, actual deadlines and cache policy, SDK limitations, local authorization
  instructions, source/vintage uncertainty and no silent live-to-fixture fallback.

## Batch 4 — historical statements and price history (2026-12-17)

- **193 tests passed in 10.57s** (171 earlier + 22 historical cases), zero
  failures/errors/skips. [Actual test summary](evals/batch4-test-summary.json).
  Six unchanged original files, 96 locked packages, 31 earlier contract
  fingerprints, two matching fictional fixture generations and 20 independent
  expected-answer checks verified.
- [Actual historical-tool smoke](evals/batch4-historical-smoke.json):
  14 local requests, 12 fixture fetch attempts, 2 cache hits, 0 live attempts,
  0 SDK HTTP request starts. Cache hits preserve original source retrieval
  timestamp, capture ID and exact original observation IDs. The fixture
  replay intentionally includes incomplete/sparse histories.
- Financial outputs: ALPHA and GAMMA each 5 complete annual statements
  (25 available observations each); BETA 5 with one missing field
  (24 available), DELTA 3 (15 available), ECHO 5 (25 available; stale fiscal
  coverage and non-calendar June fiscal closes). Negative income, genuine
  zero and missing values remain distinct. No margins or CAGR computed.
- Price outputs: ALPHA/GAMMA/USINDEX/ECHO/EUINDEX each 5 available exact
  quotes; DELTA 4 available and 1 missing. All are flagged sparse.
  Common valid dates ALPHA/USINDEX 5, GAMMA/USINDEX 5, DELTA/USINDEX 4,
  ECHO/EUINDEX 5. ECHO/USINDEX and unadjusted ALPHA vs adjusted USINDEX
  incompatible (0 pairs). Exact actions, quote IDs and source pointers
  retained. "Comparable" means common source dates only, not a dense
  daily series, total return or a performance claim.
- [Historical tool contract and field mapping](docs/historical-tools.md)
  records actual API scope, fixed cutoff, period/quote precision, warnings,
  local-only vendor candidates and additional default-deny metadata/action
  permissions. SDK shape tests were controlled fakes, not live SDK requests.
  Live historical verification **Pending**: explicit live authorization,
  actual source rights including retention and endpoint scope, and source
  evidence establishing historical fiscal/filing currency and vintage,
  corporate actions and price-adjustment provenance are missing.
  Original trial remains Pending (0/2). No cost, token, actual provider
  latency, market return, financial forecast, agent quality or investment
  outcome measured.

## Batch 5 — peer valuation inputs and source-grounded news (2026-12-17)

- **233 passed in 10.98s**, 193 prior + 40 new peer/news cases; zero
  failures/errors/skips. [Actual test summary](evals/batch5-test-summary.json).
  Six original baseline files, 96-package lock, 31 original contract
  fingerprints, exact two-generation fictional dataset and 20 independent
  expected answers still verify. [Peer selection manifest](fixtures/peer-selection.json)
  reproducibly verifies 15 authored pairs: only the fictional same-group
  business descriptions and fiscal/currency metadata support selection.
- [Actual peer/news offline smoke](evals/batch5-peer-news-smoke.json):
  33 invocations, 17 actual local fixture fetch attempts, 16 cache hits,
  0 live provider attempts, 0 SDK HTTP starts. Cached repetitions preserve
  original source/capture/observation/calculation/article IDs and retrieval
  time, with new invocation IDs and no new attempt. These are local fictional
  measurements, not SDK/market/model latency or performance.
- ALPHA: historical annual P/E and EV/EBITDA 10x/10x, gross/operating/net
  margin fractions 0.6/0.2/0.1 (existing independent fixture answers);
  15 comparable metric pairs across USONE/USTWO/USTHREE. BETA latest
  operating margin exactly 0; 15 comparison pairs. GAMMA negative net
  income/EBITDA -> both valuation ratios inapplicable (no value); nine
  margin pairs. DELTA three fiscal periods but valid latest period,
  15 pairs. ECHO June/EUR stale fiscal data, EUTHREE missing EBITDA,
  zero comparable metrics; ECHO/USONE incompatible currency and fiscal
  basis. These are standalone historical source inputs/ratios only,
  not implied value or a recommendation.
- ALPHA/GAMMA/ECHO each one attributed fictional recent article, BETA and
  DELTA zero; ALPHA seven-day window zero. Exact source/record/evidence
  references, no generic operations update inferred as a catalyst.
  Business qualitative example retains the original attributed description.
  Controlled SDK tests filter missing/malformed/stale/future dates and
  suspicious text, mark date-only/relevance unknown, deduplicate URL/
  normalized excerpt and flag conflicting versions/coverage; separately
  authored conflict test retains both exact contradictory source excerpts
  without inferred resolution. Zero denominator, incompatible basis,
  future publication, tampered calculation and source projection rejection
  tested. Fixture output and test fakes are not live provider evidence.
- Live source verification **Pending**: offline flags, zero grants, no
  Tavily credential; independently reviewed publisher, vendor and exchange
  scope/retention rights and authorization for exact local grants are
  missing. Current authorized valuation hints and Tavily estimated
  publication/optional separately permitted short snippets would still be
  unverified, not approved historical facts. Actual original trial Pending
  (0/2). No live dataset, cost, token usage, provider latency or market
  performance. See [peer/news policy](docs/peer-news-tools.md).

## Batch 6 — constrained calculator and verified numeric lineage (2026-12-17)

- **275 passed in 13.38s** (233 prior + 42 new Batch 6 cases); zero
  failures, errors or skips. [Exact test summary](evals/batch6-test-summary.json).
  Six unchanged baseline source/license blobs; 96-package lock and installed
  environment; 31 core model fingerprints/two module hashes; two reproducible
  generations of fictional-v1; all 20 independent existing expected answers;
  15 peer selection pairs verified.
- [Actual five-tool ledger](evals/batch6-numeric-probe.json), executed using
  the local fixture subprocess gateway and SQLite, then reloaded and
  independently verified from pinned raw observations. 29 tool records
  (12 source-tool invocations and 17 calculator invocations), 16 transport
  invocations (peer tool can request several issuers), 12 fixture attempts,
  4 cache hits, 2 alignments, 485 DAG nodes and 1,038 directed edges.
  155 numeric source **uses**, 41 calculated-result **uses**, 142 unique
  numeric source/derived records. Uses count appearances across tool outputs,
  not fresh source facts; raw approved observations and corporate action
  quantities are counted, not administrative numbers or news text.
  Zero real SDK requests, live attempts or model calls. Artifact SHA-256:
  `49682ecb67fd5220183d74fa8994a7da4118545b3246f86bfece649279d2d301`.
- Actual fixture examples (ratios, not percentages unless converted): ALPHA
  CAGR (207.36/100)^(1/4)-1 = 0.2; 2025 gross/operating/net margin
  124.416/207.36 = 0.6, 41.472/207.36 = 0.2, 20.736/207.36 = 0.1;
  2021 gross margin = 0.6, P/E 207.36/20.736 = 10x, EV/EBITDA
  518.4/51.84 = 10x. ALPHA price (70/50)-1 = 0.4, USINDEX
  (120/100)-1 = 0.2; relative difference 0.2 = 20 percentage points.
  BETA 2025 operating margin 0/110 = 0, return 0.2. BETA 2023
  missing income yields no margin; GAMMA negative earnings yields no P/E.
  DELTA 70 -> 80 over two annual transitions gives 0.06904496765,
  not a full five-year result. Wrong issuer and malicious expression have
  no result. All source and derived values are fictional.
- Independent Fraction/integer-root arithmetic, exact pinned record binding,
  provenance DAG reconstruction and exact JSON replay reject equal-number
  source substitution, rehashed tampered value/producer, incorrect
  periods/currencies/adjustments, stale inputs, missing or cyclic edges,
  misdated cache use, malicious input, retry exhaustion and rate-limit
  failure. Controlled fakes test error paths; they are not real provider
  metrics. The underlying historical normalization is reused for source
  reconstruction rather than independently reimplemented. No live provider
  observations admitted, no live model or agent trials.
- Live smoke **Pending** (no explicit authorization, no active rights
  grants, no Tavily credential, fixed fictional point-in-time policy; exact
  market/news source and historical adjustment/filing rights and evidence
  needed). No change to source access/redistribution policy; original
  baseline two-ticker execution also Pending (0/2). No cost, token usage,
  provider latency, market return, investment claim or agent-performance
  metric reported. See [numeric policy and run commands](docs/numeric-lineage.md).

## Batch 7 — Independent structured planner and bounded step executor (2026-12-17)
- **316 passed in 27.08s**, 275 prior + 41 new component cases; zero
  failures, errors or skips. [Actual test summary](evals/batch7-test-summary.json).
  Original six source/license blobs, 96-package lock, 31 core schema
  fingerprints/two module hashes, two regenerated fixture hashes, 20 expected
  answers, and exact prior Batch 6 ledger replay all verified.

- Initial plan validation uses actual `Plan`, `Step` and `RunManifest`
  contracts. The scripted three-issuer planning examples produced 6, 7 and
  8 ordered steps with all eight required report topics; the independent
  adversarial run used another six-step plan. No report or adaptive run
  was produced.
- [Actual component probe](evals/batch7-component-probe.json) executed
  seven selected steps in four run-local ledgers using the actual fixture
  process gateway and SQLite cache; **5 completed, 1 partial, 1 failed**.
  There were 28 proposed actions, 19 admitted tool invocations, nine
  rejected proposals, ten separate fixture transport invocations/attempts,
  zero live financial/news requests, and 21 scripted model boundary calls
  (4 planner + 17 executor). The 385 nodes and 801 relationships are
  totals of separate independently verified ledger DAGs, not a unified
  workflow/runtime trace. Exact saved artifact SHA-256:
  `84a72c86ab92493379a952c34d995aea7dcbad15b8a9eec1a3c894e1ef1253e6`.
- ALPHA historical revenue, margins, price comparison: 2, 3, 5 actual
  tool invocations respectively, all completed; verified numeric values
  are the existing fictional Batch 6 values. BETA news: one tool request,
  no approved article, failed with visible evidence-unavailable status.
  GAMMA peer comparison: one tool, partial because of incomparable measures;
  business metadata: one tool, completed from exact approved source.
  Separate ALPHA adversarial fan-out: 15 proposals, six admitted, nine
  rejected (five over cap, unauthorized tool, wrong security, malformed
  arguments, duplicate); goal completed using actual full-window evidence,
  terminal reason tool_budget. No rejected call produced an invocation.
- The [typed model/dispatch policy](docs/planner-executor.md) implements a
  LangChain structured action-loop equivalent to ReAct, not create_agent
  or a full LangGraph agent. The pinned installed SDK's structured parser
  and usage metadata were exercised with local HTTP mock responses only.
  The probe recorded no real token usage or model/provider latency/cost.
  Full saved-ledger replay checks admitted evidence, actual step completion,
  numeric/source identity, request/model attempt inventory and exact tool
  IDs. It uses the same deterministic goal-completeness policy, independent
  of model self-report; the Batch 6 numeric method independently recomputes
  quantities. Tests include rehashed/forged tool IDs, forged completion,
  prompt-source text omission, oversized fan-out, failed requests, validation
  exhaustion, unknown inputs/cross-run scope and context trimming.
- Actual LLM/market/news smoke **Pending**: no explicit authorization or
  reviewed source/retention grants, active Tavily credentials absent; a model
  trial needs explicitly authorized fictional input, configured model and
  model API credential. Actual original baseline two-ticker run Pending
  (0/2); no comparative agent quality or report completion asserted.

## Batch 8 — actual adaptive LangGraph research phase (fictional)

The actual compiled StateGraph executed the [typed research
workflow](docs/orchestration.md), with the previously tested planner,
executor, four source tools, deterministic calculator and immutable ledger.
All model responses were scripted; the saved probes used the genuine
local fixture subprocess gateway and per-run SQLite cache. Zero external
model, market, or news requests. There is no final report, plain ReAct
comparison, provider cost/latency benchmark or investment output.

| Actual saved run | Research status | Steps | Logical tools | Scripted model calls | Validation retries | Nodes entered/returned events |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| DEMO-ALPHA, amendment | completed | 12 | 27 | 41 | 1 | 56 |
| DEMO-BETA | partial | 8 | 15 | 28 | 0 | 40 |
| DEMO-GAMMA | partial | 8 | 15 | 28 | 0 | 40 |
| ALPHA fan-out | exhausted (tool cap) | 1 | 6 | 3 | 0 | 10 |
| ALPHA repeated no-progress | exhausted (validation) | 1 | 1 | 6 | 2 | 12 |
| ALPHA pre-cancelled | cancelled | 0 | 0 | 0 | 0 | 6 |
| **Total** | six separate runs | **30** | **64** | **106** | **3** | **164** |

ALPHA changed from eight initial steps to a revised plan with four
additional dated margin calculations (2021-12-31 through 2024-12-31;
the original latest-period margins step remains separate). All new
steps used actual completed historical-revenue prerequisite and exact
verified source evidence; all 12 steps completed, with all eight
research sections available. It used an explicitly configured 60-model-call
limit; not a reset. BETA had seven available sections, no recent
news; GAMMA had seven available and partial peer valuation. Both are
partial, not complete, with unmet sections visible. Across the full
three runs the maximum logical calls in any step was five; adversarial
fan-out reached, but never exceeded, six. Max executed steps was 12.
The three boundary runs exercised real graph fail/withheld transitions,
including two no-progress validation retries after the initial invalid
replan proposal. All six saved runs recorded 35 fixture transports,
23 actual fixture fetch attempts and 12 cache hits. These are not
64 new upstream requests. Actual token usage unavailable in all scripted
calls, cost not measured. Observed local elapsed ms in the event index are
fixture-only timings (not comparative or live provider latency).

[Readable event index](evals/batch8-event-index.json) lists exact plan and
result IDs, chronological nodes, counters, source-verifier results and
compressed/canonical JSON SHA-256 for every complete typed trace. The six
GZIP artifacts in evals/ retain exact JSON including the full original
transport and calculation DAG. Replay checks actual dispatch scope and visible
operands, numeric/source integrity, step evidence, amendment decisions
and event/order accounting. Original Batch 2 report-state schema remains
unchanged; this new research-phase state does not invent a ReportSpec
or fabricate single-capture provenance for multi-source calls.

Live source/model experiments and unchanged baseline two-ticker trial
remain Pending: explicit authorization, source rights and retention grants,
approved model and applicable credentials required. No production or
financial-effectiveness claim. See [handoff](../BATCH-08-HANDOFF.md)
for actual test evidence and remaining limitations.
