# Day 07 — Batch 1 of 15: Original Baselines, Rights and Reproducible Environment

**Scope:** Project 6 / 20 as requested. Foundation and offline verification complete; actual live baseline trials Pending. No Batch 2 schema/fictional data implementation, agents, reports, simulation, IDE assets, deployment or catalog listing.

## Seven-task reconciliation

| Task | Result |
| --- | --- |
| 1. Upstream inspection | Complete: original clone pinned, five tracked agent files and path history reviewed. Three actual archived LangGraph pointers and full historical notebooks fetched; license, history milestones and current path failures documented. Current Agno source/Apache-2.0 license verified; not executed. NOTES.md compares the actual mechanisms and planned architecture. |
| 2. Preserve unchanged baseline | Complete: 5 agent files + MIT license, 6 Git SHA-1 and SHA-256 matches; isolated original requirements with derived hashed resolution, CLI help/import and formatter smoke verified. No source modifications. Original asks for verdicts/target/forward metrics; kept separate from the enhanced and future plain ReAct agents. |
| 3. Data policy | Documented, conservative default: fictional-only public data; provider and news/exchange rights are not automatically granted. yfinance legal note, partial Yahoo search result, Tavily contractual/help guidance, publisher and exchange sources reviewed. Full applicable Yahoo terms direct retrieval blocked; actual source-specific permissions and explicit authorization remain Pending. No provider data fetched/published. |
| 4. Locked enhanced environment | Complete: Python 3.12, uv.lock 96 packages; 93 installed distributions with dev group, requested dependencies plus ReportLab and pypdf for later local PDF validation, narrow JSON cache selected not implemented. Empty environment template, offline config, ignore rules, setup fixture/eval directories and tests. |
| 5. Dependency/license inventory | Complete for installed distributions: 93 enhanced and 59 baseline package/version records with metadata and notice hashes, interpreter/platform, lock hashes and reproducible commands; package metadata not legal clearance. Original MIT notice preserved. Reference-only archives and Agno not added as dependencies. |
| 6. Verification and original trials | Actual two isolated environment installations and compatibility checks passed, all 19 local tests passed; original --help and local formatter passed. Pending 0/2 live baseline trials, OPENAI_API_KEY absent; source-data permission and explicit live authorization not established (Tavily key also absent, not a baseline prerequisite). No live data, models, metrics or token/cost measurements. |
| 7. Initial README/checklist | Complete: planned architecture, reproduction commands, data boundaries, comparison distinction and Pending items. No enhanced report or claim of implemented agent. |

## Source and revision evidence

- Started from repository commit 4284967dd35c68ae9deb701839ba441f25dd8a70 (parallel Day 06 Batch 2). Before commit, fast-forwarded to 5a82b74b3e0bb41cf94aa608d33d425747666ebd (Day 06 Batch 3); verified no changes to equity-research-agent/, AGENTS.md or catalog.md between those starting bases. Only the new equity-research-agent Batch 1 files are staged. User's existing catalog remains 5/20. No changes to Day 06 or other projects.
- Read full current AGENTS.md (Git blob a3f2eb969d30289ec08f05b50c1aef59f067cc67), catalog.md (31cd57cbd983eea5482a7276bcf42a8b289c0d8c), prior Day 04 Batch 5 and Day 05 Batch 1 handoffs, reference folder layouts and environment conventions. Source pinning, independent verification and replay boundaries will apply in Batches 13–15; no source blocks/replay invented in Batch 1.
- Original [upstream pin](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/11-stock-research-agent): e48f78ccf182746d4f01e2093fe2ccd884269656. Initial and review commits 14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36 and 7de56703e59528ae076a0d2ce73a4beb9d654792. Full path-filtered agent history inspected; exact baseline-provenance.json.
- Archived notebook pointer revision fbcb8a911b626b4373fd4aff9624124e9532987f, historical full notebooks 23961cff61a42b52525f3b20b4094d8d2fba1744 (MIT). Contemporary docs paths returned 404; historical paths verified. Agno pin 913d32f069ad1f7762e12e010662a1cb4a6b2aa8, cookbook/10_reasoning/agents/finance_agent.py (Apache-2.0). Detailed [actual reference evidence](project/docs/references.md), [reference inventory](project/docs/reference-inventory.json), [planning notes](project/NOTES.md).
- Exact lock SHA-256: enhanced uv.lock cc42efd8ce658199f75eb75b9c7fdc1c775dc634a6982a887488fca48af51964; original derived baseline-resolved.txt d6101ef76fe646a412f4abc6b230ba6762b223cac66a29005a7d04bb3d54462d. Manifest baseline-provenance.json c9025cd2ba3b55b824e6ea8fd32ea849adf1068c0c61d8e0822e157876a1541a, reference-inventory.json 0b201c7f239951df71fc4928d3dda064ec7ebfb80d5d7211f14418cd28ee474e. The actual Batch 1 commit containing this handoff is the authoritative authored revision (not a fabricated self-referential SHA).

