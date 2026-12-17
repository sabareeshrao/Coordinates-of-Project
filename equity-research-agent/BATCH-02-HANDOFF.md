# Day 07 — Batch 2 of 15: Data Contracts, State Schemas and Fictional Dataset

**Scope:** Project 6 / 20. Batch 2 offline implementation complete. No provider
adapter/cache, financial calculation engine, graph/agent execution, report
renderer, UI, IDE/replay, release or completed-project catalog changes.

## Seven-task reconciliation

| Task | Evidence / status |
| --- | --- |
| 1. Data contracts | Complete: strict typed Pydantic securities, sources, raw payloads, provenance, fiscal/point/window basis, quantities, observations, business/news evidence, corporate actions, lineage/calculations and approved evidence. UTC/currency/scale/price conventions and missing status enforced. |
| 2. Agent-state and report schemas | Complete: run manifest, budget/usage, tool request/result, ordered plan/step/result, adaptive decision, research state, separate qualitative model claim, exact figure reference and eight typed report sections with explicit unavailable reason. Runtime enforcement is later scope. |
| 3. Fictional corpus | Complete: five primary issuers, three peers per scenario using six reusable compatible fictional peers, two benchmarks, ten five-period histories and one three-period history, declared fixed cutoff and difficult cases. No market source or real article. |
| 4. Numeric/metadata validation | Complete: finite signed Decimal strings, unit/currency/scale and date checks, status/quantity coherence, duplicate identities, verified raw scalar and text pointers, cross-record unit/period/lineage validation, round trips. Unsupported values stay null or raw-only. |
| 5. Provider-neutral source/measurement boundaries | Complete at contract level: source artifact, observed fact, capture/provenance event, run/tool-call, calculation and model claim are distinct. Numeric evidence must bind to available raw/calculated records; no model judgment can replace a measured quantity. Adapters must establish actual source authorization and metadata meaning. |
| 6. Reproducibility / expected answers | Complete: generated source, scenario and normalized evidence bundles hashed in versioned manifest; two fresh runs byte-identical. Independent literal 20-answer benchmark and check script, not production calculation code. |
| 7. Tests and evolution | Complete: 95 full-suite passes (19 existing + 76 new), 31 public wire schema fingerprints, positive/negative contracts, bad references, malformed data, unavailable states, mismatch and duplicate tests, all calculation operation contexts, adaptive replacement and report checks. Schema evolution and known limits documented. |

## Repository, input revisions and source integrity

- Actual Batch 1 published revision read/verified:
  `83a764d073f29b21c94de26e2f6c79819ec885b7`. Current AGENTS.md verified
  unchanged (blob `a3f2eb969d30289ec08f05b50c1aef59f067cc67`) and catalog.md
  unchanged (blob `31cd57cbd983eea5482a7276bcf42a8b289c0d8c`).
- Main advanced independently to `3d249a1d9a0ae9d54e550f7278909738fe7676ba`;
  checked the diff for equity-research-agent/, AGENTS.md and catalog.md was empty
  before fast-forwarding. No unrelated files edited. The GitHub commit containing
  this handoff is the authored Batch 2 revision.
- Original upstream and planning references remain exactly as pinned in
  [Batch 1 handoff](BATCH-01-HANDOFF.md); all six original file hashes verified.
  Original source, license, dependency locks, environment template and data
  policy unchanged. Enhanced uv.lock SHA-256
  `cc42efd8ce658199f75eb75b9c7fdc1c775dc634a6982a887488fca48af51964`.
  No dependency change; Python 3.12.16, uv 0.13.15.

## Changed files

Added under project/:
- `data_contracts.py`, `research_state.py`
- `docs/contracts.md`, `docs/schema-manifest.json`, `tools/schema_manifest.py`
- `fixtures/generate_fixtures.py`, `fixtures/check_expected.py`,
  `fixtures/expected_results.json`, `fixtures/manifest.json`
- `tests/test_contracts.py`, `evals/batch2-test-summary.json`

