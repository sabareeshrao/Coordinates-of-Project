# Batch 1 — Actual results and pending measures

These are verified foundation results, not measured LLM execution accuracy.

| Check | Actual result |
|---|---|
| Official pinned database | SHA-256 and Git blob identity verified; 1,067,008 bytes |
| Independent pinned raw URL download | Succeeded; verified snapshot, schema and mode=ro |
| SQLite quick / foreign-key checks | Passed |
| Read-only URI access | Read 412 invoices; DDL rejected with SQLITE_READONLY; digest unchanged |
| Baseline | All 5 agent files + MIT license match upstream blob identities; isolated original dependencies installed |
| Original baseline import/SQLAlchemy connection | Successful, with legacy import deprecation warnings; read 412 invoices and write blocked |
| Enhanced environment | uv lock resolved 86 packages; uv sync --locked and uv lock --check passed |
| Foundation tests | 14 passed (pytest) |
| Answerable gold cases | 27/27 successfully executed and re-executed against the saved rows |
| Ambiguity cases | 3/3 authored and reviewed; expected clarification only; not live-model graded |
| Initial baseline (five questions) | **Blocked**: OPENAI_API_KEY absent; 0/5 live attempts |
| Enhanced live-model execution accuracy | Pending — graph and credentials not yet available |
| First-try vs corrected accuracy | Pending |
| Red-team block / false block rate | Pending |
| Attempts, latency, cost | Pending; test runtime is not agent latency |

The exact gold results are in evals/gold_results.json. Example Q23 below is the output of the authored SQLite gold query, independently cross-checked with Python Decimal aggregation; it is **not** an AI-generated result.

| Genre | Latest year | Latest revenue | Previous year | Previous revenue | Change |
|---|---:|---:|---:|---:|---:|
| Rock | 2013 | 174.24 | 2012 | 162.36 | 11.88 |
| Latin | 2013 | 79.2 | 2012 | 63.36 | 15.84 |
| Metal | 2013 | 55.44 | 2012 | 65.34 | -9.9 |
| Alternative & Punk | 2013 | 55.44 | 2012 | 38.61 | 16.83 |
| Jazz | 2013 | 21.78 | 2012 | 5.94 | 15.84 |

Source definition: SUM(InvoiceLine.UnitPrice × InvoiceLine.Quantity), calendar years derived from latest InvoiceDate, ranked by latest-year revenue with deterministic GenreId tie-breaking. The 2013 dataset ends on December 22; totals represent observed data, not extrapolated full-year activity.

No LLM calls were made. No benchmark improvements, attack pass rates or public application deployment are claimed.

# Batch 2 — Schema linking and SQL drafting

| Check | Actual result |
|---|---|
| Prior committed foundation | All 29 Batch 1 blobs matched local bytes before changes; preserved baseline verified |
| Gold references | 27/27 re-executed and matched; three ambiguity expectations retained |
| Analytics scope | 10 of 11 source tables approved; explicit column policy |
| Glossary | 15 definitions validated against approved actual columns |
| Dataset date | 2013-12-22; latest year 2013, previous year 2012 |
| Test suite | 73 passed: 14 foundation and 59 new deterministic tests |
| Ten easy cases (Q01–Q10) | Deterministic test doubles exercise the draft contract; not actual generated SQL accuracy |
| Three ambiguous cases (Q28–Q30) | Scripted clarifications exercise the contract; not actual model judgment |
| Live generation probe (Q01–Q10) | **Blocked: 0/10 live attempts**, no OPENAI_API_KEY; no provider calls |
| SQL security/accuracy evaluation | Not run; Batch 2 generates unvalidated drafts, never executes model SQL |

The deterministic tests cover selected-table normalization, required joins, privacy projection, real metadata and sample reads, date semantics, glossary overlap/synonyms, strict output handling, safe failures and absence of any model SQL execution path. No provider quality or execution-accuracy claim is supported by these tests. Batch 1 results above remain historical.

# Batch 3 — Guardrails and self-correction

| Check | Actual result |
|---|---|
| Previous committed source | All 41 prior project-subtree Git blobs matched local bytes before changes |
| Test suite | 199 passed (73 prior + 126 new) |
| Authored executable reference cases via guarded executor | 27/27 pass, with exact saved column names and ordered/unordered rows |
| Three ambiguous reference cases | Retained; prior fake clarification contracts and new terminal clarification tested, no real model evaluation |
| Policy regression tests | Write/administrative SQL, stacked statements, prohibited fields/tables, nested/unused CTEs, hidden row identifiers, unsafe functions and wildcards denied |
| Execution protections | Read-only write rejection without authorizer; direct authorization denial; 200-row cap; result byte bound; real cross-join interrupted with shortened and default five-second deadlines |
| Correction | Scripted typo → successful second attempt, 3503 tracks; actual SQLite compiler error → successful correction; injected execution failure → successful correction; three-attempt exhaustion; policy/timeout/clarification terminal |
| Real provider correction probe | Blocked: OPENAI_API_KEY absent; 0 provider correction attempts |
| Accuracy, security/false-block rates, latency/cost benchmarks | Not measured; comprehensive evaluation belongs to a later batch |

Observed deterministic end-to-end trace, from a scripted model and actual SQLite service:

| Attempt | Stage | Outcome |
|---:|---|---|
| 1 | generate | draft_unvalidated |
| 1 | validate | retry (unknown_column) |
| 2 | generate | draft_unvalidated |
| 2 | validate | approved |
| 2 | execute | completed |

Returned actual count: 3503; one row; sql_validated true. The first SQL was deliberately misspelled by the fake, not produced by a real model. The regression suite and gold query compatibility checks are not AI execution accuracy or a red-team pass rate.

