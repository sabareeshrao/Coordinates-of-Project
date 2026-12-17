# Plan-and-Execute Equity Research Analyst — Day 07

Project 6 / 20 in Coordinates-of-Project, using the supplied source plan's Day 07 label. Educational, evidence-grounded architecture demonstration — not investment advice. Batches 1–2 establish upstream references, original source integrity, data rights policy, locked environment, typed contracts and the fictional benchmark. **Not a working research agent yet.**

## Planned runtime architecture (not implemented in Batches 1–2)

    Fictional ticker / separately authorized data identity
      -> structured planner -> bounded executor + allowed tools
      -> validated observations + provenance registry -> replanner
      -> finish or another bounded step
      -> deterministic numeric bindings + evidence verifier
      -> accessible charts, Markdown/PDF and local Streamlit review

A separate plain ReAct loop will use the same tool layer, matched evidence, budgets and downstream report contract for comparison. The historical stock-research agent in baseline/ is unchanged and separate from both new architectures. It prompts for a verdict; that behavior is not allowed in the enhanced application.

Read [planning pattern notes](NOTES.md), [verified upstream references](docs/references.md), [data policy](docs/data-policy.md), [environment and dependencies](docs/environment.md), [setup results](results.md) and the [Batch 1](../BATCH-01-HANDOFF.md) and [Batch 2](../BATCH-02-HANDOFF.md) handoffs.

## Reproducible local setup

Python 3.12, uv. From this directory:
    uv sync --locked --group dev
    uv lock --check --offline
    uv run --locked --offline pytest -q
    uv run --locked --offline python verify_baseline.py
    uv run --locked --offline python tools/schema_manifest.py
    uv run --locked --offline python fixtures/generate_fixtures.py --check
    uv run --locked --offline python fixtures/check_expected.py

No key needed. No market, news or model requests. See environment.md for isolated baseline instructions. Batch 1 uses only configuration defaults and local library/import tests; Batch 2 defines strict [data/state contracts](docs/contracts.md) and the [fictional dataset](fixtures/README.md); later batches implement gates, tools, graph, report and UI. Do not invoke a nonexistent Streamlit app or claim a Pages deployment.

Default public mode is fictional-only. config/defaults.toml and .env.example record offline/no-live defaults. They are not yet an authorization enforcement implementation. Do not enable provider usage without independent source-rights review, explicit provider access authorization and implemented guards. Keep local raw data, private results and secrets out of Git. No public hosted financial service, trading, forward estimates, target prices or buy/sell recommendations.

## Reproducibility checklist

- [x] Verified baseline URL, exact pin, license and complete tracked agent file inventory.
- [x] Preserved original source/notice and independent hash manifest; isolated dependency resolution.
- [x] Verified archive redirect targets and current Agno example by exact revision; optional examples not installed.
- [x] Documented data source restrictions and unresolved actual-provider permissions.
- [x] Locked and installed enhanced environment and separately locked historical environment.
- [x] Offline import/API/graph/PDF setup smoke and baseline source/help/local helper checks.
- [ ] Actual original two-ticker run (Pending, not authorized; no provider credentials or source rights available).
- [x] Data/state contracts, versioned fictional fixture generator, schema/dataset manifests, independent expected-answer checks (Batch 2).
- [ ] Provider adapter/cache, finance tools, planning/comparator, report/UI, evaluation and Code Coordinate IDE (later batches).

No completed-project catalog entry or deployment until verified final release.