Updated under project/: `README.md`, `fixtures/README.md`, `evals/README.md`,
`results.md`. Added this handoff. No generated fixture bytes are tracked:
the tracked generator, expected answers and manifests reproduce them.

## Fixture and schema inventory

Fictional-v1 cutoff `2026-11-30T23:59:59Z`, authored capture time
`2026-12-01T12:00:00Z`. All 13 securities and all news/descriptions are invented
for education. Five primaries, six peers, two benchmarks. There are 422 numeric
observations, 413 available, 4 missing, 2 failed, 1 stale, 1 unsupported,
1 unverified; 41 source records, 41 raw artifacts and 41 provenance events;
11 business descriptions, 9 news records, 2 corporate actions and 435 evidence
records, 0 application calculation outputs. No actual call or provider usage.

| Artifact | SHA-256 |
| --- | --- |
| [Schema manifest](project/docs/schema-manifest.json) | `4c3792194e5b8e852519a47610c8782d5d8e03f954a2af41c405cb491ba21dec` |
| [Fixture manifest](project/fixtures/manifest.json) | `5700a21937d5379ab6ef084758bb5a6ecf000a0a0c8162e4cf89955cbe70f23f` |
| Generated bundle.json | `cb6a9bb41370f2f21de7a6e92f89816767b0a92a42857c4c3739883327eb76ab` |
| Generated raw_responses.json | `077f63de810d6f5139b854a351b7f550cebccf7556d91d6d16a9c230a0e0ef81` |
| Generated scenarios.json | `042567f78c315357dc59e6f9d4830df428a4743633dfb64d506d037cf3759f03` |
| [Expected results](project/fixtures/expected_results.json) | `f705f65a76f15c7d28802afb9dd4d5cea590a6eb7fdad051dfc7550d22482c1d` |

The expected-results file's authoritative exact SHA-256 is recorded in
fixture manifest. The author and checker are the implementing assistant, not an
independent human panel. Data and expected-answer rationale are in
[fixtures README](project/fixtures/README.md); the manifest holds generator
hash, all generated artifact hashes, source provenance and counts.

## Actual command evidence

Commands from project/; no network or provider calls performed:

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
    uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch2-tests.xml
    # ........................................................................ [ 75%]
    # .......................                                                  [100%]
    # 95 passed in 5.73s

Batch 1 alone was rerun before changes: 19 passed in 4.05s.
[Machine-readable final test results](project/evals/batch2-test-summary.json):
95 tests, zero failures/errors/skips, suite time 5.733 seconds.
[Results](project/results.md) distinguishes fixture checks from actual provider
evaluations. No measured accuracy, latency, tokens, finance performance,
production report or real execution trace is claimed.

## Limitations and Batch 3 prerequisites

- [Contracts and policy](project/docs/contracts.md) define the strict 16-currency
  allowlist, supported fiscal durations, amount precision, canonical bytes,
  deterministic identities, as-of/vintage and price-adjustment policy. Unknown
  dates without known basis remain raw/unavailable. Cross-source conflicts and
  unsupported metadata need explicit handling by future adapters.
- Contract validation demonstrates structural integrity; it does not establish
  provider authenticity, metadata semantics, source rights, qualitative
  relevance, numeric arithmetic correctness or legally sufficient permission.
  Later source adapters must attest metadata and point-in-time vintage, and
  later calculator/verifier must independently compute exact figures and verify
  claim relevance. Runtime budget enforcement remains future work.
- Batch 3 may consume DataBundle, SourceRef, RawPayload, ProvenanceRecord,
  Observation and related types with the fixture manifest. Implement default
  fictional-only provider interface, gate source rights, explicit user
  authorization and local credential requirements before real provider access.
  Keep raw/authorized data private; permission to retrieve is distinct from
  permission to retain/redistribute or transmit to a model. Never assign a new
  retrieval date to a cache hit. No current live access.
- Original two-ticker run still Pending (0/2): explicit authorization, applicable
  source rights including model transmission and authorized OpenAI credentials
  unestablished. Tavily/live enhanced providers not implemented or authorized.
  No provider measurements. No new execution/deployment or catalog entry.

Stop at Batch 2.
