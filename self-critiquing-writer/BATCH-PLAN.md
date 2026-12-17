# Day 06 — Self-Critiquing Technical Writer — implementation plan

Status: **Batches 01–08 foundation, provider contracts, actual offline LangGraph writer, durable lesson memory, independent judge/calibration pipeline, evaluation harness, local Streamlit app and exact-source Coordinate IDE complete offline** — see [Batch 01 handoff](BATCH-01-HANDOFF.md), [Batch 02 handoff](BATCH-02-HANDOFF.md), [Batch 03 handoff](BATCH-03-HANDOFF.md), [Batch 04 handoff](BATCH-04-HANDOFF.md), [Batch 05 handoff](BATCH-05-HANDOFF.md), [Batch 06 handoff](BATCH-06-HANDOFF.md) [Batch 07 handoff](BATCH-07-HANDOFF.md) and [Batch 08 handoff](BATCH-08-HANDOFF.md). Genuine human calibration and live provider execution remain Pending; Batch 09 release acceptance and catalog publication are not implemented. This plan is not evidence of a finished or released application. The completed-project catalog remains unchanged until acceptance.

## Goal and boundaries

Build a real Python application using LangGraph, LangChain v1, Pydantic, Tavily, a persistent lesson store with embedding-based similarity, matplotlib and Streamlit. An actor researches and drafts developer documentation, a critic supplies rubric scores and grounded issues, and a revisor uses search evidence to improve the answer. A separate lesson extractor persists generalizable rules across tasks. An independent judge evaluates quality; measured results must be distinguished from scripted regression data. Build the source-only Code Coordinate IDE for the final enhanced application in accordance with ../AGENTS.md. Exclude interview/LinkedIn/resume-marketing tasks. Preserve all prior projects and upstream baseline bytes.

Proposed directory: self-critiquing-writer/. No provider credentials, real API expenditure, or human scores assumed. Provider-disabled mode is the default and will use clearly labeled deterministic fixtures. Real evaluation requires explicit provider authorization and ten actual human-scored drafts.

Interpretation of rounds: round 0 is the original draft; at most three revisions (rounds 1–3). Stop after an evaluated draft reaches 8/10, after improvement below 0.3 once a prior score exists (including deterioration), at the revision limit, or on an explicit failure/budget guard. Preserve all attempts and the best eligible draft, with the stopping reason. Critic's score controls the production loop; independent judge never controls it.

## Nine batches — 72 tasks

