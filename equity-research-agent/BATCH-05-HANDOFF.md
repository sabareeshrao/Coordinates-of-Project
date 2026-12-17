# Batch 5 / 15 — Peer Valuation Metrics and Evidence-Grounded News

**Status:** Batch 5 completed for the original fictional-v1 dataset and
controlled-provider regression tests. Live actual data verification Pending.
Project 6 / 20 (source plan Day 07), not a completed analyst/IDE.

## Revisions and scope

- Exact published Batch 4 source input:
  `f8d9fbb13ff9fbc25ccfd13cf070ab92f3f2a5ea`. Verified the original
  published tree is byte-identical to the previous locally tested tree,
  read current AGENTS.md, catalog.md, earlier contracts, provider/financial
  and price tools, data policy and Batches 1–4 handoffs. Prior test suite:
  193 passed in 9.57s.
- AGENTS.md blob `a3f2eb969d30289ec08f05b50c1aef59f067cc67`;
  catalog.md blob `31cd57cbd983eea5482a7276bcf42a8b289c0d8c`
  (still five completed projects). Both unchanged. No original baseline,
  original fixture generator/manifest/expected answers, existing
  data/research-state schema, dependency lock, unrelated project, IDE,
  catalog, visibility, personal-profile, interview or LinkedIn change.
- Main concurrently advanced to `03298d98150c4eb1f4dd1ce911319819b236a1f8`
  (Day 06 Batch 7). Verified zero project, AGENTS.md or catalog.md differences
  from the Batch 4 input revision; rebased the tested tree onto that parent
  without overwriting unrelated work.
- The Git commit containing this co-committed handoff is the authoritative
  Batch 5 revision. Tested source/artifact hashes below identify exact bytes.
  No Batch 6 general calculation engine, plan, report/UI, or deployment.

## Six-task reconciliation

| Task | Actual completion/evidence |
| --- | --- |
| Peer valuation | `PeerTools.get_peers_metrics(tickers)`: target first + up to three distinct, explicitly selected issuers; original annual/point observations, five scoped ratios with exact IDs, negative/zero denominators inapplicable, stale/unknown unavailable, per-metric compatibility. Source/derived types separate; no appraisal. |
| News search | `NewsTools.search_news(query, days=30)`: exact issuer query only, bounded UTC dates/results, existing gateway and Tavily adapter, source grant checks, exact fictional evidence, no external article retrieval. Local live candidates unverified. |
| Peer policy | 15 authored pairs in reproducible manifest with source business IDs, group, currency, annual fiscal month and explicit rationale/differences/limitations. Unreviewed, wrong period/currency or unknown comparisons blocked. No independently verified industry similarity. |
| Attribution/safety | Original source pointers, payload/provenance/evidence IDs, exact publisher/date and cutoff in fixtures; authorized host/date candidates in live mode. Separate optional exact-host short-snippet rights; metadata-only default. Dedupe, date rejection, conflicting versions/coverage, lexical injection/security warnings; no arbitrary tool instruction or model use. |
| Qualitative contract | Source-citation groups for source-reported business summary and only uncertain/conflicting risk/catalyst review topics. No invented causal assertion, recommendation or numeric fact; original quote and references retained; distinct conflicting reports preserved. |
| Actual tests | 40 new cases, 233 full-suite passes; independently checked expected ALPHA and GAMMA/BETA/DELTA/ECHO outcomes, adversarial zero and negative denominators, missing input, tampered source/ratio, cache, date/currency/period, duplicate/contradictory/injected/unavailable news and controlled live default-deny routes. |

## Changed files

Paths relative to project/ unless noted.

