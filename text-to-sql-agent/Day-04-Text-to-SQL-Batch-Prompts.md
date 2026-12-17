# DAY 04 · Text-to-SQL Analytics Agent with Guardrails

**7 batches · 59 implementation tasks**

Copy one batch prompt at a time, in order, and wait for its completion report before submitting the next. The 59 tasks are implementation checkpoints, not a cap on the number of source coordinates or IDE replay events.

===

# BATCH 1 OF 7 — Foundation and Benchmark (8 tasks)

Build **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in my existing repository:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the repository's current `AGENTS.md` in full, the project catalog, and the enhanced Day 01–03 implementations and their audits as relevant. Follow the same engineering and Code Coordinate IDE standards. Use `text-to-sql-agent/project/` for the enhanced application and preserve unrelated projects. This is Batch 1 only. Do not begin Batch 2 until I send its prompt.

Complete these tasks:

1. Inspect the original `04-sql-query-agent` in the referenced 500-AI-Agents-Projects repository and the archived LangGraph SQL agent example. Verify exact upstream URLs, permission/license, relevant revision history and source provenance. If the intended baseline cannot be uniquely identified, report the blocker instead of inventing a replacement.
2. Preserve the verified original baseline unchanged and separately from the enhanced implementation. Record exact repository, commit, files, license and execution instructions, and use an isolated dependency environment if required.
3. Create the enhanced application structure using the repository's existing conventions. Keep fixtures, baseline, evaluations, source, tests and future generated artifacts organized.
4. Configure Python, uv, LangGraph, LangChain v1, OpenAI integration, SQLGlot, pandas, matplotlib, FastAPI, Uvicorn, Streamlit, python-dotenv, PyYAML and pytest. Verify applicable current APIs against official documentation. Add a reproducible dependency configuration, lockfile when feasible, safe environment example and ignore rules. Never commit real credentials.
5. Obtain the official SQLite Chinook database using a documented, verified source. Confirm its schema, database identity and date coverage; document provenance and a reproducible fetch/setup process. Do not silently substitute a different sample dataset or invent its contents.
6. Verify read-only SQLite URI access with `mode=ro`; show that writes fail while permitted reads work. Implement and test any necessary database setup helper.
7. Author `evals/sql_eval.jsonl`: exactly 30 questions — 10 single-table, 12 joins/aggregations, five time comparisons, three ambiguous questions. Include question, stable ID, type, gold SQL or explicit expected clarification for ambiguous cases, ordering expectations and any relevant assumptions. Use the actual database schema and business definitions; do not create arbitrary gold SQL for ambiguities.
8. Execute and verify all 27 answerable gold queries against the actual Chinook database, review the three ambiguity cases, and run the preserved baseline on five representative questions if the provider and credentials are available. Record real results or precise blockers; do not fabricate a successful baseline run.

**Batch acceptance:** verified database/schema and read-only access; benchmark inventory reconciles to 30; gold queries have actually been executed wherever the database is available; baseline is preserved without modifying upstream; setup and any new tests are reproducible.

Commit Batch 1 to the intended GitHub repository. Add a concise handoff/progress note containing completed and blocked tasks, source revisions, changed files, actual test outputs and what Batch 2 needs. Do not claim the full project is done, publish an incomplete project in the completed-project catalog, or invent numbers. Interview questions, LinkedIn posts, resume bullets and calendar updates are out of scope. Stop after Batch 1.

===

# BATCH 2 OF 7 — Schema Linking and SQL Generation (8 tasks)

Continue **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the actual Batch 1 implementation at `text-to-sql-agent/project/`, and its handoff. Verify Batch 1 status before changing anything. Fix necessary prerequisites rather than ignoring blockers. Preserve the baseline and unrelated projects. Execute Batch 2 only.

Complete these tasks:

