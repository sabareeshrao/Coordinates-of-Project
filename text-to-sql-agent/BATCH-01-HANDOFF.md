# Day 04 — Batch 1 handoff (Foundation and Benchmark)

**Status:** foundation implementation and offline/database verification complete; five live baseline runs blocked by missing OpenAI credentials. Only Batch 1 completed. Batch 2 not started. This partial project is not listed in the completed-project catalog.

| Task | Result |
|---|---|
| 1. Inspect original baseline and archived example | Complete; canonical executable baseline, license, both path-changing commits and historical notebook/archival redirects inspected. See project/docs/references.md. |
| 2. Preserve baseline | Complete; five source files and root MIT license preserved byte-for-byte under project/baseline; verified each Git blob. Isolated original dependencies installed; actual legacy import/SQLite URI probe passed with deprecation warnings. |
| 3. Application structure | Complete; dedicated project source, baseline, data provenance, evals, tests, docs, local ignored generated results. Other projects unchanged. |
| 4. Dependency and environment configuration | Complete; Python 3.12, requested dependency stack configured, uv.lock generated (86 resolved packages), locked sync successful, safe .env.example, dependency API import/smoke checks passed; original baseline separate. |
| 5. Official database | Complete; exact official v1.4.5 repository blob retrieved and hashed, independently downloaded by the setup helper, schema inspected and date coverage verified. DB binary stays ignored. |
| 6. Read-only access | Complete; mode=ro independently rejected DDL with SQLITE_READONLY, successful reads and unchanged SHA-256; helper additionally sets query_only. |
| 7. Benchmark | Complete; 30 unique Q01–Q30: 10 single-table, 12 joins/aggregations, five time comparisons, three ambiguity cases; assumptions and ordering policy explicit. |
| 8. Gold execution / baseline | 27/27 gold queries executed and re-executed; 3/3 clarification expectations authored and reviewed (not model-graded). Five baseline IDs prepared and runner checked, but no API key means 0/5 live trials. No invented model results. |

## Source provenance and exact environment

- Original baseline: ashishpatel26/500-AI-Agents-Projects, agents/04-sql-query-agent, pin 7de56703e59528ae076a0d2ce73a4beb9d654792; initial commit 14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36. Original license included.
- Historical LangGraph notebook: langchain-ai/langgraph, docs/docs/tutorials/sql-agent.ipynb, revision 8118e905432748f0cfd85d2d3df0aa3dfcb74a17; referenced only. Archived pointer revision fbcb8a911b626b4373fd4aff9624124e9532987f.
- Chinook v1.4.5, commit 4a944a942426e1f3263fe539155fb7ef92b04b4a; blob b559c7394abe5dedc1944483de9d715a7fcaa2e8; SHA-256 bdf635be69850bd3be09c9a2dbeef7ddfb80036bd3ef3381383cd03b61e4a61a, 11 tables, 412 invoices, invoice timestamps 2009-01-01 through 2013-12-22.
- Verified locally on Python 3.12.16 + uv 0.13.15 + SQLite 3.55.0. Enhanced packages installed from uv.lock: langgraph 1.3.4, langchain 1.7.0, langchain-openai 1.8.10, sqlglot 30.40.0, pandas 3.1.2, matplotlib 3.11.2, fastapi 0.168.1, uvicorn 0.58.0, streamlit 1.68.0, python-dotenv 1.2.4, PyYAML 6.0.5, pytest 9.2.0. Installation and smoke tests only; provider/model behavior untested.

## Changed files

- Configuration: project/pyproject.toml, uv.lock, .python-version, .env.example, .gitignore, baseline-resolved.txt.
- Provenance/verified setup: project/data/source.json, CHINOOK-LICENSE.md, SOURCES.md, verified_snapshot.json, baseline-provenance.json.
- Preserved original: project/baseline/.env.example, README.md, agent.py, metadata.yaml, requirements.txt, LICENSE.
- Foundation implementation: project/db.py, download.py, verify_baseline.py, run_gold.py, baseline_run.py.
- Benchmark: project/evals/sql_eval.jsonl, gold_results.json.
- Tests: project/tests/test_foundation.py.
- Documentation: project/README.md, project/docs/references.md, project/results.md, this handoff.

The official DB, local environments, raw provider logs and generated local working files are not tracked. The small gold and verified schema JSON files are actual recorded outputs for reproducibility, not source coordinates; final IDE coverage/exclusion audit belongs to Batch 6.

## Actual verification

From project/:

```text
uv lock: Resolved 86 packages
uv sync --locked --group dev: exit 0
uv lock --check --offline: exit 0
python download.py --verify-only: integrity ok, foreign-key check ok
independent python download.py --db /tmp/day04-verified-download/chinook.db: exit 0
python verify_baseline.py: six exact Git blob matches
uv run --locked python run_gold.py: 27/27 gold queries executed; 3/3 cases expect clarification
uv run --locked python run_gold.py --check: same
uv run --locked pytest -q: 14 passed
uv run --locked python baseline_run.py --run: Baseline blocked: 0/5 live attempts. OPENAI_API_KEY is not set in the process environment; no model called.
```

Gold Q23 independently checked using Python Decimal aggregation; Q11/Q15 country/media sums independently reconcile against line-item cents. Gold queries are authored development references; they are neither independent human-reviewed gold annotations nor a measured AI accuracy score. The three ambiguity cases have no SQL and need model behavior testing later.

## Next batch prerequisites and boundaries

Use db.py and the pinned DB as the verified foundation for Batch 2 schema linking and glossary. Respect the planned analytics-only table/column policy: do not expose contact fields or sensitive sample values to the enhanced prompt. Use stable Q01–Q30 as evaluation IDs. The latest data date and relative periods must come from InvoiceDate, not system time. No graph, glossary implementation, model generation, SQL policy validator, timeout/executor, API/UI, security benchmarks, IDE or release has been implemented yet. Build those only in their respective batches.

To resume the five baseline live trials, privately set OPENAI_API_KEY in the shell, recreate the isolated environment from original baseline requirements and opt in via baseline_run.py --run. Do not expose private credentials or modify upstream source. Full execution-accuracy comparison needs actual executed SQL evidence, not the baseline's CLI prose. No catalog entry, CI workflow or GitHub Pages deployment intentionally added by this batch.