### Batch 01 — Baseline, research and foundation (01–08)
1. Audit and pin the original Reflection and Reflexion notebooks, licenses, archived history and dependencies. The archival update is [fbcb8a911b626b4373fd4aff9624124e9532987f](https://github.com/langchain-ai/langgraph/commit/fbcb8a911b626b4373fd4aff9624124e9532987f); locate and verify the historical runnable revision before copying.
2. Preserve unmodified baseline artifacts, provenance, hashes and isolated baseline setup; record actual baseline preflight and, only when authorized, execution.
3. Review official current graph/store, model and Tavily docs; document distinctions in NOTES.md.
4. Set up Python package structure, pyproject.toml, uv lock, config and ignored secret/runtime paths.
5. Specify real/offline modes, authorization, allowed benchmark corpus and provider budget limits.
6. Create the 20 technical tasks with unique IDs, target audiences and must-cover requirements; split 01–10 for lesson acquisition and 11–20 for frozen held-out comparison.
7. Write five-criterion rubric with anchors at 3/6/9, scoring rules and human calibration protocol.
8. Add reproducible fixture/validation tests and document completion evidence.
Gate: pinned baseline and licenses accounted for, reproducible locked install, 20 validated tasks and rubric, no provider calls in offline mode.

### Batch 02 — Contracts, providers and grounded evidence (09–16)
9. Define typed Task, Draft, Citation, Evidence, Critique, Issue, Revision, Lesson, RunReport and usage contracts.
10. Enforce exactly five integer rubric scores 1–10; calculate overall as the mean, not an unchecked model claim.
11. Build role-specific model/prompt configuration and constrained structured output validation.
12. Implement explicitly authorized OpenAI/LangChain and offline deterministic adapters behind interfaces.
13. Implement Tavily search wrapper and offline corpus adapter; enforce query/result and time budgets, canonical source IDs, deduplication and failure handling.
14. Create evidence registry, citation validation and source attribution; distinguish retrieved evidence from factual verification.
15. Add bounded retry, token/cost/search-credit accounting, redacted logs, timeout and total budget guards.
16. Test schema rejection, missing/fake sources, malformed replies, search failure, budget exhaustion and no-network mode.
Gate: all provider and evidence contracts pass offline tests; invalid inputs fail visibly.

### Batch 03 — LangGraph actor/critic/revisor loop (17–24)
17. Define graph state and record immutable round history.
18. Implement Actor: topic/audience/must-cover/retrieved lessons, up to 3 initial searches, bounded length and citations.
19. Implement Critic: distinct prompt, rubric anchors, quoted draft evidence for each issue, bounded targeted queries.
20. Validate quoted spans, issues, score arithmetic and query safety; reject invented quotations.
21. Implement search node that grounds revisions in newly retrieved evidence; handle empty or failed queries.
22. Implement Revisor and issue-linked changelog, preservation of valid evidence, length cap and citation checks.
23. Implement conditional graph routing, threshold/diminishing returns/max-three-revisions, guard/failure paths, best-draft selection and stop reasons.
24. Test every path including 3 offline task traces, no exceeding round cap, declining scores, invalid outputs and provider errors.
Gate: real LangGraph execution offline; full auditable draft-critique-search-revision traces and bounded termination.

### Batch 04 — Reflexion lesson memory (25–32)
25. Define persistent lesson schema, provenance, source task/issue IDs, support count and scope.
26. Extract concise generalizable rules from recurring grounded critic issues; reject task-specific answers.
27. Build local persistent JSON store with atomic updates, schema validation and recovery; do not confuse graph checkpoint with cross-task memory.
28. Add swappable embedding interface (online model with authorization, offline deterministic test double).
29. Implement configurable similarity-based deduplication, exact-match consolidation, bounded size and review.
30. Implement top-five relevant lesson retrieval with scores, deterministic ties and actor injection.
31. Add memory ON/OFF, frozen snapshots, namespaces, inspection, review and reset; guard untrusted instructions and personal data in lessons.
32. Test restart persistence, dedupe, relevance, retrieval cap, malicious/invalid lesson rejection, memory-off isolation and ten-task learning trace.
Gate: demonstrated cross-task persisted retrieval, duplicates bounded; offline fixture target 10–20 useful lessons reviewed, not padded.

### Batch 05 — Independent judge and calibration (33–40)
33. Implement judge with separate role, prompt and configurable model, not the in-loop critic.
34. Score same five rubric criteria against task requirements and cited evidence.
35. Record raw scores, rationale, validation, provenance and failure status, with blinded draft order.
36. Create ten-draft human-scoring worksheet and calibration input schema with actual independent human labels.
37. Define agreement metrics (MAE, exact/within-one agreement; rank correlation when meaningful).
38. Compare critic and judge discrepancies, and score quality/cost without using judge output in the writer loop.
39. Add repeatability and order-bias probes; hold out evaluation answers/labels from prompts and lesson extraction.
40. Test judge independence, validation, absent-human-label status and reproducible metrics.
Gate: offline judge pipeline proven and calibration report distinguishes actual labels from Pending.

### Batch 06 — Evaluation and measurement (41–48)
41. Build a reproducible experiment runner, immutable run manifests, output schemas and saved raw round evidence.
42. Experiment 1: score all 20 tasks across round 0 through up to round 3, record observed counts and stop reasons; separate forced-round benchmark from normal early stopping.
43. Compare score lift, per-round gain, variability, negative revisions and acceptance rate. Distinguish critic threshold from judge-based acceptance.
44. Record actual token counts, configured price basis, search/embedding costs and latencies; missing live values remain null/Pending; compare cost per accepted answer against forced-round policy.
45. Train/acquire lessons only on tasks 01–10, freeze store, run held-out 11–20 under memory OFF/ON with otherwise identical conditions and no test-time writes.
46. Report paired first-draft lift, uncertainty and per-task differences (no presumption of improvement).
47. Generate matplotlib score/cost-vs-round chart and memory ablation chart/table; save machine-readable results and results.md.
48. Run deterministic regression and adversarial/failure probes; implement live preflight, authorization and independent arithmetic checks.
Gate: reproducible offline harness and truthful results; only measured live metrics may be reported as real.

### Batch 07 — Local Streamlit app and end-to-end hardening (49–56)
49. Build task/audience/requirements inputs, offline default and memory controls.
50. Display the actual graph's live progress and round history; render safe markdown and linked evidence.
51. Present five-part rubric, critic issue quotes, search queries and revision changelog.
52. Show side-by-side drafts and difflib additions/deletions, score trends, best draft and stop reason.
53. Add lesson retrieval/extraction views, local review/reset and frozen snapshots.
54. Add per-round usage, evaluation report view, download/export and explicit offline/live badges.
55. Handle stale state on configuration changes, failures, cancellation/limits and accessibility/responsive behavior.
56. Test AppTest, real local Chromium at desktop and narrow widths, export correctness, and no accidental real calls.
Gate: actually running Streamlit app and browser evidence, not a mock screenshot.

### Batch 08 — Source Coordinate IDE and replay (57–64)
57. Complete app documentation and tests, pin actual source revision, inventory all tracked files/exclusions.
58. Generate exact meaningful, non-overlapping AST-backed source block ranges and stable IDs; audit fallback parser and coverage.
59. Derive functional domains/technical layers from actual blocks, including mixed files; do not set target counts arbitrarily.
60. Map source-supported dependencies and hard prerequisites, audit history and unresolved references, construct dependency-informed replay.
61. Generate versioned project-specific source/data/artifacts; each file has one empty creation event before first block.
62. Reuse authorized repo IDE infrastructure while preserving mandated layout, exact source, stepwise reveal, color/shape, connections, explorer and navigation behaviors from AGENTS.md.
63. Generate source/dependency/domain coverage and actual Git history; validate all counts, source excerpt copies, replay, migration if applicable, and all IDs.
64. Test deterministic rebuilds, every step forward/backward, scope/layout/selection and actual Chromium acceptance at desktop/narrow widths.
Gate: complete reconciled source-only educational IDE, not a fake runtime or copied project data.

### Batch 09 — Independent release acceptance and publication (65–72)
65. Independent review of all requirements, evidence and baseline hashes, pin and artifact consistency.
66. Re-run locked app tests, all probes and offline benchmark; independently reproduce usage and quality summaries.
67. Run CI with baseline preflight, app tests, browser application smoke, IDE regeneration and exact-source browser tests.
68. Verify UI screenshots and critical controls; fix failures and repeat actual browser tests.
69. Document commands, architecture, rubric, actual results, limitations and live authorization/calibration steps.
70. Publish versioned static IDE to public GitHub Pages; validate assets, pin, final counts and interactions on the deployed version.
71. Update catalog to 6/20 and recompute totals from verified inventory; preserve prior entries and links.
72. Record final acceptance handoff, exact commits, CI, source, audit and public links, with all pending live metrics explicitly identified.
Gate: catalog changes only after real acceptance; no hosted Streamlit claim unless separately deployed and verified.

## Reference starting points
- [Reflection archived example](https://github.com/langchain-ai/langgraph/blob/main/examples/reflection/reflection.ipynb)
- [Reflexion archived example](https://github.com/langchain-ai/langgraph/blob/main/examples/reflexion/reflexion.ipynb)
- [LangGraph cross-thread memory](https://langchain-ai.github.io/langgraph/how-tos/cross-thread-persistence/)
- [Tavily Python SDK](https://github.com/tavily-ai/tavily-python)
- [Repository specification](../AGENTS.md)
- [Day 05 acceptance reference](../resume-jd-matcher/BATCH-07-HANDOFF.md)

No source code, benchmark outcomes or verified application metrics are claimed by this plan.