## Changed files (all new)

- project/.env.example, .gitignore, .python-version, pyproject.toml, uv.lock, config/defaults.toml.
- project/baseline/{.env.example, LICENSE, README.md, agent.py, metadata.yaml, requirements.txt} unchanged from upstream paths; project/baseline-provenance.json, baseline-resolved.txt, verify_baseline.py.
- project/docs/{baseline-installed.json, enhanced-installed.json, environment.md, data-policy.md, references.md, reference-inventory.json}; project/tools/environment_inventory.py.
- project/README.md, NOTES.md, results.md, tests/test_setup.py, fixtures/README.md, evals/README.md, evals/batch1-live-status.json, evals/batch1-test-summary.json.
- This handoff. The existing batch prompt Markdown file is unchanged. No environments, real data, source outputs, credentials or generated reports staged.

## Actual commands and test output

Run from project/ on Python 3.12.16 / uv 0.13.15. Observed install:
    uv lock --native-tls                           # Resolved 96 packages in 13.67s
    uv sync --native-tls --locked --group dev      # exit 0
    uv venv --python 3.12 baseline/.venv           # exit 0
    uv pip compile --native-tls --python baseline/.venv/bin/python --generate-hashes baseline/requirements.txt -o baseline-resolved.txt
    uv pip sync --native-tls --python baseline/.venv/bin/python --require-hashes baseline-resolved.txt
    # Resolved 59 packages in 10ms; original environment exit 0
    uv lock --check --offline                      # Resolved 96 packages in 1ms
    uv pip check --python .venv/bin/python          # Checked 93 packages, All installed packages are compatible
    uv pip check --python baseline/.venv/bin/python # Checked 59 packages, All installed packages are compatible
    (cd baseline && .venv/bin/python agent.py --help)
    # usage: agent.py [-h] --ticker TICKER
    .venv/bin/python verify_baseline.py             # Verified 6 unchanged original source/license blobs
    uv run --locked --offline pytest -q
    # ...................                                                      [100%]
    # 19 passed in 2.48s

Original isolated import, HAS_YFINANCE and two local formatter assertions passed. No stock retrieval, LLM invocation or paid provider request. Tests are imports, local API-shape checks, trivial local echo graph, in-memory PDF library smoke and source/default checks. No financial/schema/application coverage or actual report claimed. A final staged-candidate run produced 19 passed in 3.04s with no failures/errors/skips; [machine-readable results](project/evals/batch1-test-summary.json). The original README's Markdown line-break spaces are unchanged; whitespace check passed for all new authored files. See [results](project/results.md) and both dependency inventories for actual settings and observation scope.

## Batch 2 prerequisites and next boundary

Read this handoff, NOTES.md, data-policy.md, references.md, config/defaults.toml and the actual locked app. Reproduce hash/lock smoke. Implement typed data/state schemas and versioned genuinely fictional fixtures only in Batch 2; no actual data request, data normalization/gate/cache, graph, financial calculator, report, evaluation or IDE work yet. Unconfirmed contracts/permissions must remain unknown/blocked. Live original 0/2 pending until actual source rights including onward LLM transmission, explicit authorization and authorized API credentials; original verdicts must not appear in the public enhanced scope. Source licenses do not authorize data reuse; no clinical/financial/legal compliance or architecture superiority claims inferred. Stop after this Batch 1 commit.
