# Text-to-SQL Analytics Agent with Guardrails — Project 4 / 20

**Batch 2 of 7 (schema linking and SQL drafting).** The foundation and draft graph are implemented; SQL validation, execution, correction, live scoring, API, UI and Code Coordinate IDE are not built yet.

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

Copy .env.example to .env only when configuring the live draft probe; keep real credentials private. No external credentials are needed for setup or offline tests. API-related configuration is reserved for later batches.

- [Data provenance and setup](data/SOURCES.md) and [verified schema snapshot](data/verified_snapshot.json).
- [30-case benchmark](evals/sql_eval.jsonl) and [executed gold rows](evals/gold_results.json).
- [References and upstream history](docs/references.md).
- [Measured foundation results and pending live evaluations](results.md).
- [Batch 1 handoff](../BATCH-01-HANDOFF.md) and [Batch 2 handoff](../BATCH-02-HANDOFF.md).
- [Schema and privacy policy](docs/schema-policy.md) and [business glossary](glossary.yaml).

### Benchmark semantics

Exactly ten single-table queries, twelve join/aggregation questions, five time comparisons and three ambiguity cases. Every executable case has gold SQL, explicit assumptions and an ordered/unordered flag; ambiguous cases have no gold SQL and an expected clarifying response. The 27 gold queries were executed on the exact verified database; results are reference answers, not model accuracy. All cases are development questions, not an independently held-out test set.

Revenue means SUM(InvoiceLine.UnitPrice × InvoiceLine.Quantity). Customer country means Customer.Country rather than billing country. Active customer means at least one invoice during the preceding twelve months, excluding the start boundary and including the as-of date; relative dates derive from Invoice.InvoiceDate. The 15-term business glossary is implemented in Batch 2. Money displays are rounded to cents, with deterministic tie-breakers for ranked cases.

### Structured SQL drafting (Batch 2)

The LangGraph path is prepare → select → context → generate → END. It validates table selections against the approved catalog, connects missing join tables with actual foreign keys, and retrieves only matched glossary definitions. The SQL output is a **draft**, not validated SQL. A clarification has no SQL. No generated candidate is executed in this batch.

```sh
uv run --locked pytest -q
# List the original ten easy probe questions without calling a provider.
uv run --locked python evaluate_drafts.py
# With a privately configured OPENAI_API_KEY, explicitly opt in:
uv run --locked python draft_run.py "How many invoices were recorded?" --run
uv run --locked python evaluate_drafts.py --run
```

The last two commands transmit the question and approved synthetic Chinook context to OpenAI; use only this public sample. Tracing is disabled. The probe stores a local ignored report with draft/clarification/error counts and a parse-only diagnostic, not execution accuracy. No credential was available in this environment, so the live probe remains unrun.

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

The official database is byte-verified and opened using SQLite URI mode=ro; the helper adds query_only. A DDL write probe fails with SQLITE_READONLY and leaves the source digest unchanged. These are foundational read-only checks, not complete SQL or data-access guardrails. The prompt-level table/column allowlist is implemented in Batch 2, but security enforcement of generated SQL (AST validator, execution policy, timeout and correction) belongs to Batch 3. Only fixed metadata/sample queries and authored gold SQL reach the database in the enhanced application so far. No public service or arbitrary model-generated SQL execution path has been added.