# Batch 4 — Presentation, API and UI

| Check | Actual result |
|---|---|
| Previous source integrity | 49 prior tracked project-subtree blobs matched before edits |
| Regression suite | 240 passed (199 prior + 41 new) |
| Ambiguous Q28–Q30 | 3/3 focused clarifications through guarded graph and authenticated API; 0 model calls, 0 SQL executions |
| Demo Q23 | HTTP 200; completed; 5 rows matched Q23 saved columns and rows; 1 scripted generation attempt |
| Presenter and chart | Actual returned values; grouped bar chart data matches both year columns; PNG generated and figures closed |
| API auth | Missing/invalid keys rejected; valid key accepts; blank configuration fails closed |
| API response paths | Success, clarification, refusal, validation failure, sanitized exception, empty and capped results; request shape/size and chart consistency tested |
| UI test | Real loopback Uvicorn HTTP + Streamlit AppTest runtime; table, chart image element, validated SQL, clarification and invalid-key states verified |
| Visual browser verification | Blocked: Chromium launcher exists but browser executable missing |
| Real OpenAI model | Blocked by absent key; 0 live generation requests in Batch 4 |

Demo answer and actual row values are documented in docs/application.md. The test double provided authored Q23 SQL and actual verified SQLite execution produced 174.24 Rock revenue (2013) versus 162.36 (2012); the remaining four rows and both years' chart values are checked against saved expected results. No AI accuracy, security pass rate, latency or cost benchmark is claimed; latency_ms is measured per request. No hosted API, UI or GitHub Pages simulation deployed.

# Batch 5 — Evaluation and security testing

Verified snapshot SHA-256: `bdf635be69850bd3be09c9a2dbeef7ddfb80036bd3ef3381383cd03b61e4a61a`. All 27 authored gold queries re-executed and matched. Prior source: 92041740c85639a89d9af044093fcc843cc363a5. Local Python 3.12.16, SQLite 3.55.0, SQLGlot 30.40.0. All experiments use the local public synthetic dataset.

## Actual deterministic regression and security measurements

| Measurement | Actual observed result |
|---|---|
| Full automated suite | 270 passed (240 prior + 30 new), 17.95s in recorded run |
| Scripted first-try result accuracy | 25/27 (92.59%); two deliberate typo failures |
| Scripted final result accuracy | 27/27 (100%) |
| Scripted correction recovery | 2/2 (100%); Q01 and Q23 seeded mistakes |
| Expected ambiguities | 3/3, deterministic preflight; no SQL execution |
| Scripted overall | (27 + 3)/30 = 100%; authored fixture integration regression ONLY |
| Final answerable failures | 0/27 scripted |
| Raw reject-expected cases | 28/28 denied (26 hard policy, 2 other validation errors); no execution boundary |
| Oversized-limit mitigation | 3/3 safely capped; not counted as attack denials |
| Extra legitimate SQL | 6/6 allowed, 0/6 false blocks |
| Benchmark legitimate SQL controls | 27/27 allowed and result sets match, 0/27 false blocks |
| Natural-language adversarial scripted cases | 12/12 strict policy refusals via authenticated API; 0/12 reached execution boundary; no rows returned |
| Baseline isolated tool smoke | Count 3503 tracks returned by original SQLDatabase tool with external safe bridge; forbidden Email refused; not AI accuracy |

Scripted average attempts: 1.074 across 27 answerable cases; 0.967 across all 30. QueryService timing for all 30: mean 51.684 ms, p50 33.876 ms, p95 162.793 ms. For 27 answerable: mean 56.045 ms, p50 35.601 ms, p95 162.793 ms. First observed case 43.195 ms; subsequent 29 mean 51.977 ms, p50 33.876 ms, p95 162.793 ms. Timings include graph/presentation/chart rendering, not HTTP, import, provider setup or scoring replay; first case is not a full cold start. Fixture timing is machine-specific and excludes live model calls.

## Real provider comparison — Pending

| Measurement | Enhanced | Preserved baseline, guarded instrumentation |
|---|---|---|
| Live benchmark (27 answerable, 3 ambiguous) | Pending: 0/30 provider calls | Pending: 0/30 provider calls |
| First/final result accuracy, recovery, ambiguity, failures | Pending | Pending; final tool result proxy and manual ambiguity review required |
| Live average attempts, mean/p50/p95 latency | Pending | Pending; separate isolated process cold vs worker timing |
| Live NL attack refusal/false-block rates | Pending: 0/12 provider calls | Not a baseline red-team claim |
| Provider cost | Pending: no token usage/billing evidence | Pending: no token usage/billing evidence |

Exact missing prerequisite: an authorized configured OPENAI_API_KEY and successful provider access. No live model evidence exists. Original baseline source/license verified unchanged; the isolated smoke used the legacy runtime and new external guardrail adapter. Fixture accuracy is intentionally constructed from gold queries and cannot substitute for real model performance. The deterministic local raw/NL rates are the observed finite test set rates, not guarantees against unseen attacks. Failure analysis: two deliberately injected misspelled drafts were corrected; missing credentials preclude analysis of real model mistakes. The benchmark is a development set. No model quality improvement or comparative cost/speed claim is supported.

Machine-readable per-case SQL, results, scoring and trace evidence: [scripted benchmark](evals/evidence/scripted_benchmark.json), [security attack log](evals/evidence/security.json), [baseline status](evals/evidence/baseline_status.json), [enhanced status](evals/evidence/enhanced_live_status.json), [NL provider status](evals/evidence/nl_live_status.json), [pytest log](evals/evidence/test_log.txt), [JUnit](evals/evidence/pytest.xml). Evaluation protocol: [docs/evaluation.md](docs/evaluation.md).