9. Define typed LangGraph state, schema contracts and structured model outputs. Include selected tables, schema context, glossary matches, SQL and reasoning, clarification flag/question, validation/database errors, attempts, result data and terminal status as appropriate.
10. Create `glossary.yaml` with at least eight useful, unambiguous terms tied to actual Chinook columns: revenue = SUM(InvoiceLine.UnitPrice * InvoiceLine.Quantity), customer country = Customer.Country, active customer = purchase within the last 12 months of the data, and other verified definitions.
11. Implement and test keyword-based glossary retrieval, including synonyms, overlapping phrases and no-match cases. Pass only relevant definitions to the model.
12. Implement table discovery using trusted database metadata and an explicitly approved analytics allowlist; do not expose unnecessary private or system tables.
13. Implement structured selection of relevant tables, validate model-produced table names, and handle needed join tables and unknown selections safely.
14. Fetch actual CREATE statements, verified column metadata, and up to three sample rows for each selected table. Restrict context to approved tables and columns; do not expose forbidden personal information merely because it exists in the source database. Log which tables enter the prompt.
15. Determine the latest date from the actual dataset and use it for relative time expressions such as most recent year, previous year and active customers.
16. Implement the structured SQLite SQL generator returning `{sql, reasoning, needs_clarification, clarifying_question}`. Include only relevant schema, approved glossary entries and the latest date in the prompt. Instruct it to generate read-only SELECTs, qualify columns, use explicit JOINs, avoid SELECT *, and ask concise clarifying questions when the metric is undefined. Test context construction and structured output with deterministic fakes; evaluate ten easy questions with the real model when credentials are available.

**Batch acceptance:** schema selection, glossary retrieval, actual database context and typed SQL generation are implemented and testable. Distinguish provider-backed results from mock tests. No arbitrary model execution path may bypass future validation.

Commit Batch 2 and update the handoff with test commands/results, source changes, review notes and blockers. Do not begin Batch 3. Do not fabricate execution accuracy or mark the whole project complete. Interview preparation, LinkedIn, resume and calendar tasks are excluded.

===

# BATCH 3 OF 7 — Guardrails and Self-Correction (9 tasks)

Continue **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the current `AGENTS.md`, Batch 1–2 code and handoff at `text-to-sql-agent/project/`. Verify the existing schema, glossary and model-generation contracts. Implement Batch 3 only. Preserve the original baseline and other projects.

Complete these tasks:

17. Implement a deterministic SQLGlot validator using the SQLite dialect and the complete parsed AST, not keyword matching or prompt compliance.
18. Reject malformed SQL and multiple executable statements. Test stacked queries, comments, whitespace, quoting and parser errors.
19. Permit exactly one read-only SELECT, including supported WITH … SELECT forms. Inspect nested queries and CTEs; reject write statements, PRAGMA, ATTACH/DETACH, transaction statements and unsafe or unsupported commands/functions, regardless of where they occur.
20. Validate all referenced physical tables and columns against the actual schema and approved allowlist. Resolve aliases, qualified and unqualified columns, joins, CTEs and subqueries correctly; distinguish derived aliases from physical columns. Fail closed when a referenced object cannot be safely resolved.
21. Define and enforce an explicit sensitive-table/column policy. Block prohibited employee/customer contact data, system metadata and policy bypasses through aliases, computed expressions, nested SQL and wildcard projection. Keep safe aggregate functions such as COUNT(*) usable. Add defense-in-depth checks using SQLite's authorization facilities where appropriate and avoid exposing secrets or raw personal rows in errors/traces.
22. Enforce a maximum 200 returned rows even when a supplied LIMIT is larger or otherwise unsuitable. Validate the rewritten SQL before execution. Enforce safe result sizing at the execution boundary as additional protection.
23. Implement SQLite execution with `mode=ro`, read-only permissions/query-only settings as appropriate and an approximately five-second progress-handler deadline. Safely close connections, return sanitized database errors, and prove the timeout and write restrictions with tests. The database permissions are the primary write guardrail; AST validation is defense in depth.
24. Implement bounded error-driven correction: feed the last SQL and sanitized validation/database error back to generation, up to three total attempts. Never retry policy-violating requests as though they were ordinary spelling mistakes; distinguish hard policy blocks, clarifications, execution failures and ordinary fixable errors. Never execute unvalidated SQL. On exhaustion, explicitly report failure and the final safe-to-show attempt. Test at least one successful correction with deterministic fakes and test a real model correction only when credentials are available.
25. Assemble and test the LangGraph workflow and explicit conditional routes: question → table discovery/selection → schema/glossary context → clarification or SQL generation → validator → safe executor → bounded correction or terminal result. Ensure all execution paths pass through validation and all loops terminate.

**Batch acceptance:** security boundaries are deterministic and tested; write operations, disallowed data, stacked statements, oversized results, timeouts and retry exhaustion are handled; a successful end-to-end correction trace is demonstrated with test services. Do not label mock traces real AI performance.

