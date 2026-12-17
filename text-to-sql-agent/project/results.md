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
