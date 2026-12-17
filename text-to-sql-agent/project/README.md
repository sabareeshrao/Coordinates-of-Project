# Text-to-SQL Analytics Agent with Guardrails — Project 4 / 20

**Batch 5 of 7 (evaluation and security testing).** The guarded API/UI and evaluation infrastructure are implemented and locally verified. Live scoring remains Pending: no configured provider key. The concurrent interim Batch 4 source replay is available separately; final Code Coordinate IDE integration and publication remain pending.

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

Copy .env.example to .env locally to configure the API and optional live provider calls; keep real credentials private. No external credentials are needed for setup or deterministic tests.

- [Data provenance and setup](data/SOURCES.md) and [verified schema snapshot](data/verified_snapshot.json).
- [30-case benchmark](evals/sql_eval.jsonl) and [executed gold rows](evals/gold_results.json).
- [References and upstream history](docs/references.md).
- [Measured foundation results and pending live evaluations](results.md).
- [Batch 1 handoff](../BATCH-01-HANDOFF.md), [Batch 2 handoff](../BATCH-02-HANDOFF.md), [Batch 3 handoff](../BATCH-03-HANDOFF.md), [Batch 4 handoff](../BATCH-04-HANDOFF.md), [Batch 5 handoff](../BATCH-05-HANDOFF.md).
- [API, UI and presentation usage](docs/application.md).
- [Schema and privacy policy](docs/schema-policy.md), [SQL execution policy](docs/guardrails.md) and [business glossary](glossary.yaml).

### Benchmark semantics

Exactly ten single-table queries, twelve join/aggregation questions, five time comparisons and three ambiguity cases. Every executable case has gold SQL, explicit assumptions and an ordered/unordered flag; ambiguous cases have no gold SQL and an expected clarifying response. The 27 gold queries were executed on the exact verified database; results are reference answers, not model accuracy. All cases are development questions, not an independently held-out test set.

Revenue means SUM(InvoiceLine.UnitPrice × InvoiceLine.Quantity). Customer country means Customer.Country rather than billing country. Active customer means at least one invoice during the preceding twelve months, excluding the start boundary and including the as-of date; relative dates derive from Invoice.InvoiceDate. The 15-term business glossary is implemented in Batch 2. Money displays are rounded to cents, with deterministic tie-breakers for ranked cases.

### Structured SQL drafting (Batch 2)

The LangGraph path is prepare → select → context → generate → END. It validates table selections against the approved catalog, connects missing join tables with actual foreign keys, and retrieves only matched glossary definitions. The SQL output is a **draft**, not validated SQL. A clarification has no SQL. This historical draft-only diagnostic still never executes a generated candidate. Use the separate guarded graph below to execute validated SQL.

```sh
uv run --locked pytest -q
# List the original ten easy probe questions without calling a provider.
uv run --locked python evaluate_drafts.py
# With a privately configured OPENAI_API_KEY, explicitly opt in:
uv run --locked python draft_run.py "How many invoices were recorded?" --run
uv run --locked python evaluate_drafts.py --run
```

The last two commands transmit the question and approved synthetic Chinook context to OpenAI; use only this public sample. Tracing is disabled. The probe stores a local ignored report with draft/clarification/error counts and a parse-only diagnostic, not execution accuracy. No credential was available in this environment, so the live probe remains unrun.

### Guarded SQL agent (Batch 3)

The new workflow is prepare → select → context → generate → validate → execute, with conditional clarification, policy block, bounded correction, failure and completion routes. Only validated SQL may execute; the execution boundary independently checks the exact query again. The maximum is three total generation attempts, 200 returned rows and approximately five seconds of SQLite execution per attempt. This is not a general-purpose SQL sandbox; see the supported grammar and limitations in [guardrails.md](docs/guardrails.md).

```sh
uv run --locked pytest -q
# With credentials privately configured, explicitly opt in:
uv run --locked python agent_run.py "How many tracks are in the catalog?" --run
# Real-provider correction of a deliberately seeded misspelled column:
uv run --locked python correction_probe.py --run
```

The guarded CLI returns structured status, a redacted diagnostic SQL attempt, safe trace codes and bounded results; it does not expose rejected SQL, samples or raw model reasoning. Internally the completed state contains the validated SQL. A redacted diagnostic is not an executable query. The correction probe is currently blocked by absent credentials. Deterministic regression tests use fakes for generation and the real verified database for execution.

### Run the application (Batch 4)

From `text-to-sql-agent/project/`, after the verified database setup:

1. Copy `.env.example` to `.env` and set a private, randomly generated `ANALYTICS_API_KEY`. Set `OPENAI_API_KEY` privately to enable real SQL generation. Leave unconfigured to run only tests or deterministic clarification.
2. Start the authenticated API:

```sh
uv run --locked uvicorn api:app --host 127.0.0.1 --port 8000
```

3. In a separate terminal, start the Streamlit UI:

```sh
uv run --locked streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501
```

Open http://127.0.0.1:8501 in your local browser. Enter the configured analytics API key in its password field, then submit a natural-language question. API documentation is at http://127.0.0.1:8000/docs; GET /health is public and POST /query requires the X-API-Key header. See [application.md](docs/application.md) for the typed response, limits, usage and verification details.

**Offline demonstration:** the exact requested time-comparison question uses a scripted model double (authored gold SQL), actual validator/executor, actual result table/chart and authenticated API. To reproduce without OpenAI:

```sh
uv run --locked pytest -q tests/test_presentation_api.py
```

The prior year's comparison is against recorded data, not current wall-clock time or an extrapolated full year. The local application is **not** the Code Coordinate IDE/GitHub Pages simulation, which remains scheduled for Batch 6.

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

The original CLI prints an answer, not the actual executed SQL/result sets. Batch 5 supplies a separate guarded instrumentation harness for actual SQL tool result-set comparison; do not score answer prose as SQL. Results go to ignored local results/ to avoid publishing raw provider outputs. The five live runs are pending due to absent OPENAI_API_KEY.

### Security boundary in this batch

The official database is byte-verified and opened using SQLite URI mode=ro; the helper adds query_only. The Batch 3 executor also installs a deny-by-default SQLite authorizer, checks actual table/column identities and functions, caps result rows and size, and installs a monotonic progress-handler deadline. SQLGlot inspects all AST nodes, resolves scopes and validates the rewritten SQL; SQLite compiles both original and rewritten statements before execution. Read-only connection permissions are the primary write guardrail. Prompt instructions and JSON schemas do not confer execution authorization. The local API and UI now use this exact guarded graph; access requires an operator-configured key. No publicly hosted API or Streamlit UI has been deployed. The separately published interim Code Coordinate IDE is a pinned Batch 4 source replay, not a live agent; see [PREVIEW.md](../PREVIEW.md).

### Evaluation and security testing (Batch 5)

Run the offline benchmark and attack log against the verified snapshot:

```sh
uv run --locked python evaluate_benchmark.py
uv run --locked python security_eval.py
uv run --locked python evaluate_baseline.py
uv run --locked pytest -q
```

See [evaluation protocol](docs/evaluation.md) for explicit live opt-in, scoring semantics, baseline isolation and evidence. [Results](results.md) distinguishes measured local integration and security evidence from pending live model metrics. The scripted scores use known gold SQL and are not AI accuracy.