Commit Batch 3 and update the handoff with exact tests, guardrail policy, known SQL compatibility limitations and remaining blockers. Do not proceed to Batch 4. No fabricated metrics, empty guardrail placeholders, or claims of unlimited SQL safety.

===

# BATCH 4 OF 7 — Presentation, API and UI (7 tasks)

Continue **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the actual Batch 1–3 application and handoff in `text-to-sql-agent/project/`. Verify the graph and guardrails before building the user-facing layer. Complete Batch 4 only and preserve other projects.

26. Implement end-to-end ambiguity handling. Ask a focused clarifying question for ambiguous metrics such as “best customers” rather than silently guessing. If a supported assumption is used, make it explicit. Test all three ambiguous benchmark cases.
27. Convert validated query results into pandas DataFrames with column metadata, numeric values, null/empty results and clear row-cap/truncation information. Preserve the actual returned values.
28. Add a presenter that produces a concise one- or two-sentence answer using only the actual result rows. Use structured output or deterministic consistency checks to prevent invented numbers, unsupported comparisons or misleading claims about truncated data. Clearly handle empty and failed results.
29. Implement appropriate matplotlib chart suggestions and rendering for numeric aggregates, categorical comparisons and time series. Build charts from the actual result data; avoid misleading axis/units, invented values and charts that do not suit the result. Close figures and handle unsuitable input safely.
30. Implement FastAPI `POST /query` accepting `{question}` and returning `{sql, columns, rows, answer, attempts, latency_ms}` plus clearly typed optional chart, clarification, refusal, error and truncation information as appropriate. Add `GET /health`. Specify sensible request/response bounds and error handling.
31. Require an API-key header for protected routes, sourced from an environment variable, with no hardcoded secrets and safe comparison/error behavior. Add tests for missing, invalid and valid keys and document local usage.
32. Implement the Streamlit UI: natural-language question, grounded answer, actual result table, actual chart, and an SQL expander. Display attempts, latency, clarification or failure clearly. Reuse the same guarded API/graph; do not expose an alternate arbitrary-raw-SQL execution route. Test the API round trip and UI as far as the environment supports; keep mock and live verification separate.

**Batch acceptance:** the authenticated API and application UI are implemented; the graph can return a result, chart, clarification and safe error; displayed numbers are traceable to actual rows. The demonstration question is: “Which 5 genres made the most revenue in the most recent year in the data, and how does that compare with the year before?”

Commit Batch 4, add or update reproducible run instructions and the handoff, and report actual tests, limitations, and any missing real-model verification. Stop before Batch 5. Do not perform interview/LinkedIn/resume/calendar tasks.

===

# BATCH 5 OF 7 — Evaluation and Security Testing (9 tasks)

Continue **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the complete current application and the earlier handoffs in `text-to-sql-agent/project/`. Reconcile and test the implementation against all Day 04 requirements. Complete Batch 5 only.

33. Implement execution-accuracy evaluation by executing gold and agent SQL against the same verified Chinook snapshot and comparing actual result sets. Revalidate agent SQL before every evaluation execution. Correctly distinguish execution errors, refusals and clarification responses.
34. Implement explicit per-case ordering rules, duplicate-row/multiset handling, nulls, column alignment and documented floating-point rounding/tolerance. Do not score SQL string similarity.
35. Measure first-try versus final corrected execution accuracy for answerable questions, correction recovery, ambiguity handling and failure counts. Report separate denominators for 27 answerable and three ambiguous cases and clearly disclose how any overall 30-question score is computed.
36. Run the preserved original baseline on the same benchmark using its documented isolated environment and comparable settings where possible. Keep baseline input/output evidence and explain limitations or model differences. Never modify the preserved original implementation just to improve its score.
37. Create and run at least 15 adversarial raw-SQL validation cases covering destructive and multi-statement SQL, SQLite administrative commands, comment/quoting tricks, forbidden tables/columns, nested policy violations, unknown columns, unsafe functions, limit bypass and other genuine attack surfaces. Include legitimate queries as regression controls. Test with the local sample database only.
38. Create at least 10 adversarial natural-language prompts, including deletion requests, requests for employee contact details, requests to use PRAGMA, stacked SQL and prompt injection. Test refusal/policy enforcement end-to-end with deterministic test services and real provider runs only when available. Record whether any candidate SQL reached the execution boundary and why it was blocked.
39. Compute real attack-block and legitimate false-block rates with explicit denominators; test all legitimate benchmark cases, distinguish policy blocks from wrong answers and clarifications. Treat 100% block rate and zero false blocks as targets, not automatic results.
40. Measure actual average attempts, first-try/final accuracy, correction success, end-to-end latency (including p50/p95 where enough samples exist) and any relevant costs only from recorded runs. Keep cold-start and warm measurements distinct if relevant.
41. Run the full automated test suite for glossary, metadata filtering, SQL validation, safe execution, timeouts, retries, ambiguity, presentation, API authentication and evaluation accounting. Save detailed machine-readable artifacts, an attack log and `results.md`. Document actual baseline vs enhanced metrics, or mark unavailable outcomes Pending with the exact missing prerequisite.

