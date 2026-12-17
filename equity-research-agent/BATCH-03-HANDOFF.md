# Day 07 — Batch 3 of 15: Provider Adapters, Authorization, Cache and Failure Handling

**Scope:** Project 6 / 20. Batch 3 offline implementation and controlled SDK
contract tests complete. Live source access and actual provider smoke Pending;
no financial interpretation, tool/calculator execution, graph, agent, report,
UI, IDE/replay, deployment or completed-project catalog entry.

## Six-task reconciliation

| Task | Actual delivery / status |
| --- | --- |
| 1. Shared transport boundary | Complete: strict normalized ticker/venue/currency, operation/window/cadence/adjustment/as-of, bounded requests and responses, source-specific identity/authority, cancellation, sanitized typed errors, per-attempt and invocation audits. Spawned process deadline and bounded SDK requests. |
| 2. Disk cache | Complete: fixed private SQLite transactional JSON cache, key includes provider/version, venue, ticker, currency, request operation, window/cadence, adjustment, cutoff, results limit, grant fingerprint. Integrity, TTL, bounded entries/bytes, atomic replacement, original retrieval vs hit timestamp, no stale/future fallback, safe clear/purge. |
| 3. Provider interfaces | Fixture adapter reads versioned Batch 2 actual fictional source records. Live yfinance/Tavily adapters use verified installed SDK signatures and official documentation, exact grants, constrained vendor metadata/URL validation and unverified historical-vintage status; controlled fake SDK tests pass. Actual credentialed/authorized calls Pending. No fictional substitution. |
| 4. Config and failure handling | Configured caps, retryable class allowlist, finite exponential delays, Retry-After guard, separate authentication/permission/unsupported/no-results/malformed/oversized/rate-limit/quota/timeout/cancelled/look-ahead statuses and safe audit. No secret/error-body logging. |
| 5. Cache tests | Passed key isolation including provider version and authorization, corrupt entry detection, future-response rejection and metadata identity validation, expiry, concurrent writes, retention disabled, stale failure without fallback, eviction and safe clear/purge/symlink. |
| 6. Transport tests and live preflight | Passed actual subprocess cancellation/timeout/error sanitization, bounded SDK session response tests using controlled responses, explicit live-disabled/authorization-denied paths, retries and backoff cancellation, dangerous strings/URLs/paths and SDK method arguments. Offline smoke six invocations, zero SDK HTTP calls. Actual live smoke Pending, not simulated as real. |

## Repository / prior status

- Read current AGENTS.md (blob `a3f2eb969d30289ec08f05b50c1aef59f067cc67`),
  Batch 1–2 code, source/data policy, environment docs and both handoffs.
  Verified published Batch 2 `10cadfb72d0528c9f6bdb4bd88a3fd67d30f0da9`
  as the actual starting revision. Batch 1 source pin and archive unchanged;
  six archived file hashes passed. Batch 2 schema and fixture manifests and
  20 independent expected answers verified unchanged. Prior suite 95 passed
  in 7.86s before changes. No altered dependency or original baseline.
- Main advanced independently to `74e525eb8f2a34fb7875c095af7af82a935fcb95`
  (Day 06 Batch 5); confirmed no diff under equity-research-agent/,
  AGENTS.md or catalog.md between those bases; fast-forwarded before commit.
  This handoff's containing GitHub commit is the exact authored Batch 3
  revision. No changes to Day 06 or unrelated files, catalog, visibility,
  Pages or source snapshot. Catalog blob `31cd57cbd983eea5482a7276bcf42a8b289c0d8c` unchanged.
- Locked CPython 3.12.16, uv 0.13.15; uv.lock 96 packages and SHA-256
  `cc42efd8ce658199f75eb75b9c7fdc1c775dc634a6982a887488fca48af51964`.
  yfinance 1.8.0, tavily-python 0.8.5, pydantic 2.14.4,
  curl-cffi 0.17.1; official API references and exact installed method
  parameters in [provider boundary](project/docs/provider-boundary.md).

## Changed files

New under project/:
- `provider_contracts.py`, `provider_adapters.py`, `provider_cache.py`,
  `provider_gateway.py`
- `tools/provider_smoke.py`, `tests/test_provider_boundary.py`,
  `docs/provider-boundary.md`
- `evals/batch3-offline-audit.json`, `evals/batch3-live-preflight.json`,
  `evals/batch3-test-summary.json`

Updated: project/`.env.example`, `config/defaults.toml`, `README.md`,
`docs/data-policy.md`, `evals/README.md`, `results.md`. Added this handoff.
No local credentials, grant file, DB, cache, temporary SDK cookies,
vendor responses, generated fixtures, or baseline files tracked.

## Adapter contract, cache and source access

Use ProviderRequest → ProviderGateway.execute → ProviderResult with Capture
and RequestAudit. Input is strict typed normalized args; invalid untyped
arguments fail before admission. FixtureAdapter reads Batch 2 regenerated
manifest-verified data; LiveAdapter is separate, no automatic fallback.
Returned invocation audit has stable provenance ID and every attempt with
source tool/vendor/args/window/status/timestamp, cache disposition and SDK
requests-started counts (unknown when child killed; not inferred actual
remote calls). Cache hits have no upstream attempt. Capture retains original
retrieval/source IDs, original fixture artifact identity and vendor-returned
market symbol/exchange-code/trading currency; no invented financial
facts. Captured raw projection is not original HTTP wire bytes or approved
financial observation. Model calls reserved as distinct event type, never
issued here. Future graph must preserve returned auditable results.