| File | Change |
| --- | --- |
| peer_tools.py | Typed peer inputs, manifest review, original point-valuation binding, precise annual ratio lineage and comparison eligibility. |
| news_tools.py | Bounded query, source/capture validation, strict fixture evidence and separate local candidate records, dedup/conflict warnings, qualitative citation contracts. |
| fixtures/peer-selection.json | 15 authored reviewed target/peer pairs; source business IDs, fiscal basis and currency. No original fixture records altered. |
| tools/peer_manifest.py | Reproducibly verifies reviewed selections against original exact fixture; explicit maintainer regeneration option. |
| historical_tools.py | Reuse the same raw financial gateway request for peer and historical normalizers; no duplicate fetch or altered historical results. |
| provider_contracts.py | Default-deny point-valuation hint and per-host news excerpt permissions, restricted safe URL/text handling, typed news exclusion diagnostics, explicit duplicate normalization. |
| provider_adapters.py | Conditional current valuation hints, authorized bounded local title/excerpt, date and lexical safety exclusions; no full article request; forecast/target fields discarded from explicitly granted broad SDK endpoint. |
| provider_cache.py | Version live market and news projection keys; preserve fictional request/capture IDs and original retrieval date. |
| tests/test_peer_news_tools.py | 40 parametrized/standalone cases for actual pinned source, source/calc integrity, compatibility, cache, end-to-end controlled SDK and independent adversarial cases. |
| tools/peer_news_smoke.py | Actual spawned worker and temp SQLite cache on pinned fictional data. |
| docs/peer-news-tools.md | API verification, all field/date/ratio/rounding/peer/news/qualitative decisions and limitations. |
| docs/data-policy.md, docs/provider-boundary.md, docs/historical-tools.md | Batch 5 clarifications/superseding optional permission and projection versions. |
| README.md, results.md, evals/README.md | Updated status, reproduction and actual results references. |
| evals/batch5-peer-news-smoke.json, evals/batch5-test-summary.json | Actual sanitized fictional records, invocation audits and JUnit-derived test outcomes. |
| ../BATCH-05-HANDOFF.md | This handoff. |

## Source and evidence policy

Same bounded gateway and 15/45s attempt/request deadlines, source rights,
maximum attempts, private SQLite retention, cancellation and error
redaction as Batch 3–4. Additional valuation_metadata_permitted (default
false) can authorize current get_info marketCap/enterpriseValue hints
only; not historical timestamps, approved values or vendor supplied
trailing/forward ratios. news_excerpt_hosts (default empty) is an exact
subset of reviewed news_hosts; only reviewed local title up to 160 and
exact content prefix up to 240 characters retained, never raw/full
article. No approval or redistribution assumed by character count.
Default metadata-only. Authorization/cache scope includes separate
flags, provider projection versions and source-specific retention.
Official Tavily Search/Python SDK docs and help-center rights guidance,
and yfinance 1.8.0 income/get_info docs were rechecked; installed Tavily
0.8.5 actual search signature verified. Controlled SDK method/response
tests do not measure provider performance. See [specific API links and
policy](project/docs/peer-news-tools.md).

The annual valuation denominator must already be published at the exact
valuation observation timestamp. No trailing/forward or cross-period
ratios, no FX; actual original Decimal quantities, supported scales,
12 fractional digit half-even presentation outputs. Approved CalculatedMetric
IDs and original Observation IDs remain separate. Unavailable inputs
produce null calculation with explicit reason. This narrow five-ratio
peer layer is not the Batch 6 general calculator.

News queries are issuer-only identity, not free-form text; 1–366 UTC
calendar days and max 20 results. Date-only provider metadata remains
unknown timestamp, all Tavily publication-or-update estimates unverified.
Permission failure terminal; missing/malformed/stale/future dates discarded
and counted, source-identity conflict withholds evidence. Exact/possible
syndication dedupe and same-URL/title conflict flags are conservative
lexical handling, not semantic fact checking. Lexical safety alerts
are incomplete: the decisive boundary is all text untrusted, no arbitrary
query or instruction parsing, no model, no automatic source approval.
Generic historical news cannot establish a catalyst; qualitative source
groups are exact attribution, with uncertain/conflicting review topics,
no appraisal or causal prediction. Live metadata/excerpts never become
approved numeric or qualitative source records.

## Reproducible commands and actual outputs

From project/:

    uv lock --check --offline
    uv run --locked --offline python verify_baseline.py
    uv run --locked --offline python tools/schema_manifest.py
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    uv run --locked --offline python fixtures/check_expected.py
    uv run --locked --offline python tools/peer_manifest.py
    uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch5-tests.xml
    uv run --locked --offline python tools/peer_news_smoke.py
    uv run --locked --offline python tools/provider_smoke.py --preflight

Lock: resolved 96 packages. Verified six unchanged original source/license
blobs; 31 original schema fingerprints and two module hashes; two fresh
fictional generations byte-for-byte against original manifest; 20
independent expected-answer checks. Original exact bundle SHA-256
`cb6a9bb41370f2f21de7a6e92f89816767b0a92a42857c4c3739883327eb76ab`.
Peer manifest: 15 reviewed fictional pairs, SHA-256
`cdd45d7a0629ce8eea4bb71ab25af4e750b1d7fb89b44435656d4e3b8a393c5c`.

Final actual pytest stdout:

    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 92%]
    .................                                                        [100%]
    233 passed in 10.98s

