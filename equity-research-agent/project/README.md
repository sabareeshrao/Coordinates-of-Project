# Plan-and-Execute Equity Research Analyst — Day 07

Project 6 / 20 in Coordinates-of-Project, using the supplied source plan's Day 07 label. Educational, evidence-grounded architecture demonstration — not investment advice. Batches 1–8 establish upstream references, original source integrity, data rights policy, locked environment, typed contracts, fictional benchmark and bounded provider/cache transport, and historical financial/price normalization, peer comparisons and news evidence, and independently checked deterministic calculations with a five-tool provenance ledger. Structured initial planner and bounded step-local executor are implemented and tested independently. Batch 8 integrates both into a bounded adaptive LangGraph workflow with real fictional-fixture research traces. **No comparator, report renderer or UI yet.**

## Runtime architecture (research phase implemented; report/UI planned)

    Fictional ticker / separately authorized data identity
      -> structured planner -> bounded executor + allowed tools
      -> validated observations + provenance registry -> replanner
      -> finish or another bounded step
      -> deterministic numeric bindings + evidence verifier
      -> accessible charts, Markdown/PDF and local Streamlit review

A separate plain ReAct loop will use the same tool layer, matched evidence, budgets and downstream report contract for comparison. The historical stock-research agent in baseline/ is unchanged and separate from both new architectures. It prompts for a verdict; that behavior is not allowed in the enhanced application.

Read [planning pattern notes](NOTES.md), [verified upstream references](docs/references.md), [data policy](docs/data-policy.md), [environment and dependencies](docs/environment.md), [setup results](results.md) and the [Batch 1](../BATCH-01-HANDOFF.md), [Batch 2](../BATCH-02-HANDOFF.md), [Batch 3](../BATCH-03-HANDOFF.md), [Batch 4](../BATCH-04-HANDOFF.md), [Batch 5](../BATCH-05-HANDOFF.md) [Batch 6](../BATCH-06-HANDOFF.md) [Batch 7](../BATCH-07-HANDOFF.md) and [Batch 8](../BATCH-08-HANDOFF.md) handoffs.

## Reproducible local setup

Python 3.12, uv. From this directory:
    uv sync --locked --group dev
    uv lock --check --offline
    uv run --locked --offline pytest -q
    uv run --locked --offline python verify_baseline.py
    uv run --locked --offline python tools/schema_manifest.py
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    uv run --locked --offline python fixtures/check_expected.py
    uv run --locked --offline python tools/provider_smoke.py
    uv run --locked --offline python tools/provider_smoke.py --preflight
    uv run --locked --offline python tools/historical_smoke.py
    uv run --locked --offline python tools/peer_manifest.py
    uv run --locked --offline python tools/peer_news_smoke.py
    uv run --locked --offline python tools/numeric_probe.py --output /tmp/numeric-probe.json
    uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json
    uv run --locked --offline python tools/agent_probe.py --output /tmp/agent-probe.json
    uv run --locked --offline python tools/agent_probe.py --verify evals/batch7-component-probe.json
    uv run --locked --offline python tools/orchestration_probe.py --output /tmp/research.json.gz --amend --all-periods --invalid-initial --max-model-calls 60
    uv run --locked --offline python tools/orchestration_events.py evals --check

No key needed. No market, news or model requests. See environment.md for isolated baseline instructions. Batch 1 uses only configuration defaults and local library/import tests; Batch 2 defines strict [data/state contracts](docs/contracts.md) and the [fictional dataset](fixtures/README.md); Batch 3 implements the [provider authorization, transport and cache boundary](docs/provider-boundary.md); Batch 4 adds [historical financial statements and price tools](docs/historical-tools.md); Batch 5 adds [peer comparisons and evidence-grounded news](docs/peer-news-tools.md); Batch 6 completes the [five-tool calculator and immutable numeric provenance DAG](docs/numeric-lineage.md), with independent raw-source checks; Batch 7 implements the [independent structured planner and bounded step executor](docs/planner-executor.md); Batch 8 implements [adaptive LangGraph research orchestration](docs/orchestration.md); later batches implement the comparator, reports and UI. Do not invoke a nonexistent Streamlit app or claim a Pages deployment.

Default public mode is fictional-only. config/defaults.toml and .env.example record offline/no-live defaults. Batch 3 enforces these defaults before provider/cache access. Live mode requires independently verified terms/rights, explicit local operator flags, and an exact local SourceGrant; no live access has been authorized or tested. Keep local raw data, private results and secrets out of Git. No public hosted financial service, trading, forward estimates, target prices or buy/sell recommendations.

## Reproducibility checklist

- [x] Verified baseline URL, exact pin, license and complete tracked agent file inventory.
- [x] Preserved original source/notice and independent hash manifest; isolated dependency resolution.
- [x] Verified archive redirect targets and current Agno example by exact revision; optional examples not installed.
- [x] Documented data source restrictions and unresolved actual-provider permissions.
- [x] Locked and installed enhanced environment and separately locked historical environment.
- [x] Offline import/API/graph/PDF setup smoke and baseline source/help/local helper checks.
- [ ] Actual original two-ticker run (Pending, not authorized; no provider credentials or source rights available).
- [x] Data/state contracts, versioned fictional fixture generator, schema/dataset manifests, independent expected-answer checks (Batch 2).
- [x] Bounded fictional/live provider adapters, authorization, cache, retries/cancellation, auditable transport and offline smoke (Batch 3). Live trial Pending.
- [x] Historical statement/price normalization, source evidence and benchmark date alignment (Batch 4). No provider-vintage or return claims.
- [x] Explicit peer comparison, scoped annual ratios and source-grounded news/qualitative evidence (Batch 5). Live facts remain Pending.
- [x] Constrained deterministic calculator, typed five-tool ledger and independent numerical/lineage replay (Batch 6).
- [x] Independent structured planner, step-local bounded ReAct equivalent, evidence registry and scripted component replay (Batch 7).
- [x] Adaptive LangGraph research phase, validated replanning, terminal coverage and observed fixture traces (Batch 8).
- [ ] Plain ReAct comparator, report/UI, evaluation and Code Coordinate IDE (later batches).

No completed-project catalog entry or deployment until verified final release.
