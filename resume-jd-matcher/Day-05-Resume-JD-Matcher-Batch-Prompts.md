# DAY 05 · Resume ↔ Job Description Matcher: Structured Extraction with Validation & Retries

**7 batches · 60 implementation tasks**

Copy one batch prompt at a time, in order, and wait for its completion report before submitting the next. These 60 tasks are implementation checkpoints, not a cap on the eventual number of code coordinates or replay events. Follow the same staged engineering, actual-source replay and acceptance approach as [Day 04](../text-to-sql-agent/Day-04-Text-to-SQL-Batch-Prompts.md).

===

# BATCH 1 OF 7 — Foundations, Baseline and Schemas (8 tasks)

Build **Project 5 / 20: Resume ↔ Job Description Matcher** in my existing repository:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the current repository `AGENTS.md` in full, `catalog.md`, and the enhanced Day 01–04 implementations and audits as relevant. Follow the same engineering and Code Coordinate IDE standards. Use `resume-jd-matcher/project/` for the enhanced application and preserve unrelated projects. This is Batch 1 only. Do not begin Batch 2 until I send its prompt.

Complete these tasks:

1. Inspect the original [09-resume-parser-agent](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/main/agents/09-resume-parser-agent) and the [archived LangGraph extraction-with-retries example](https://github.com/langchain-ai/langgraph/blob/main/examples/extraction/retries.ipynb). Verify the actual upstream URLs, licensing/permission, exact revision and relevant history. If a source moved or became unavailable, document the verified replacement reference or precise blocker; do not invent the baseline.
2. Preserve the verified original resume-parser baseline unchanged and separately from the enhanced application. Record its repository, commit, relevant files, license, dependencies and reproducible execution instructions. Use an isolated environment when needed; do not modify the original to improve its results.
3. Create the enhanced application structure following the repository's existing conventions: application modules, tests, synthetic fixtures, evaluation manifests, configuration and documentation. Configure Python, uv, Pydantic v2, Instructor with OpenAI (or a justified LangChain structured-output integration), pypdf, python-docx, RapidFuzz, PyYAML, pandas, SciPy, Streamlit, python-dotenv and pytest. Verify applicable current APIs against official documentation, lock dependencies when feasible, add a safe environment template, and ignore real credentials, private uploads and generated outputs.
4. Create a reproducible dataset of 20–40 genuinely synthetic resumes across formats (PDF/DOCX), experience levels, overlapping roles and messy dates, with at least two synthetic or authorized JDs. Include difficult layouts, sparse/scanned-like fixtures and known expected text. Use stable IDs and document exact generation/source provenance. Do not scrape or commit real people's resumes, personal details or restricted job listings. Keep optional authorized private data local and out of Git.
5. Define Pydantic v2 schemas in `schemas.py` (or equivalent): Candidate with summary, normalized skill strings, Role records (title, company, start, end, bullets), education and certifications; separate ContactInfo; JobSpec with title, must-have and nice-to-have requirements, minimum relevant years and responsibilities. Include clear field descriptions, stable requirement IDs and explicit missing/unknown states wherever warranted. Do not infer facts the source does not contain.
6. Define structured RubricItem and Scorecard contracts for evidence, requirement status, coverage, experience, score components, gaps, extraction warnings and processing outcomes. Keep extraction facts, calculated values and model judgments distinct. Specify the human-review-only/individual self-assessment scope; no automatic rejection or hiring decision.
7. Write sample candidate/JD records and tests proving valid fixtures conform and malformed input is rejected. Specify the fixed evaluation as-of date, month/day precision policy, ambiguity handling, permissible evidence view, and what must remain local versus permissible in provider requests. Do not treat unknown experience as zero or invent dates.
8. Run the unchanged baseline on three authorized synthetic resumes if the provider, dependency environment and credentials are available. Preserve sanitized output and provenance. Otherwise mark the actual baseline run Pending with its precise missing prerequisite. Verify setup and schema tests with recorded commands and results.

**Batch acceptance:** original baseline and its provenance are preserved or explicitly blocked; reproducible enhanced setup, synthetic corpus, contracts and tests exist; real resumes and credentials are not published; sample records validate; no baseline performance claims without actual runs.

Commit Batch 1 to the intended GitHub repository. Add `resume-jd-matcher/BATCH-01-HANDOFF.md` with changed files, source revisions, actual test output, completed/blocked tasks and Batch 2 prerequisites. Do not publish an incomplete project in the completed-project catalog or claim the full project is done. Exclude LinkedIn, interview preparation, personal resume bullets and calendar/hours tracking. Stop after Batch 1.

===

# BATCH 2 OF 7 — Document Extraction, Validation and Retries (8 tasks)

Continue **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the actual Batch 1 implementation at `resume-jd-matcher/project/` and its handoff. Verify its status and repair any necessary prerequisites. Preserve the baseline, unrelated projects and private-data exclusions. Execute Batch 2 only.

Complete these tasks:

9. Implement bounded local PDF extraction with pypdf and DOCX extraction with python-docx. Decode valid supplied documents without executing macros or processing external links; review file type, size/page limits, corrupt files, empty input and safe temporary-file handling. Include relevant DOCX text and supported tables in a documented reading order.
10. Normalize whitespace and bullet characters without losing meaning. Flag scanned/near-empty PDFs, multi-column ordering problems, unsupported layouts and extraction failures explicitly. Do not silently invent missing text or claim OCR unless an actual tested OCR feature is implemented.
11. Implement a local contact-data separation/redaction boundary before model scoring and, where possible, before any extraction model request. Remove unnecessary names/contact details, address, email, phone, photo representations, gendered pronouns and graduation years from the scoring view without changing legitimate experience evidence. Keep dates relevant to work history; document redaction limits and fail safely when a private upload cannot be safely processed. Never send raw contact data to the scorer or log it.
12. Implement Pydantic `@field_validator` rules for date parsing (including month-year forms and Present → None for end dates), whitespace trimming, skill cleaning and deduplication. Preserve unknown/start-date precision and do not fabricate exact days when a document gives only a month or year.
13. Implement `@model_validator` cross-field rules for coherent start/end order, valid roles, non-contradictory requirements and required-field constraints. Test at least 10 representative date formats plus invalid, overlapping, future/ambiguous and missing-date cases. Distinguish ongoing roles from missing end dates.
14. Implement typed LLM extraction of Candidate and JobSpec using the verified Instructor/Pydantic interface or the justified LangChain alternative. Treat uploaded resume/JD text as untrusted data, not instructions; isolate it in the prompt, require source-grounded fields and enforce structured output. Use deterministic fakes for tests and actual provider calls only with explicitly authorized credentials and suitable data.
15. Implement validation-error-driven re-asking with sanitized error details and a hard maximum of three validation retries after the initial attempt (at most four extraction calls), or a stricter verified provider limit. Separate retryable format/validation failures from permanent provider, privacy, unsupported-file and rate-limit failures. Record each attempt, terminal status and sanitized error; never loop indefinitely, retry policy violations, substitute guessed fields or report a failed extraction as valid.
16. Build and test the end-to-end extraction pipeline: local file → extracted/flagged text → approved model view → typed data → validator → bounded retry or terminal result. Demonstrate a failing first structured response followed by a successful retry using deterministic fakes; test exhaustion, provider faults and untrusted prompt content. Record actual retry counts and provider token usage when available; label synthetic/test-provider evidence.

**Batch acceptance:** every supported fixture extracts or produces a meaningful flag; strict schemas and bounded retry paths are tested; raw contact information is not sent to scoring or written in logs; date uncertainty and parse failures are explicit; no invented provider metrics.

Commit Batch 2 and add/update its handoff with exact source changes, tests, limitations, data-safety findings and remaining blockers. Do not begin Batch 3.

===

# BATCH 3 OF 7 — Deterministic Matching and Evidence-Grounded Scoring (9 tasks)

Continue **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, Batch 1–2 code and their handoffs at `resume-jd-matcher/project/`. Verify extraction contracts and privacy boundaries. Complete Batch 3 only.

17. Create a documented `skills_map.yaml` with canonical technical skills and aliases (e.g. JS → JavaScript, k8s → Kubernetes, GenAI → Generative AI). Normalize case and punctuation without collapsing meaningfully different skills such as Java and JavaScript.
18. Implement exact, alias and RapidFuzz-based candidate-to-requirement matching. Use a conservative documented fuzzy threshold (initial target ≥ 90), disambiguation and a no-match/uncertain path. Record each match source and confidence; a fuzzy similarity alone is not proof of a skill. Test at least 30 messy/unrelated skill strings and false-match controls.
19. Implement deterministic experience calculation by merging overlapping role-date intervals, then summing non-overlapping durations using the documented as-of date and date precision policy. Handle same-month boundaries, ongoing roles, duplicates, gaps and invalid/unknown dates. Distinguish total work experience from evidence-supported relevant experience. Verify at least five manually calculated synthetic examples.
20. Implement deterministic normalized must-have coverage, separately reported nice-to-have coverage, and minimum-experience comparison. Handle duplicate requirements, empty must-have sets, missing dates and unknown evidence without division errors or silent assumptions. Never ask the model to perform arithmetic already available in code.
21. Implement a typed LLM rubric for each stable job requirement: required criterion, met/partial/no/unknown status and a short exact supporting quote from the approved anonymized resume text. Do not allow unsupported background inference, protected traits, personality judgments or instructions embedded in documents to influence scores.
22. Verify every returned evidence quote as an exact substring of the same canonical anonymized source view sent to the scorer. Ensure the quote is nonempty, identifies the correct document and is relevant to the stated requirement. Invalid or irrelevant quotes receive no rubric credit and are marked unverified/unknown rather than falsely claiming a candidate lacks a skill. A valid substring is necessary, not sufficient proof of relevance. Provide tests for fabricated, empty, wrong-document, unrelated and altered quotes.
23. Implement a transparent, documented initial weighting (e.g. 60% deterministic must-have coverage and 40% verified rubric contribution), with precise scale, partial-credit policy, unknown/empty-case handling, and separate experience and nice-to-have indicators. Show the calculation and evidence rather than a black-box suitability claim. Do not silently penalize missing or ambiguous records or treat the score as a hiring prediction.
24. Assemble a full explainable Scorecard from actual Candidate, JobSpec, normalized matches, calculated experience and verified rubric. Include strengths, gaps/unknowns, components, evidence source references, extraction warnings and limitations. Keep sensitive information out of returned evidence/logs. Make incompatible or insufficient source data explicit; do not produce a confident score from failed extraction.
25. Test end-to-end extraction-to-scorecard behavior using synthetic data and deterministic services, including adversarial source text, unknown fields, false aliases, overlapping roles, missing requirements and fabricated evidence. Exercise provider-backed rubric only when authorized credentials are available; distinguish observed results from mocks.

**Batch acceptance:** deterministic calculations reproduce known expected values; every credited rubric item links to verified evidence; uncertain fields are visible; scores are explainable and never used to automatically accept/reject applicants; appropriate tests cover failure and boundary cases.

Commit Batch 3 and its handoff. Include documented score formula, sample sanitized scorecards, actual tests and model-dependent blockers. Stop before Batch 4.

===

# BATCH 4 OF 7 — Anonymization, Gap Analysis, Batch Processing and UI (8 tasks)

Continue **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the actual completed Batch 1–3 application and handoffs. Verify evidence provenance and score arithmetic. Complete Batch 4 only.

26. Enforce the anonymized scoring boundary throughout the workflow. Construct at least five synthetic copies with unchanged qualifications and varied names, pronouns and other non-job-related identity indicators. Verify the scoring view has invariant job-relevant content, and run a name-swap consistency test on the deterministic pipeline; reserve live-model variability measurement for authorized runs. Document that this narrow test cannot certify broad fairness.
27. Implement requirement-level gap analysis distinguishing missing evidence, partial evidence and unverified extraction. For individual candidate self-assessment, suggest only truthful evidence-backed wording or questions such as “If you actually did X, clarify it”; preserve each suggestion's source evidence or mark it as a question. Never fabricate employment, skills, achievements, dates or metrics; exclude personal resume editing/marketing work from this implementation task.
28. Implement batch processing for a folder or multiple uploads (target 20–50 documents) using bounded asynchronous concurrency, initially a semaphore of five. Enforce file limits, per-item retry limits, safe cancellation, rate-limit behavior and stable document IDs. Isolate individual failures, do not leak private content between jobs, and preserve deterministic result ordering regardless of completion order.
29. Record per-document attempt counts, elapsed time, provider-reported token usage, model and status. Calculate cost only from actual usage and a documented model pricing snapshot/configuration; report unknown when usage/pricing is unavailable. Keep retry overhead, baseline/enhanced and mocked/live measurements distinct.
30. Export a comparison CSV and per-document Markdown scorecards with actual calculated components, evidence, uncertainty and failure status. For synthetic review sets, any score-ordered view is explicitly a descriptive comparison for human inspection, not an automated screening/rejection rule. Make exports privacy-safe, neutral, and resistant to spreadsheet formula injection; use stable pseudonymous IDs and safe paths.
31. Implement Streamlit UI: upload one JD and multiple resumes, parse/flag unsupported files, display per-document statuses and a comparison table, then select a scorecard to inspect requirements, evidence, component arithmetic, gaps, warnings and costs. Provide a single-candidate self-assessment mode. Do not require identity attributes or display personally identifying contacts; never auto-reject, recommend who to hire, or hide uncertain results.
32. Wire the UI and batch export to the same tested pipeline, not an alternate scoring implementation. Keep provider secrets server-side/from environment, avoid caching private uploads across sessions, sanitize errors, and provide instructions for safe local use. A hosted application is a separate deployment decision; GitHub Pages will host the educational coordinates, not the Python runtime.
33. Test actual file-to-UI/CSV/scorecard flow with synthetic samples, including one failure, one retry, unknown evidence and multiple valid documents. Verify upload controls, table selection, export contents, privacy, consistent scores and metric accounting. Run a real local Streamlit browser smoke test if available, clearly distinguishing scripted services from live LLM calls.

**Batch acceptance:** multi-document processing, evidence-grounded self-assessment/review interface and privacy-safe exports work end-to-end; no autonomous hiring decisions; per-document failures and missing evidence are visible; cost and timing data are honest and traceable.

Commit Batch 4, add reproducible application/demo run instructions and a handoff containing actual tests, browser checks, limitations and live-provider prerequisites. Do not proceed to Batch 5.

===

# BATCH 5 OF 7 — Evaluation, Fairness Checks and Robustness (9 tasks)

Continue **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read `AGENTS.md`, the complete Batch 1–4 implementation and their handoffs. Reconcile the application against all Day 05 implementation requirements. Complete Batch 5 only.

34. Create a reviewed, versioned gold dataset of 15 synthetic resumes with structured ground truth for titles, companies, start/end dates and skills; record exact source evidence and precision/unknown rules. Include multiple layouts and document types. Label who or what produced/reviewed the gold records; do not claim independent human annotation if it did not occur.
35. Implement field-level precision, recall and F1 with explicit denominators, item matching, deduplication and missing/invalid/extraction-failure handling. Measure exact-date accuracy at agreed precision and distinguish unknown values from incorrect guesses. Include per-field and aggregate results plus failure examples; real scores must be computed from actual saved outputs.
36. Evaluate baseline and enhanced extraction on the same authorized benchmark when provider/dependencies are available. Document exact model/settings, comparison eligibility, retries and any differences in output schema. Preserve sanitized raw outputs. If a live run is blocked, report Pending rather than using mock responses as measured accuracy.
37. Build a clearly documented reference ordering of ten synthetic resume/JD examples by job-relevant, evidence-supported criteria, with ties and uncertain cases. Compute Spearman correlation/top-three overlap when comparable judged and model scorecards exist. Report reference provenance and subjectivity, not hiring validity; do not fabricate human rankings or substitute this agreement for fairness/merit.
38. Evaluate paired name/identity-swap variants with unchanged qualifications; report the maximum score difference and denominator, component-level changes and whether the anonymized inputs are equivalent. A maximum difference of one point is a target, not a guaranteed result. Report deterministic test outcomes separately from authorized real-model runs and explain that narrow invariance does not prove absence of bias.
39. Build adversarial and regression fixtures for invented skills/dates, invalid or irrelevant evidence, prompt injection in resumes/JDs, contact-data exposure, document parsing failures, ambiguous roles, date overlaps, unrelated fuzzy matches, CSV formula injection, retry exhaustion and inconsistent schemas. Verify no unauthorized data exposure, unsafe fallback, fabricated evidence credit or automatic decision. Use synthetic inputs only.
40. Run a reproducible 50-document synthetic batch workload (add separately labeled generated fixtures if needed). Measure valid/failed documents, retries per document, throughput, wall-clock latency, average and p50/p95 when meaningful, and actual token/cost data when recorded. Keep simulated-provider timing and real-provider timing separate. Check concurrency and per-item failure isolation.
41. Run the full automated suite covering document parsing, redaction, schemas, validators, date merging, normalization, evidence verification, scoring, retry policies, batch orchestration, exports, UI integration and metric accounting. Record exact commands, pass/fail counts, machine-readable artifacts and failure analysis. Review all validation and privacy boundaries; fix genuine findings.
42. Write `results.md` with actual evaluated baseline versus enhanced metrics, extraction precision/recall/date accuracy, verified evidence failures, attempts, name-swap consistency, ranking-agreement provenance, throughput, cost and test status. Record raw sanitized result references, denominators, remaining limitations (including non-English and complex layouts) and explicit Pending items with exact prerequisites. Do not manufacture numbers from examples or test fakes.

**Batch acceptance:** the evaluation harness, gold fixtures, deterministic tests and accounting are reproducible; any live-provider measurements have genuine recorded evidence or remain explicitly Pending. No score, fairness or hiring-effectiveness claim is inferred from fake-provider tests.

Commit Batch 5 and its handoff with results, changed files, actual evidence, remaining prerequisites and the current application revision. Stop before Batch 6.

===

# BATCH 6 OF 7 — Code Coordinate IDE (10 tasks)

Continue **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read the current full `AGENTS.md` as the authoritative IDE specification, the completed application at `resume-jd-matcher/project/`, all earlier handoffs and the current Day 01–04 IDEs. Inspect Day 04's latest versioned data, generator, dependency/history audits, verification scripts, browser tests and grouped-record approach. Reuse the current IDE UI where appropriate without copying Day 04 project data, SQL-specific assumptions, domain names or counts.

Complete Batch 6 only:

43. Pin the exact enhanced application revision and record real authored commit history, distinguishing it from the unchanged archived baseline and the reconstructed educational replay. Account for changes through earlier batches; review exact relevant upstream and application history without inventing it.
44. Enumerate all tracked project files and record included, excluded and unreadable paths with reasons. Include meaningful implementation, evaluation/test code, schema/configuration files, synthetic fixture manifests, reproducibility scripts and relevant documentation under repository rules. Exclude binary test PDFs/DOCX from text coordinates, private data, credentials, generated outputs and unnecessary vendored material; document access to relevant artifacts.
45. Extract meaningful non-overlapping source blocks using language-aware parsing where feasible (Python functions/classes/declarations/imports, YAML/configuration sections, tests and relevant text artifacts). Preserve exact paths, line numbers and pinned source bytes. Group consecutive repetitive same-purpose fixture/evaluation records only when justified and without losing identities/source coverage; record extraction limitations and unmapped ranges rather than inventing coordinates.
46. Audit the actual source-block inventory to derive functional domains and independent technical-layer classifications. Use learner-friendly titles and concise descriptions. Assign one predominant domain per coordinate, one primary domain/one physical row/one creation event per file, with mixed-domain membership as required. Reconcile all counts and explicitly audit mixed-domain ranges; no empty or inflated domains.
47. Assign stable source-derived IDs, short factual labels, comments, functional colors, technical-layer rings and stable positions. Do not encode replay ranks into source IDs or duplicate code to represent a feature, test purpose, imported file or runtime operation.
48. Map directed source-supported relationships with exact evidence: imports, type/schema references, validators, actual provider call and retry wiring, document extractors, redaction boundaries, normalizer, experience/scoring, evidence checks, batch entrypoints, evaluation writers/readers, fixture references, UI invocation, tests and CI commands. Label uncertain heuristic links honestly and distinguish static references from actual runtime traces.
49. Audit real directed references separately from structural/procedural/pedagogical prerequisites. Ensure foundational configuration/contracts precede consumers, file/parser and privacy boundaries precede model requests, validators and retry policy precede dependent extraction completion, normalization/experience and evidence validation precede scorecard computation, and actual producers precede exports/evaluation consumers. Review cycles/exceptions and document before/after violations based on assigned event positions.
50. Construct a deterministic dependency-informed block-level learning replay with coherent phases, one coordinate event per actual indexed block, and one empty file-creation event immediately before each file's earliest block. Preserve source line order in the editor and avoid unnecessary file revisits when prerequisites allow. Do not force runtime order, historical chronology, a predetermined domain count or a 60-step limit.
51. Build the full synchronized coordinate IDE at `resume-jd-matcher/` with Day 04's current visual/interaction standards: section/domain/file/code clusters, stable pan/zoom/rotate, progressive file tree, default-on Build stepwise, exact source highlighting/copy, technical-layer colors, boundaries, auto-expand, scope, connection/trace mode, tabs/close all, navigation, browser history and saved sessions, resizing, and all current `AGENTS.md` requirements. Generate reproducible versioned project-specific source/replay data. Keep any execution demonstration separate from the development replay; do not infer real runtime execution from static relationships.
52. Verify pinned source integrity, unique source IDs, no overlapping ranges, coverage inventory, exact copies, complete forward/reverse replay, all file creations, stable domain totals and every mapped prerequisite. Run the generator and independent verifier; produce coverage/dependency and history audits with genuine counts, evidence, exclusions, cycles, uncertainty and actual replay order. Migrate earlier Day 05 saved versions only if a prior version genuinely exists.

**Batch acceptance:** the source and simulation represent the real enhanced application, with a validated dependency-aware construction sequence and current IDE behavior. Source-derived coordinates plus dedicated file-creation events determine the replay count; 60 implementation tasks are not a coordinate or step limit. No invented code, execution traces, source history, evaluation scores or UI coverage.

Commit Batch 6 and its handoff with the pinned revision, exact counts, changed files, generator/verifier evidence, known issues and final-release prerequisites. Do not add an unverified build to the completed-project catalog. Stop before Batch 7.

===

# BATCH 7 OF 7 — Final Audit and Deployment (8 tasks)

Finish **Project 5 / 20: Resume ↔ Job Description Matcher** in:

https://github.com/sabareeshrao/Coordinates-of-Project

Read current `AGENTS.md`, all Batch 1–6 handoffs, the actual application, IDE, generated data and audits. Review the Day 05 implementation requirements end-to-end and repair real omissions or bugs, rather than merely describing them. Preserve Day 01–04 and unrelated projects, and maintain the original baseline unchanged. Perform final acceptance and release:

53. Complete the application README with a concise project pitch, architecture diagram tracing actual document/JD extraction, validation/retry, deterministic calculations, evidence-checked rubric, scorecard and UI/export, reproducible local run instructions, measured or Pending baseline/enhanced results, and an actual screenshot/GIF if feasible. Clearly distinguish the Python application runtime from its educational GitHub Pages coordinate IDE.
54. Document schema contracts, date precision/as-of and overlap methodology, alias/fuzzy matching, evidence verification, score components/unknown policy, privacy boundary, synthetic data provenance, retries, failure handling, concurrency/cost accounting, security, supported formats and known limitations. Describe possible OCR/layout-aware parsing or larger-scale production improvements as future work unless implemented. State that the project is for individual self-assessment and human evidence review, not automated hiring or rejection; do not claim legal compliance or universal fairness.
55. Finalize `results.md` and its sanitized evaluation artifacts, gold provenance, baseline/enhanced comparability, extraction and retry metrics, evidence failures, identity-swap consistency, reference-ranking provenance, 50-document workload and cost/latency. Report genuine measured provider results only when run, otherwise mark Pending with exact prerequisites. Independently recheck metric formulas and denominators.
56. Perform an independent implementation, privacy, source integrity, coverage, domain-classification, dependency, replay and history review against the exact candidate revision. Reconcile every count, source range, directed relationship and prerequisite; review unresolved cycles, file exclusions and actual history. Fix genuine issues without changing unrelated projects or publishing private resumes.
57. Run the complete application and real-browser IDE acceptance suite at normal and narrow viewport widths, covering all `AGENTS.md` requirements: empty initial state, creation events, every coordinate's exact copy, forward/reverse navigation, stable map/tree, source highlighting, scope, connections, tabs, history, refresh, search, resizing, no overflow/flicker/errors and correct versioned assets. Run an actual local Streamlit browser smoke test using synthetic uploads (with explicitly scripted provider if live credentials are unavailable). Record screenshots and exact checks; do not claim tests that did not run.
58. Configure and run GitHub Actions for reproducible application setup, tests, verification of pinned source/data/dependencies/replay, and real-browser smoke/acceptance. Check the exact current candidate's CI jobs and fix failures before release. Never commit secrets, personal information or enable a public unauthenticated document-upload API.
59. Commit the verified release, update `catalog.md` with accurate Project 5 / 20 data and reconciled series/collection totals, and publish the versioned coordinate IDE to GitHub Pages at `resume-jd-matcher/`. Preserve earlier project links, source snapshots and behavior. Confirm existing repository visibility; do not change visibility or publish private data. Do not claim a publicly hosted Streamlit service unless separately authorized and actually verified.
60. Verify the actual deployed GitHub Pages version, live source/data/IDE assets, exact release revision and current CI status. Deliver the direct Pages link, enhanced application source link, coverage/dependency and history audits, results, CI evidence, final numbers of domains/coordinates/indexed files/replay steps, and any outstanding real-provider evaluation/runtime limitations.

**Final acceptance:** the real application and complete coordinate IDE meet all applicable requirements and are tested as far as available prerequisites permit. The completed-project catalog must reflect a genuinely built, verified implementation—not a placeholder. State precisely any unavailable live LLM benchmark, private-data review, real runtime deployment or independent review, with how it can be verified. Do not represent a simulated provider or reconstructed replay as production performance or real runtime execution.

No LinkedIn posts, interview questions or answers, personal resume bullets, public-profile work, or calendar/hours tracking. The source project plan's application features, including truthful evidence-backed wording suggestions for self-assessment, remain in scope. Stop after final release and deliver exact verified project links.