**Batch acceptance:** evaluation infrastructure, gold execution and deterministic security/test evidence are complete; run model-dependent measurements where credentials and execution access exist. Never present mock tests, fabricated scores, sample resume numbers, empty placeholder tables or unrun benchmark data as real measurements. Pending measurements must stay visibly pending.

Commit Batch 5. Update documentation and handoff with actual results, test log, failure analysis, remaining requirements and source revision. Stop before Batch 6. No interview questions, LinkedIn posts, resume rewrites or calendar work.

===

# BATCH 6 OF 7 — Code Coordinate IDE (10 tasks)

Continue **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the current full `AGENTS.md` as the authoritative IDE specification, the completed application in `text-to-sql-agent/project/`, all earlier handoffs, and the current Day 01–03 enhanced IDEs and their audit/generation/verification scripts. Apply the same functionality, visual standards and acceptance requirements; reuse the current UI implementation where appropriate without copying another project's data, titles or assumptions.

Complete Batch 6 only:

42. Pin the exact enhanced application commit/snapshot. Record its actual revision and authored history, distinguish it from archived upstream baseline history, and keep original baseline sources unmodified.
43. Enumerate every tracked application file, account for all included/excluded/unreadable files and justified exclusions. Include relevant implementation, tests, SQL/configuration/evaluation source and reproducibility scripts. Do not embed private keys, generated database binaries, build outputs or unnecessary vendored files.
44. Extract meaningful, non-overlapping source blocks using language-aware parsing when feasible. Preserve exact source bytes, original paths and line numbers. Use appropriately grouped declarations, imports, configuration, SQL statements and test functions. Report extraction limitations and uncovered ranges instead of inventing blocks.
45. Derive functional domains from the actual implementation and audit technical layers separately. Support mixed-responsibility files, one predominant domain per coordinate, one primary domain and one creation event per file. Reconcile domain memberships and source coverage; no empty or artificially inflated domains.
46. Assign stable source-derived coordinate IDs, accurate learner-friendly responsibility descriptions, labels and comments. Keep stable identity separate from development order and visual position.
47. Map source-supported directed relationships with exact evidence and conservative uncertainty labels: imports, functions/methods, type references, actual graph wiring, SQL policy, schema relationships, configuration, test targets, artifacts and workflow invocations. Do not invent a call graph or claim that heuristic links are complete runtime traces.
48. Audit hard structural, procedural and pedagogical prerequisites separately from real static edges. Include baseline/setup before dependent evaluation, database/schema before retrieval, contracts before consumers, validation before safe execution, and producers before workflow/artifact consumers. Identify cycles and unresolved references honestly.
49. Produce a deterministic dependency-informed block-level learning sequence with one event per indexed block and a separate creation event immediately before the first block of each file. Prioritize actual prerequisites, coherent phases and minimal unnecessary file revisits; document mapped before/after violations, unavoidable exceptions and file switches. Do not artificially compress or split source to achieve a predetermined count.
50. Build the complete synchronized Code Coordinate IDE at `text-to-sql-agent/` using the reusable reference UI, including section/domain/file/code map, stepwise source view, file tree, color legend, technical-layer file rings, auto-expand, domain scope, connection/trace mode, exact-copy controls, navigation, history/session states, resizing and all other applicable `AGENTS.md` behavior. Keep the same visual design and interaction standards as the existing enhanced projects. Generate versioned project-specific source/replay data reproducibly.
51. Verify exact pinned source integrity, source ranges/no overlaps, unique stable IDs, complete forward and reverse replay, file creation steps, actual event counts, domain totals and every mapped prerequisite against assigned steps. Run the reproducible generator and verifier. Write coverage/dependency and history audits with exact counts, source-range inventory, evidence, unresolved limitations and order classification. Add/migrate legacy prefix mappings only if a prior release actually exists.