Default offline, no live credentials needed. Enable live only when operator
has independently verified actual provider and source-specific rights and
authorized usage. Requires both explicit environment flags, exact local
SourceGrant with full endpoint-scope permission, expiry, source review,
allowed window/retention and news publisher hosts, plus Tavily key.
Live source scope limited to expected XNAS/XNYS/XASE USD mappings (controlled
shape tests; actual vendor mappings not verified by paid/live trial). Any
live capture with data is unverified pending historical vintage/reporting
currency/adjustment/evidence normalization. Future and identity-mismatched
data rejected. Tavily returns only approved HTTPS URL/date metadata, no
title/content, no external article fetch. Unknown rights are not permission.

DiskCache fixed cache/provider-v1/captures.sqlite3, JSON via transactional
SQLite, private directory, no user paths, safe clear/expiry. 128 entries /
8MB logical bound; SQLite page limit plus overhead/journal, short lock wait;
TTL fixture 24h from store, market 1h/news 15min from source retrieval
shortened by grant retention/expiry. No hit refresh, no stale-on-error,
no cache rights bypass, no secret payload or restricted data cached.
Explicit purge/clear command only affects cache rows.
Per-request attempt 15s/overall 45s, max 3 attempts, 12 SDK session
starts per attempt, 500KB serialized response, max 2,000 rows, backoff
0.5–5s; only timeout/rate-limit/transient configurable. Do not retry known
permanent/permission/privacy errors, unsupported, quota, no results.
Source identity validation repeated on cache read, write and gateway use.
See [full provider/cache policy](project/docs/provider-boundary.md) for
precise semantics, official API links and reproducible commands.

## Actual commands and tests

From project/:

    uv lock --check --offline
    # Resolved 96 packages in 1ms
    uv run --locked --offline python verify_baseline.py
    # Verified 6 unchanged original source/license blobs
    uv run --locked --offline python tools/schema_manifest.py
    # Schema manifest: 31 model fingerprints and two module hashes
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    # Two fresh generations match versioned manifest byte-for-byte
    uv run --locked --offline python fixtures/check_expected.py
    # Independent expected-answer checks: 20 passed
    uv run --locked --offline python tools/provider_smoke.py
    # 6 calls; 4 fixture attempts, 1 cache hit, 0 live attempts, 0 SDK requests
    uv run --locked --offline python tools/provider_smoke.py --preflight
    # offline, live flag false, no loaded grants, no Tavily credential, SDK pins match
    uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch3-tests.xml
    # ........................................................................ [ 42%]
    # ........................................................................ [ 84%]
    # ...........................                                              [100%]
    # 171 passed in 8.85s

95 prior + 76 new tests; zero failures, errors or skips (JUnit suite 8.846s).
The actual offline smoke used the real fixture adapter, real process runner
and real SQLite in a temporary directory; three successful fixture fetches,
one unsupported scripted attempt, one real cache hit, one blocked live request.
No model/provider performance implications. Actual SDK response shape and
network guard tests replace SDK methods or HTTP session requests with
controlled fakes; Python subprocess and cache concurrency tested locally.

| Recorded artifact | SHA-256 |
| --- | --- |
| [Safe fictional invocation audits](project/evals/batch3-offline-audit.json) | `7ac81107d3033ffa6f22fbd9b1db481c726b019b8a8368337f8caed20f8d8220` |
| [No-fetch live preflight](project/evals/batch3-live-preflight.json) | `54f08277405d0f35b562cd3da65e65a2778ba6036a07db0304874266dbf273e1` |
| [Machine-readable actual test summary](project/evals/batch3-test-summary.json) | `994e4929824538d683fad1d5eb43641b62cdf0a6590f9f99a2abc459733076ad` |

## Pending and Batch 4 prerequisites

- Live smoke remains **Pending**. Explicit live access authorization, actual
  source-specific contractual rights (including permitted endpoint data,
  retention and any subsequent model transmission) and appropriate credential
  unavailable/unconfirmed; default gate denies. Original baseline trial remains
  Pending (0/2). No actual live market/news/model response, token/cost or
  provider latency/quality benchmark.
- SDK network behaviors verified through installed signatures, official docs
  and controlled responses, not actual provider trial. Tavily HTTP stream
  cap; yfinance SDK materializes responses before cap, worker bounded memory
  on supported POSIX, deadlines/cancellation, bounded SDK request count. This
  is not a yfinance streaming wire cap; SDK redirects fail closed and portable
  OS memory limits and Windows behavior not independently tested. Local setup,
  process cleanup and scheduler delay may add small overhead to deadline.
- SQLite logical TTL plus purge/clear, not a continuous background deletion
  guarantee or forensic erasure. Operator must remove expired authorized data
  when required or set zero retention. Private local filesystem is trusted;
  digest guards accidental corruption, not a malicious local process.
- Batch 4 may implement deterministic financial normalization and tools using
  this exact boundary and the prior observation contracts. Must independently
  establish source metadata, fiscal period/currency/unit semantics, vintage
  and appropriate lineage before approving any available observations. Live
  captures unverified and not to be treated as facts. No invented missing
  values, pipeline, calculations or source rights. Keep future orchestration
  audit persistence local and ensure grant/cache/attempt state is respected.

Stop at Batch 3.
