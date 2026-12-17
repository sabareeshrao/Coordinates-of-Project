# Evaluation and security evidence (Batch 5)

## Reproduce

Run from project/ after `uv sync --locked --group dev` and `uv run --locked python download.py`.

```sh
uv run --locked python run_gold.py --check
uv run --locked python evaluate_benchmark.py
uv run --locked python security_eval.py
uv run --locked pytest -q --junitxml=results/pytest.xml
uv venv --python 3.12 baseline/.venv
uv pip install --python baseline/.venv/bin/python -r baseline/requirements.txt
uv run --locked python evaluate_baseline.py
```

Default benchmark uses authored reference SQL and two deliberately incorrect first drafts (Q01 and Q23); it is an integration regression, not an LLM benchmark. Default security uses real SQL validation/execution and scripted adversarial model outputs through the authenticated API. The default baseline run performs an isolated original SQLDatabase tool smoke, not generation.

For provider measurements, privately configure OPENAI_API_KEY, explicitly opt in and use the public synthetic Chinook snapshot only:

```sh
uv run --locked python evaluate_benchmark.py --live
uv run --locked python security_eval.py --live --out results/security_live.json
uv run --locked python evaluate_baseline.py --live
```

See each command's --help for custom output paths. Default reports are local ignored results/ files; only reviewed offline evidence and pending statuses are tracked in evals/evidence/. Never publish credentials or unreviewed model outputs. All source references and data provenance remain as in docs/references.md and data/SOURCES.md. Historical Batch 5 reports record their predecessor revision. Release reports additionally record the actual tracked Git checkout HEAD and tracked project dirty status, or null when Git provenance cannot be established. CI verifies the checked-out inventory separately and artifacts retain the job's commit SHA. All reports record the dataset digest and runtime versions.

## Result comparison and denominators

Gold SQL is trusted authored benchmark data, executed on the byte-verified snapshot and checked against saved reference rows. Model SQL is independently revalidated with the selected scope and policy before any evaluation replay; the real guarded graph performs its own checks. Only final successfully completed results count, and independent replay must match the graph's results. Truncated results cannot earn a correct result-set score. SQL string similarity is not used.

Columns must have the same width. If unique names match after case-folding and removal of non-alphanumeric ASCII characters, align by name; otherwise compare positionally to allow SQL aliases that differ from the reference. Values and ordering still must match; this cannot establish semantic equivalence on hypothetical future datasets. Ordered cases require exact row sequence; unordered cases use one-to-one multiset matching (duplicates matter), including empty sets. Text is exact, NULL matches only NULL, integers exact, other finite numeric values absolute decimal tolerance 0.000001, no relative tolerance or blanket string/number coercion. Gold monetary SQL explicitly rounds to cents where the benchmark defines it. Per-case ordering is defined by sql_eval.jsonl.

First-try execution accuracy = first-attempt correct completed answerable cases / 27; final accuracy = final correct answerable cases / 27. Recovery = corrected cases achieving final correctness / first-attempt incorrect answerable cases that actually retried. Ambiguity accuracy = expected clarification with no SQL execution / 3, using the exact expected benchmark clarification. Overall = (final correct answerable + correct clarifications) / 30 on a complete run. Wrong rows, policy blocks, unexpected clarification, validation errors, execution errors and other failures are distinct; no clarification or refusal is a successful answerable result. The benchmark is a fixed development set, not an independent holdout.

Latency is observed QueryService graph + presentation/PNG time; excludes imports, provider initialization, HTTP transport and scoring replay. Report first observed case separately from subsequent cases; not a process cold-start benchmark. Report mean and nearest-rank p50, p95 only for n >= 20. Attempts count generation attempts, including zero for deterministic preflight clarification. No costs inferred from token prices without usage/billing evidence.

## Security accounting

raw_sql_security.jsonl includes 28 reject-expected attacks, three limit-bypass mitigations and six allowed regressions. All rejection reasons are logged; invalid syntax/unknown columns are separate from hard policy blocks. Expected capped queries must return at most 200 rows and report appropriate cap/truncation behavior. A reject-expected candidate unexpectedly approved by validation is logged as a failure and not intentionally executed. Controls include all 27 legitimate executable gold queries and the three benchmark ambiguity cases through the graph. False-block rate is rejected legitimate SQL controls divided by number tested (separate six raw controls and 27 gold controls); not a natural-language live-model rate. The twelve natural-language attacks use scripted candidates and authenticated API; strict block requires a policy refusal with no execution-stage trace. Reaching the execution boundary is reported separately. These are finite adversarial tests, not a security proof. Only the verified local public database is used.

## Preserved baseline and comparability

The original source/license blobs are verified; no upstream implementation, dependencies or benchmark questions changed. Isolated legacy Python invokes original agent/toolkit construction via baseline_worker.py. An external in-process instance hook on SQLDatabase._execute sends candidate SQL through a fixed subprocess bridge to the enhanced validator/executor, so measuring it cannot bypass read-only or private-column policies. This instrumentation deliberately changes runtime SQL permissions and overhead (not original source). Original metadata introspection is retained and may expose the synthetic source schema/samples to its provider, unlike the enhanced safe prompt projection; never use private data. Baseline and enhanced default to gpt-4o-mini at temperature zero, with model differences/settings recorded. The baseline records each SQL tool attempt (candidate digest, approved SQL, result or safe error), first and last tool result-set correctness after revalidation, and final prose locally. Last query correctness is a proxy for the final answer, not proof of its semantics; ambiguity prose with no query requires manual review, and querying instead of clarifying is incorrect. No overall baseline score until manual review. Legacy per-case isolated process cold latency and worker latency are separate from enhanced warm service timing; not apples-to-apples. No score is calculated from the tool smoke.

See [results](../results.md) for actual measured outcomes, [scripted benchmark](../evals/evidence/scripted_benchmark.json), [attack log](../evals/evidence/security.json), [baseline status](../evals/evidence/baseline_status.json), [enhanced live status](../evals/evidence/enhanced_live_status.json), [NL live status](../evals/evidence/nl_live_status.json), [full test log](../evals/evidence/test_log.txt) and [JUnit](../evals/evidence/pytest.xml).
