# Text-to-SQL Analytics Agent with Guardrails — Project 4 / 20

**Batch 1 of 7 (foundation and benchmark).** The guardrailed LangGraph agent, live evaluations, API, UI and Code Coordinate IDE are not built yet.

This project will answer music-store analytics questions using the official Chinook SQLite database, an explicit semantic layer, deterministic validation, read-only execution, bounded correction and grounded results. The original LangChain SQL agent is preserved in baseline/ for a separate comparative benchmark.

## Reproduce the verified foundation

Python 3.12 and uv are required. From this directory:

```sh
uv sync --locked --group dev
uv run --locked python download.py
uv run --locked python verify_baseline.py
uv run --locked python run_gold.py --check
uv run --locked pytest -q
```

Copy .env.example to .env when the later provider/API configuration is needed; keep the real credentials private. This batch does not require external model credentials for its acceptance tests. The .env example documents intended later settings, not an implemented API service.

- [Data provenance and setup](data/SOURCES.md) and [verified schema snapshot](data/verified_snapshot.json).
- [30-case benchmark](evals/sql_eval.jsonl) and [executed gold rows](evals/gold_results.json).
- [References and upstream history](docs/references.md).
- [Measured foundation results and pending live evaluations](results.md).
- [Batch handoff](../BATCH-01-HANDOFF.md).

### Benchmark semantics

Exactly ten single-table queries, twelve join/aggregation questions, five time comparisons and three ambiguity cases. Every executable case has gold SQL, explicit assumptions and an ordered/unordered flag; ambiguous cases have no gold SQL and an expected clarifying response. The 27 gold queries were executed on the exact verified database; results are reference answers, not model accuracy. All cases are development questions, not an independently held-out test set.

Revenue means SUM(InvoiceLine.UnitPrice × InvoiceLine.Quantity). Customer country means Customer.Country rather than billing country. Active customer means at least one invoice during the preceding twelve months, excluding the start boundary and including the as-of date; relative dates derive from Invoice.InvoiceDate. The complete business glossary is a Batch 2 task. Money displays are rounded to cents, with deterministic tie-breakers for ranked cases.

### Original baseline (opt-in, isolated from LangChain v1)

The baseline uses its own LangChain 0.3 pins. Verify the preserved source before execution. Pin and run against the same Chinook database, never the baseline's built-in demo database. No write mode.

```sh
uv venv --python 3.12 baseline/.venv
uv pip install --python baseline/.venv/bin/python -r baseline/requirements.txt
uv run --locked python baseline_run.py
# Set OPENAI_API_KEY privately in your shell only when ready to make real provider calls.
uv run --locked python baseline_run.py --python baseline/.venv/bin/python --run
```

On Windows use baseline/.venv/Scripts/python.exe. baseline-resolved.txt records the observed installed versions in the isolated Batch 1 environment (a freeze for reproducibility evidence, not a cross-platform lock). The original baseline requirements and source were not edited. The initial five cases are Q01, Q03, Q12, Q23 and Q28, representing single-table, aggregation, joins, time comparison and ambiguity. Actual external provider calls may transmit public synthetic database schema/sample information; use only this sample and run explicitly with consent. Tracing is disabled by the probe.

The original CLI prints an answer, not the actual executed SQL/result sets. A separate instrumentation harness is required in Batch 5 for meaningful execution-accuracy comparison; do not score answer prose as SQL. Results go to ignored local results/ to avoid publishing raw provider outputs. The five live runs are pending due to absent OPENAI_API_KEY.

### Security boundary in this batch

The official database is byte-verified and opened using SQLite URI mode=ro; the helper adds query_only. A DDL write probe fails with SQLITE_READONLY and leaves the source digest unchanged. These are foundational read-only checks, not complete SQL or data-access guardrails. The enhanced AST validator, schema/column policy, timeout and correction loop belong to Batch 3. Only authored gold SQL runs in Batch 1; no public service or arbitrary model-generated SQL path has been added.
