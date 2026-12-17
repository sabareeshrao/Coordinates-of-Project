# Batch 4 / 15 — Historical Financial Statements and Price History

**Status:** Batch 4 completed against the fixed fictional snapshot; actual
live verification Pending. This is Project 6 / 20 (source plan Day 07),
not a completed analyst, agent or coordinate IDE.

## Revisions and preservation

- Batch 3 project source pin: `da3e0c799be7abdb6d43d79ab189d457eb1d2d7c`.
  Read AGENTS.md, catalog.md, Batch 1–3 handoffs, contracts, original source
  and provider/cache implementation. Re-ran 171 prior tests (171 passed).
- Release parent checked before staging:
  `83403472fc6c7a165fd8a4dd879a652453e603df`; an unrelated
  self-critiquing-writer update arrived during development. Fast-forwarded it
  without changing its files. No differences to the equity project,
  AGENTS.md or catalog.md between those two input revisions.
- This handoff is co-committed with the implementation. The actual containing
  Git commit is the authoritative Batch 4 revision (no self-referential
  commit hash). Source and artifact fingerprints below identify tested bytes.
- All six baseline source/license blobs and original source revision remain
  unchanged. Existing 96-package lock, 31 earlier schema fingerprints and
  fictional-v1 fixture generator, expected answers and manifest unchanged.
  No new dependency. No repository visibility, catalog, IDE, unrelated
  project, LinkedIn, interview, or personal content modifications.

## Task disposition

| Batch task | Implemented and tested |
| --- | --- |
| Annual issuer tool | `HistoricalTools.get_financials`; five requested annual fiscal ends, exact source-field map, verified fictional business evidence, missing/negative/zero values, currency and fiscal filing dates. Live SDK yearly method returns unverified local candidates only. |
| Price history and benchmark | `get_price_history`, explicit date windows/convention, market metadata, authorized optional action fields, exact original IDs; `align_price_history` intersects available dates with typed paired IDs. No interpolation, FX or return arithmetic. |
| Annual fields and dates | Annual 350–380 day inclusive interval, end-year identity, separate publication timestamp/retrieval, exact field matching; duplicate/conflicting/short/stale/ambiguous periods, missing fields and future rows flagged or blocked. |
| Price normalization | Sort and deduplicate, reject conflict and invalid weekend labels, gaps/start/end coverage and insufficient history visible, timezone label conversion where metadata verified, split/dividend evidence, separate unadjusted and price-only conventions. |
| Actual fixture and controlled SDK tests | 22 new test cases, 193 total tests; ALPHA/GAMMA complete, BETA absent net income and zero operating income, DELTA short history/missing price, ECHO EUR/June fiscal dates and stale fiscal span. Controlled malformed, corrupted, duplicate, nonannual, future, missing currency and SDK metadata paths. |
| Mapping and reproduction | New historical-tools documentation, actual offline smoke (including repeats/cache), sanitized fixture observations, audit IDs, tests and command evidence. No margin, CAGR, returns, peer/news or planning implementation added. |

## Changed files

Paths below are relative to project/ unless noted.

| File | Change |
| --- | --- |
| historical_tools.py | Typed ticker/window, statement and price response contracts, explicit issues, original artifact binding, fiscal/price normalization and benchmark alignment. |
| provider_contracts.py | Current optional vendor metadata, restricted business/action grant booleans; preserve fixture capture IDs; permit historical duplicate rows only for explicit normalization; no live facts approved. |
| provider_adapters.py | Verified yfinance annual income API, current exchange/timezone/instrument metadata, explicit permission-gated get_info and corporate actions, bounded source projection, no adjusted-vintage claim. |
| provider_cache.py | Live market projection version isolation; prior fixture keys unchanged. |
| tests/test_historical_tools.py | 22 cases (including parametrizations); actual source-value/ID comparisons, controlled fake and failure paths, cache reuse and cutoff checks. |
| tools/historical_smoke.py | Actual spawned fixture gateway and temporary SQLite cache, deterministic fictional examples and sanitized audit. |
| docs/historical-tools.md | Field mappings, policies, verified SDK links/signatures, local commands, exact examples, limitations. |
| docs/provider-boundary.md | Current grant/SDK/cache semantics superseding earlier market transport decisions. |
| README.md, results.md, evals/README.md | Updated verified project status, reproduction and evidence references. |
| evals/batch4-historical-smoke.json | Actual local fixture observations and audit, no market data. |
| evals/batch4-test-summary.json | Actual per-test JUnit-derived summary. |
| ../BATCH-04-HANDOFF.md | This handoff. |

## Actual reproducibility evidence