Zero failures, errors, skips in final suite; 193 prior + 40 new.
During development a new same-day publication regression's synthetic
observation fingerprint initially used a +00:00 timestamp spelling instead
of the canonical Z spelling; corrected the test input to the existing
wire format, re-ran the full suite and verified the late-publication
denominator remains rejected. [Actual per-test summary](project/evals/batch5-test-summary.json).

[Actual offline smoke](project/evals/batch5-peer-news-smoke.json) ran the
real local spawned worker and SQLite cache: 33 requests, 17 local fixture
fetch attempts, 16 actual cache hits, zero SDK HTTP requests or live/model
calls. Values below are actual authored-fictional source input calculations
and evidence matches, not market metrics or investment performance:

| Fictional case | Observed result |
| --- | --- |
| ALPHA with 3 US peers | Annual P/E 10x, EV/EBITDA 10x; margins 0.6/0.2/0.1, 15 comparable metric pairs |
| BETA with 3 US peers | Latest operating margin 0, 15 pairs |
| GAMMA with 3 US peers | Negative earnings/EBITDA -> no multiples; 9 margin pairs |
| DELTA with 3 US peers | Three annual periods, valid latest period; 15 pairs |
| ECHO with 3 EU peers | EUR June fiscal end stale; EUTHREE missing EBITDA; 0 comparable pairs |
| ECHO / USONE | Currency and fiscal mismatch; 0 pairs |
| ALPHA/GAMMA/ECHO recent news | 1 exact authored article each |
| BETA/DELTA and seven-day ALPHA | 0 matching articles |
| Repeated peer/news invocation | Identical source/capture/observation/calculation/news IDs, no fetch attempt |
| Controlled duplicate/future/missing/contradictory/injected news | Withheld invalid/untrusted content or uncertainty flagged; no numeric fact or invented causal claim |
| Controlled live valuation/news SDK response | Unverified candidates only; no approved ratios, news or qualitative evidence |

## Remaining prerequisites / Batch 6

Actual no-fetch preflight: offline, explicit live authorization false,
no loaded grants, Tavily credential absent, yfinance 1.8.0 and Tavily
0.8.5 pins match. Actual Yahoo/Tavily/source publisher/exchange contracts,
license scope, retention and model/redistribution permissions, explicit
operator authorization and credentials are unresolved. Independently
verified historical fiscal filings/market valuations and publisher
original publication/relevance are needed even if current calls later
authorized. Original historical baseline trial Pending 0/2 unchanged.
No real provider metric, time, spend or model result invented. News
dedup/contradiction and lexical detection cannot establish truth,
materiality, broad safety or fairness; future report requires run-scoped
approved source reference checks.

Batch 6 may implement broader deterministic formula engine using
existing typed source Observation/CalculatedMetric contracts, preserving
peer/date/currency restrictions and unverified live status. Do not treat
the authored benchmark as finance advice or automatic recommendation.
No later batch started; completed-project catalog untouched.

## Tested source/artifact SHA-256 fingerprints

```text
64a34583a182edf7bddcd5d850669183dd2ebd6b3ee40c367833af7e9ea6c0a0  peer_tools.py
2de58b3501c6fb42037a15ed6047324b2213d2f335d54d993fcca93866e1137a  news_tools.py
30e66585c355479da49f4f2e22fb6c4c80b4bec90edcd9e36bd6ab5e46c48a47  historical_tools.py
3d6207e688e5853b7b2f1203b087ae04b11ea4d91f53d1b79cd9530ec242b5fe  provider_adapters.py
8c705274f4673e31413bafb2febfc173f1127f4019abba819bf6a9246c44bcb3  provider_contracts.py
a9677298574bd3b7c030f40ad3fb770f7509886b47e124fc295e320fe13daca2  provider_cache.py
cdd45d7a0629ce8eea4bb71ab25af4e750b1d7fb89b44435656d4e3b8a393c5c  fixtures/peer-selection.json
6c94e5109ba6fccf5824041c2498bfb421765de551ee297a20e93c013ab01126  tools/peer_manifest.py
0314635a4cc6c4df1df2924ba9040784f09bd3faff16452237e421ece2130d46  tools/peer_news_smoke.py
746bdb98bf58b0c99d0d8bc60e4aafee2c4f31e4b5d290e26264485b5ab77c64  tests/test_peer_news_tools.py
e7f90c75fcef3dee5d7b8d50961c2b756c5eadd0198fa3e361aad2d44b77789d  evals/batch5-peer-news-smoke.json
1f52b996c3254450bc29930ca6b9fbf4a1c8aefa241e4f67d910a389399350e6  evals/batch5-test-summary.json
```
