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