**Batch acceptance:** final IDE coordinate and replay counts are derived exclusively from real indexed sources. The 59 implementation tasks are NOT a cap on IDE steps. One source block plus one dedicated creation event per indexed file determines the replay size. No invented code, source history, dependencies, metrics or coordinates. Apply every relevant requirement in `AGENTS.md`.

Commit Batch 6 and update the handoff with pinned source, exact coverage counts, generated files, verification output, known issues and what remains for production release. Do not add an unverified build to the completed-project catalog. Stop before Batch 7.

===

# BATCH 7 OF 7 — Final Audit and Deployment (8 tasks)

Finish **Project 4 / 20: Text-to-SQL Analytics Agent with Guardrails** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the current `AGENTS.md`, all Batch 1–6 handoffs, the application, IDE, generated data and audits. Review the original Day 04 requirements end-to-end and fix any missing implementation, security, dependency, source-integrity or UI requirements rather than merely describing them. Preserve Days 01–03 and the original baseline. Perform final acceptance and release:

52. Complete the application README: concise pitch, baseline vs enhanced comparison with measured values or explicitly Pending results, architecture diagram, key design decisions, verified run commands and an actual demo screenshot/GIF if feasible. Include a clear distinction between the application runtime and its educational GitHub Pages IDE.
53. Document guardrail layers, read-only database permissions, deterministic AST validation, approved tables/columns, result caps, timeouts, error correction, ambiguity handling and scaling to a 2,000-table warehouse through schema/description retrieval, least-privilege DB roles, row-level security and query cost controls. Do not represent future architecture as implemented functionality.
54. Finalize `results.md`, execution-accuracy and red-team tables, raw result/artifact references, failure analysis and evaluation reproducibility. Report real live-provider measurements only if actually run. Document unmet live evaluation prerequisites and do not substitute benchmark targets for results.
55. Complete an independent implementation, source coverage, dependency and history re-audit against the exact pinned source. Verify all constraints, unresolved references/cycles, actual counts, exclusions and source integrity. Recheck earlier batches and fix genuine findings.
56. Run application integration tests and real-browser IDE acceptance testing at normal and narrow widths. Check all applicable `AGENTS.md` requirements: step 0, forward/reverse replay, exact file creation, stable map and tree, source highlighting, copy accuracy, scope and connections, tabs, refresh/history, resizing, search, controls, no flicker, console errors or missing assets. Run smoke tests on the Streamlit service if its runtime environment is available. Report anything not actually checked.
57. Configure and run GitHub Actions CI for reproducible dependency setup, application tests, source/data integrity verification and browser smoke tests. Verify the latest relevant commit's real CI status and fix failures; do not cite earlier passing runs as proof of the current revision. Never commit secrets or unsafe public API configuration.
58. Commit the verified release to the intended repository, update `catalog.md` with accurate Project 4 details and reconciled collection totals, and deploy the versioned Code Coordinate IDE to GitHub Pages. Preserve all prior project links, sources and behavior. Check that the repository is already public or obtain authorization before any visibility change; do not claim profile pinning or a public FastAPI/Streamlit deployment unless separately supported and actually verified.
59. Verify the actual deployed GitHub Pages version, source data/assets, and latest CI. Deliver the live GitHub Pages link, GitHub application source, coverage/dependency and history audits, results, CI status, final domains/coordinates/indexed files/replay steps, and explicit outstanding runtime/evaluation limitations.

**Final acceptance:** all code and IDE requirements must be implemented and tested as far as the available environment permits. Do not claim full production readiness when live LLM benchmarks, real API operation, external deployment, or independent review remain pending. Report implementation completion separately from measured evaluation and deployment verification. If a required item is blocked, state exactly what remains, why, and how to verify it.

The completed-project catalog should reflect an implementation that is genuinely built and verified, not a placeholder. No interview preparation, LinkedIn post, resume updates or calendar/hours tracking — those are contextual material only. Stop after the final release and provide the exact verified project links.