From project/ (CPython 3.12, uv locked environment):

    uv lock --check --offline
    uv run --locked --offline python verify_baseline.py
    uv run --locked --offline python tools/schema_manifest.py
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    uv run --locked --offline python fixtures/check_expected.py
    uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch4-tests.xml
    uv run --locked --offline python tools/historical_smoke.py
    uv run --locked --offline python tools/provider_smoke.py --preflight

Actual final suite stdout:

    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 10.57s

Zero failures/errors/skips. [Machine-readable individual test records](project/evals/batch4-test-summary.json).
Lock: resolved 96 packages; verified six unchanged baseline blobs; schema
manifest verified 31 model fingerprints and two earlier module hashes; two
fresh fictional fixture generations matched the versioned manifest
byte-for-byte; 20 independent expected-answer checks passed. Bundle hash
`cb6a9bb41370f2f21de7a6e92f89816767b0a92a42857c4c3739883327eb76ab`.
No fixture or ground truth changed.

[Actual smoke evidence](project/evals/batch4-historical-smoke.json):
14 requests, 12 fixture fetches, 2 cache hits, zero live attempts and
zero SDK HTTP request starts. Real spawned local worker and SQLite behavior,
not simulated provider performance. Cache repeats have identical capture
and original observation IDs, distinct invocation IDs and no fetch attempts.

| Fictional result | Actual verified output |
| --- | --- |
| ALPHA | 5 annual periods, 25 available observations, revenue 100/120/144/172.8/207.36 million USD |
| GAMMA | 5 annual periods, 25 available observations, revenue 120/110/100/90/85; last net income -5 and EBITDA -2 |
| BETA | 5 periods, 24 available observations, 2023 net income missing and 2025 operating income 0 |
| DELTA | 3 periods, 15 available observations; June price observation missing |
| ECHO | 5 periods, 25 available observations, EUR and June fiscal year end, stale coverage |
| ALPHA/USINDEX and GAMMA/USINDEX | 5 actual common quote dates each |
| DELTA/USINDEX | 4 actual common quote dates, unmatched benchmark June date retained |
| ECHO/EUINDEX | 5 actual common quote dates |
| ECHO/USINDEX and unadjusted ALPHA/adjusted USINDEX | incompatible, zero pairs |

All fictional price series sparse (not full daily data). ALPHA source split,
dividend and both raw/adjusted close arrays preserved; no total return
or return percentage calculated. Actual fictional data only, no
market/economic performance or production investment claims.

## Live status and next prerequisites

Actual no-fetch preflight: offline, explicit live flag false, zero loaded
grants, no Tavily credential; installed yfinance 1.8.0 and Tavily 0.8.5.
Verified installed yfinance method signatures and linked official documentation
in [historical tool documentation](project/docs/historical-tools.md).
SDK tests use controlled fakes (including authorization-gated metadata,
optional corporate actions, future cutoff, missing reporting currency and
timezone-local daily labels). No live provider request or credential value
was used. Original two-ticker baseline remains Pending (0/2) unchanged.

For live sources: actual source/exchange terms, scope including broad SDK
endpoints, retention and redistribution permission, explicit operator
authorization and exact time-limited local grants; independently verifiable
as-of fiscal starts, annual filing dates, reporting currency, revision history
and price-adjustment/action provenance are required. Vendor current data
remain unverified and cannot populate approved observations. The 450-day
fiscal staleness and 7-day price endpoints are explicit coverage heuristics,
not regulatory filing deadlines or exchange trading calendars. Sparse
historical labels/no lookahead, no invented observations, no FX, no total
return, no forecast. See documentation for all limitations.

Batch 5 may consume the existing provider boundary and historical typed tools
and pinned fixtures for peer/news functionality. Calculation formulas,
planner, comparator, UI, evaluation, IDE, release are intentionally deferred.
No next batch started. No completed-project catalog entry.

## Tested source/artifact SHA-256 fingerprints

```text
fb9f73dc42b71facb124dba61e0597b707d65a5a01b3d30c257ba67355f221ef  historical_tools.py
72b7e64d886d61c89ef77780af6e174c1fcd34c1454fbd7dba61983a6f3038e5  provider_contracts.py
677ea54ed6800a6e521de323827840b4eacb1b950b2a2cec2d4401ce407aa2ec  provider_adapters.py
f9ead426183a93c747cce25d78431dce025b7edc375f03c326d45b6c522fad3c  provider_cache.py
4bca57f8cdc117850a11d58556d99d700cd0b8f9681bbcea3855506fff945cb3  tests/test_historical_tools.py
0bce1967e82365a9cbd95d62c4d0b5455733d940bd66325710fb0fcc117d296e  tools/historical_smoke.py
ac15ab9f395e943b8bddc2c026f710d048d3f77f1db0733cfd6f209a4445e489  evals/batch4-historical-smoke.json
17efb32ff76954f78a97fff36e7494239c995ab9f2657f2beffe117c88648584  evals/batch4-test-summary.json
```
