# Day 06 — source coverage and dependency audit

Application pin: [03298d98150c4eb1f4dd1ce911319819b236a1f8](https://github.com/sabareeshrao/Coordinates-of-Project/tree/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project). Reconstructed educational replay; **not chronological authoring or runtime execution**.

- 168 tracked files including the project plan/handoffs and actual CI; 88 indexed; 80 excluded; 0 unreadable.
- 1097 source coordinates + 88 empty file creations = **1185 replay events**; 23 populated domains; 26 mixed files.
- 10994 mapped physical lines, 9620/9620 nonblank lines; no overlap or unmapped included ranges.
- 2975 directed source-reference pairs; 3228 separate hard prerequisites; before source-path order: 483 static / 817 hard violations; after: 1 static exceptions / 0 hard violations.
- 1 combined strongly connected components; 1 static pairs deferred to preserve hard constraints; 152 block-level file switches (not an optimum).
- 489 unresolved typed/dynamic/wildcard reference sites, 377 external import sites; see full compressed audit. No complete dynamic call graph.

## Domains

| ID / title | Blocks | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| setup / Project setup | 11 | 6 | 6 | Choose Python, pin the environment and set local configuration. |
| baseline / Original baseline | 28 | 6 | 6 | Verify archived reflection notebooks and their isolated environment without running providers. |
| tasks / Task registry | 53 | 7 | 9 | Pin public technical questions, fixture evidence and exact task scope. |
| contracts / Writer contracts | 56 | 4 | 5 | Validate immutable drafts, critiques, revisions and shared typed records. |
| rubric / Rubric scoring | 22 | 3 | 9 | Calculate five-criterion scores and document the quality standard. |
| evidence / Evidence checks | 59 | 2 | 11 | Validate queries, source identities, citations and quoted excerpts; do not claim factual verification. |
| admission / Provider admission | 69 | 5 | 14 | Authorize exact operations and enforce reviewed models, credentials and safe environment. |
| transports / Provider adapters | 31 | 2 | 5 | Translate requests into structured OpenAI or Tavily operations, or scripted local fixtures. |
| budget / Usage limits | 65 | 2 | 8 | Reserve attempts, tokens, time and cost; reconcile actual or missing usage. |
| prompts / Role prompts | 34 | 1 | 3 | Build distinct actor, critic, revisor, judge and extraction requests and validate wire replies. |
| graph / Writer loop | 60 | 5 | 7 | Compile and run the bounded search-draft-critique-revision graph and keep the best evaluated draft. |
| lesson / Lesson extraction | 55 | 3 | 8 | Accept only generalizable acquisition lessons with grounded provenance and review status. |
| store / Lesson storage | 55 | 2 | 5 | Persist atomic namespaced lesson stores, dedupe, review, freeze, reset and recover snapshots. |
| retrieval / Lesson retrieval | 52 | 4 | 8 | Validate embeddings, select relevant approved lessons and inject them without held-out writes. |
| judge / Independent judge | 90 | 7 | 12 | Create blinded cases and validate independent ratings with separate usage. |
| calibration / Human calibration | 41 | 2 | 4 | Create human-scoring worksheets and compute agreement without inventing labels. |
| experiment / Experiment runner | 64 | 5 | 6 | Pin plans and run normal, forced and frozen memory schedules while preserving raw records. |
| live_eval / Live evaluation | 22 | 1 | 2 | Bind explicit aggregate grants to scheduled writer and judge runs, and block incomplete preflight. |
| metrics / Evaluation metrics | 33 | 3 | 7 | Summarize observed rounds, resource use, acceptance, paired lift and charts. |
| workspace / Local workspace | 80 | 4 | 5 | Configure and observe real writer jobs, enforce cancellation and bind results to input scope. |
| presentation / Writer interface | 31 | 3 | 6 | Display grounded drafts, comparisons, progress, report downloads and accessible local controls. |
| verification / Release checks | 83 | 10 | 11 | Run independent reproducibility audits, network-disabled regressions and CI/browser acceptance. |
| guide / Project guide | 3 | 1 | 1 | Explain local operation, architecture, evidence provenance and limitations. |

Educational assignments, not official package names. Primary files sum to indexed files, overlapping member counts are intentional. File technical layer is independent of node color.

## Technical layers

| Layer | Files | Evidence |
|---|---:|---|
| Automation | 9 | GitHub Actions or executable evaluation/verification tools. |
| Configuration | 6 | Dependency, environment and local service settings. |
| Documentation | 12 | Human-readable project instructions and policy. |
| User interface | 4 | Streamlit entrypoint, worker and safe rendering. |
| Archived baseline | 4 | Isolated upstream archive verification and setup. |
| Data | 4 | Authored task and evidence fixtures; not measured results. |
| Package | 1 | Package-level module declarations and shared setup. |
| Provider integration | 3 | Provider boundary, SDK adapters and provider metering. |
| Evaluation | 7 | Independent scoring, calibration and experimental measurement. |
| Contracts | 7 | Typed models, constraints and structured validators. |
| Testing | 27 | Unit, regression, fixture, independent audit or browser test code. |
| Graph orchestration | 3 | Writer and memory workflow control. |
| Persistence | 1 | Local store and snapshot handling. |

Block kinds: {'config': 38, 'markup': 56, 'import': 72, 'declaration': 236, 'method': 564, 'data': 12, 'type': 119}.

## Extraction and grouping

Python uses AST module import groups, class headers, contiguous same-class fields, individual methods/functions/tests with decorators, top-level declarations or meaningful compound statements. Nested definitions stay within the enclosing source block (the compiled LangGraph is one function, not duplicated per node). Same-line statements merge. Exact comments/whitespace attach to adjacent blocks. JSON uses standard decoder spans; JSONL groups consecutive five authored records within acquisition or held-out split and retains exact IDs. Markdown headings outside code fences, TOML sections, YAML workflow job/step headers, the reviewed browser JavaScript top-level function/declaration starts and simple text settings are conservative, explicitly labeled line-aware fallbacks. No JavaScript compiler or YAML semantic resolver is claimed; all included bytes are embedded exactly. Full audit lists original record IDs, unresolved expressions, static evidence, workflow targets, hard pairs and mixed-domain assignments. Positions are allocated deterministically independent of replay; intentional overview compact/expanded transitions change cluster sizes/positions.
Relative package imports, explicit aliases, uniquely declared wildcard names, typed receivers, inherited local members and reviewed injection sites resolve source-supported links. Unknown dynamic dispatch or external symbols are recorded, not guessed. Artifact producer/consumer prerequisites use actual expression or command evidence; generated outputs are excluded from coordinates. The CI file retains its original repository-relative path; all other indexed paths are project-relative.

## Exclusions (exact pinned access)

- [self-critiquing-writer/BATCH-01-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-01-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-02-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-02-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-03-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-03-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-04-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-04-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-05-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-05-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-06-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-06-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-07-HANDOFF.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-07-HANDOFF.md): Batch planning/handoff record, not enhanced application implementation.
- [self-critiquing-writer/BATCH-PLAN.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/BATCH-PLAN.md): Batch planning/handoff record, not enhanced application implementation.
- [baseline/upstream/LICENSE](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/baseline/upstream/LICENSE): Unmodified archived upstream notebook/license/config; isolated enhanced baseline wrapper and provenance indexed, upstream bytes available separately.
- [baseline/upstream/docs-pyproject.toml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/baseline/upstream/docs-pyproject.toml): Unmodified archived upstream notebook/license/config; isolated enhanced baseline wrapper and provenance indexed, upstream bytes available separately.
- [baseline/upstream/reflection.ipynb](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/baseline/upstream/reflection.ipynb): Unmodified archived upstream notebook/license/config; isolated enhanced baseline wrapper and provenance indexed, upstream bytes available separately.
- [baseline/upstream/reflexion.ipynb](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/baseline/upstream/reflexion.ipynb): Unmodified archived upstream notebook/license/config; isolated enhanced baseline wrapper and provenance indexed, upstream bytes available separately.
- [baseline/uv.lock](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/baseline/uv.lock): Generated dependency resolver lock; the corresponding authored pyproject is indexed; exact lock preserved at Git pin.
- [results/baseline-preflight.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/baseline-preflight.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch01-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch01-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch01-summary.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch01-summary.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch02-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch02-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch02-probe.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch02-probe.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch02-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch02-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-probe.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-probe.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-trace-T01.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-trace-T01.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-trace-T02.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-trace-T02.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch03-trace-T03.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch03-trace-T03.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch04-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch04-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch04-frozen.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch04-frozen.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch04-learning.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch04-learning.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch04-probe.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch04-probe.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch04-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch04-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-blind-mapping.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-blind-mapping.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-calibration.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-calibration.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-cases.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-cases.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-human-label-schema.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-human-label-schema.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-human-labels-template.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-human-labels-template.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-human-worksheet.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-human-worksheet.md): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-judge-primary.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-judge-primary.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-judge-repeat.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-judge-repeat.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-judge-reverse.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-judge-reverse.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-probe.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-probe.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-worksheet.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-worksheet.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch05-writer-runs.jsonl](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch05-writer-runs.jsonl): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-frozen.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-frozen.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-live-preflight.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-live-preflight.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-manifest.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-manifest.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-memory-ablation.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-memory-ablation.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-raw.jsonl.gz](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-raw.jsonl.gz): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-results.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-results.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-results.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-results.md): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-run-index.jsonl.gz](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-run-index.jsonl.gz): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-schemas.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-schemas.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-score-cost.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-score-cost.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch06-timings.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch06-timings.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/browser-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/browser-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-comparison.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-comparison.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-evaluation.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-evaluation.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-experiment.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-experiment.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-frozen.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-frozen.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-input.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-input.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-memory.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-memory.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-result.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-result.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-run.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-run.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/desktop-selected.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/desktop-selected.md): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/independent-browser-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/independent-browser-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/mobile-result.png](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/mobile-result.png): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-browser/mobile-run.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-browser/mobile-run.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-offline-export.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-offline-export.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-probe.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-probe.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-pytest.xml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-pytest.xml): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/batch07-selected.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/batch07-selected.md): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/foundation-audit.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/foundation-audit.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/live-preflight.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/live-preflight.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [results/offline-preflight.json](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/results/offline-preflight.json): Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path.
- [ui/__init__.py](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/ui/__init__.py): Empty package marker contains no meaningful source coordinate.
- [uv.lock](https://github.com/sabareeshrao/Coordinates-of-Project/blob/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project/uv.lock): Generated dependency resolver lock; the corresponding authored pyproject is indexed; exact lock preserved at Git pin.

Ignored private credentials, runtime memory, venvs and caches were not tracked; no untracked input is embedded. The archived upstream source is preserved and separately accessible; only the enhanced app plus its baseline wrapper and provenance are indexed.

## Complete exact range, primary/member and replay inventory

### .github/workflows/self-critiquing-writer.yml
Blob `650a4a98a8cb26e24d5adfb9cb743c90c9440885`; primary **verification**; layer **Automation**; members verification; creation step **1168**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 1169 | config | name | verification |
| 2–7 | 1170 | config | on | verification |
| 8–9 | 1171 | config | permissions | verification |
| 10–10 | 1172 | config | jobs | verification |
| 11–25 | 1173 | config | foundation | verification |
| 26–26 | 1174 | config | actions/checkout@v4 | verification |
| 27–29 | 1175 | config | actions/setup-python@v5 | verification |
| 30–35 | 1176 | config | Install locked independent environments | verification |
| 36–88 | 1177 | config | Run offline regressions and baseline preflight | verification |
| 89–95 | 1178 | config | actions/upload-artifact@v4 | verification |
| 96–108 | 1179 | config | browser | verification |
| 109–109 | 1180 | config | actions/checkout@v4 | verification |
| 110–112 | 1181 | config | actions/setup-python@v5 | verification |
| 113–115 | 1182 | config | actions/setup-node@v4 | verification |
| 116–121 | 1183 | config | Install locked app and real Chromium | verification |
| 122–126 | 1184 | config | Exercise the loopback app and audit browser downloads | verification |
| 127–132 | 1185 | config | actions/upload-artifact@v4 | verification |

### .env.example
Blob `3ed21dbff74f6eacced89d1e3f2e65b63d80758d`; primary **setup**; layer **Configuration**; members setup; creation step **1**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 2 | config | .env.example | setup |

### .gitignore
Blob `78f75dc6a7ae01877fa73d823e78e9c18465ec37`; primary **setup**; layer **Configuration**; members setup; creation step **3**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–17 | 4 | config | .gitignore | setup |

### .python-version
Blob `e4fba2183587225f216eeada4c78dfab6b2e65f5`; primary **setup**; layer **Configuration**; members setup; creation step **5**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 6 | config | .python-version | setup |

### .streamlit/config.toml
Blob `d0d43f8cbade4c515a7d290943ad0d027e2ab804`; primary **setup**; layer **Configuration**; members presentation, setup; creation step **7**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 549 | config | [theme] | presentation |
| 8–14 | 8 | config | [server] | setup |
| 15–17 | 9 | config | [browser] | setup |
| 18–19 | 10 | config | [client] | setup |

### NOTES.md
Blob `df319fa166fdb55800422321fd1a3eb5cd502ab5`; primary **baseline**; layer **Documentation**; members baseline; creation step **837**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 838 | markup | Day 06 research notes | baseline |
| 5–8 | 839 | markup | Reflection compared with Reflexion | baseline |
| 9–22 | 840 | markup | Source-level audit | baseline |
| 23–30 | 841 | markup | Current official reference review | baseline |
| 31–49 | 842 | markup | Dataflow design | baseline |

### README.md
Blob `3db606aa962b4a21f0c171fb2ad0ed54934d6a61`; primary **guide**; layer **Documentation**; members contracts, experiment, graph, guide, judge, retrieval, workspace; creation step **849**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 1165 | markup | Self-Critiquing Technical Writer — Day 06 | guide |
| 7–27 | 1166 | markup | Reproduce the foundation | guide |
| 28–45 | 1167 | markup | Files | guide |
| 46–49 | 850 | markup | Batch 02 — contracts and providers | contracts |
| 50–71 | 1130 | markup | Batch 03 — actual writer loop | graph |
| 72–95 | 1137 | markup | Batch 04 — persistent Reflexion lesson memory | retrieval |
| 96–118 | 1145 | markup | Batch 05 — independent judge and human calibration | judge |
| 119–142 | 1152 | markup | Batch 06 — evaluation and measurement | experiment |
| 143–157 | 1164 | markup | Batch 07 — local Streamlit workspace | workspace |

### app.py
Blob `db751b1b6f45deaea993c7426b19322bb5717244`; primary **workspace**; layer **User interface**; members workspace; creation step **550**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 551 | import | imports | workspace |
| 6–6 | 552 | declaration | ROOT | workspace |
| 7–7 | 553 | declaration | sys.path.insert | workspace |
| 8–17 | 1048 | import | imports | workspace |
| 18–18 | 554 | declaration | st.set_page_config | workspace |
| 19–30 | 555 | declaration | st.markdown | workspace |
| 31–31 | 556 | declaration | TASKS | workspace |
| 32–33 | 992 | declaration | root | workspace |
| 34–40 | 557 | method | restore_inputs | workspace |
| 41–41 | 558 | declaration | if 'task_select' not in st.session_state | workspace |
| 42–42 | 559 | declaration | if 'audience_input' not in st.session_state | workspace |
| 43–43 | 560 | declaration | if 'workspace_job' not in st.session_state | workspace |
| 44–44 | 561 | declaration | if 'namespace' not in st.session_state | workspace |
| 45–45 | 562 | declaration | job | workspace |
| 46–47 | 563 | declaration | busy | workspace |
| 48–93 | 993 | declaration | with st.sidebar | workspace |
| 94–102 | 994 | declaration | try block | workspace |
| 103–111 | 564 | declaration | if job and (spec is None or job.spec.fingerprint != spec.fingerprint) | workspace |
| 112–112 | 565 | declaration | st.title | workspace |
| 113–113 | 566 | declaration | st.caption | workspace |
| 114–115 | 567 | declaration | if mode == 'offline' | workspace |
| 116–116 | 568 | declaration | view | workspace |
| 117–118 | 569 | declaration | if view is None | workspace |
| 119–165 | 1049 | declaration | if view == 'Lesson memory' | workspace |

### baseline/.python-version
Blob `e4fba2183587225f216eeada4c78dfab6b2e65f5`; primary **baseline**; layer **Archived baseline**; members baseline; creation step **18**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 19 | config | baseline/.python-version | baseline |

### baseline/README.md
Blob `f1b8c9cbd1745289c72ecc736422167d648e2683`; primary **baseline**; layer **Documentation**; members baseline; creation step **843**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 844 | markup | Preserved upstream Reflection and Reflexion notebooks | baseline |
| 3–8 | 845 | markup | Provenance | baseline |
| 9–23 | 846 | markup | Baseline environment | baseline |

### baseline/preflight.py
Blob `8da8e568ff2436e62cd0356b661b32e30ba563c1`; primary **baseline**; layer **Archived baseline**; members baseline; creation step **28**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–18 | 29 | import | imports | baseline |
| 19–19 | 30 | declaration | BASE | baseline |
| 20–20 | 31 | declaration | PROVENANCE | baseline |
| 21–21 | 32 | declaration | PIN | baseline |
| 22–30 | 33 | declaration | EXPECTED_BLOBS | baseline |
| 31–35 | 34 | method | deny_network | baseline |
| 36–57 | 35 | method | verify_files | baseline |
| 58–89 | 36 | method | notebook_audit | baseline |
| 90–118 | 37 | method | import_audit | baseline |
| 119–125 | 38 | method | extract_function | baseline |
| 126–158 | 39 | method | verify_original_routing | baseline |
| 159–177 | 40 | method | main | baseline |
| 178–179 | 41 | declaration | entrypoint | baseline |

### baseline/provenance.json
Blob `910c10add77efc744e9657a241260e8cf724b901`; primary **baseline**; layer **Archived baseline**; members baseline; creation step **20**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 21 | config | schema_version metadata | baseline |
| 10–10 | 22 | config | files | baseline |
| 11–39 | 23 | config | files upstream/reflection.ipynb, upstream/reflexion.ipynb, upstream/LICENSE, upstream/docs-pyproject.toml | baseline |
| 40–41 | 24 | config | environment metadata | baseline |

### baseline/pyproject.toml
Blob `e9eee7df3369c1b7cae161aaa0fca9a9cf85ed27`; primary **baseline**; layer **Archived baseline**; members baseline; creation step **25**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–18 | 26 | config | [project] | baseline |
| 19–21 | 27 | config | [tool.uv] | baseline |

### docs/batch02-contracts.md
Blob `4bf8a1fd2d89bb15a6e7410a371aeea37468bda3`; primary **contracts**; layer **Documentation**; members contracts; creation step **851**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 852 | markup | Batch 02 — contracts, providers and grounded evidence | contracts |
| 3–15 | 853 | markup | Implementation and module responsibility | contracts |
| 16–27 | 854 | markup | Operational model | contracts |
| 28–55 | 855 | markup | Reproduce the foundation probe | contracts |
| 56–66 | 856 | markup | Live integration — disabled until operator review | contracts |
| 67–71 | 857 | markup | Usage and failure behavior | contracts |

### docs/batch03-graph.md
Blob `b55f69d8e289a7f0e81fabacc6d1c347fd973c10`; primary **graph**; layer **Documentation**; members graph; creation step **1131**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 1132 | markup | Batch 03 — evidence-grounded writer graph | graph |
| 3–36 | 1133 | markup | Runtime architecture | graph |
| 37–69 | 1134 | markup | Role and evidence flow | graph |
| 70–91 | 1135 | markup | Policy and fallback | graph |
| 92–114 | 1136 | markup | Offline evidence and reproduction | graph |

### docs/batch04-memory.md
Blob `4b7d3c6b84e746a491764508af28e15cb258ad87`; primary **retrieval**; layer **Documentation**; members retrieval; creation step **1138**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–27 | 1139 | markup | Batch 04 — persistent Reflexion lesson memory | retrieval |
| 28–58 | 1140 | markup | Contracts and extraction | retrieval |
| 59–95 | 1141 | markup | Storage, atomic updates and review | retrieval |
| 96–120 | 1142 | markup | Embeddings and budget | retrieval |
| 121–144 | 1143 | markup | Retrieval and isolation | retrieval |
| 145–185 | 1144 | markup | Reproduce and use locally | retrieval |

### docs/batch05-judge.md
Blob `49be5f0e953b6916c007fa17de81f9be1e70bbc4`; primary **judge**; layer **Documentation**; members judge; creation step **1146**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 1147 | markup | Batch 05 — Independent judge architecture and operating guide | judge |
| 3–43 | 1148 | markup | Evaluation boundary | judge |
| 44–77 | 1149 | markup | Human protocol | judge |
| 78–99 | 1150 | markup | Metrics and denominators | judge |
| 100–116 | 1151 | markup | Local checks | judge |

### docs/batch06-evaluation.md
Blob `d075f309664c0784afe52b034b12f9342fc5022e`; primary **experiment**; layer **Documentation**; members experiment; creation step **1153**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 1154 | markup | Batch 06 — Experiment design, evidence and operations | experiment |
| 3–17 | 1155 | markup | Design and run identity | experiment |
| 18–39 | 1156 | markup | Experiment 1: normal vs forced | experiment |
| 40–56 | 1157 | markup | Experiment 2: frozen memory ablation | experiment |
| 57–78 | 1158 | markup | Denominators and uncertainty | experiment |
| 79–100 | 1159 | markup | Usage and monetary semantics | experiment |
| 101–123 | 1160 | markup | Reproduction | experiment |
| 124–157 | 1161 | markup | Live operator path (not executed) | experiment |

### docs/provider-policy.md
Blob `7b46e714eb204383db29a2ac7800e2c922793c7b`; primary **admission**; layer **Documentation**; members admission; creation step **1125**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 1126 | markup | Provider scope and run policy | admission |
| 7–18 | 1127 | markup | Admission contract | admission |
| 19–37 | 1128 | markup | Planned per-task caps (conservative defaults, not actual usage) | admission |
| 38–40 | 1129 | markup | Persistence and evaluation separation | admission |

### evals/README.md
Blob `4f5fbc1c6c67f1d33d78ee4013353247fd63fe41`; primary **tasks**; layer **Documentation**; members tasks; creation step **847**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–30 | 848 | markup | Benchmark tasks — authored synthetic corpus, v1 | tasks |

### evals/corpus.jsonl
Blob `f4dd958fd87b7961d275a273c345467f11e9bc22`; primary **tasks**; layer **Data**; members tasks; creation step **42**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 43 | data | Acquisition T01, T02, T03, T04, T05 | tasks |
| 6–10 | 44 | data | Acquisition T06, T07, T08, T09, T10 | tasks |
| 11–15 | 45 | data | Held-out T11, T12, T13, T14, T15 | tasks |
| 16–20 | 46 | data | Held-out T16, T17, T18, T19, T20 | tasks |

### evals/graph-corpus.jsonl
Blob `3c24769bd62d456a7f77d22d4db532f28b93646b`; primary **tasks**; layer **Data**; members tasks; creation step **47**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 48 | data | Acquisition T01, T02, T03, T04, T05 | tasks |
| 6–10 | 49 | data | Acquisition T06, T07, T08, T09, T10 | tasks |
| 11–15 | 50 | data | Held-out T11, T12, T13, T14, T15 | tasks |
| 16–20 | 51 | data | Held-out T16, T17, T18, T19, T20 | tasks |

### evals/manifest.json
Blob `0b2f5b1b1293c3f18da89ebbeb616c71dc4c0436`; primary **tasks**; layer **Data**; members tasks; creation step **52**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 53 | config | schema_version metadata | tasks |
| 5–26 | 54 | config | task_fingerprints | tasks |
| 27–28 | 55 | config | tasks_sha256 metadata | tasks |

### evals/tasks.jsonl
Blob `f8e3001ec1c4299630b64652bc9521d6237abc47`; primary **tasks**; layer **Data**; members tasks; creation step **56**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 57 | data | Acquisition T01, T02, T03, T04, T05 | tasks |
| 6–10 | 58 | data | Acquisition T06, T07, T08, T09, T10 | tasks |
| 11–15 | 59 | data | Held-out T11, T12, T13, T14, T15 | tasks |
| 16–20 | 60 | data | Held-out T16, T17, T18, T19, T20 | tasks |

### pyproject.toml
Blob `6fa53696c0199e1a3e766783fc77de6204ab749c`; primary **setup**; layer **Configuration**; members setup; creation step **11**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 12 | config | [project] | setup |
| 15–16 | 13 | config | [dependency-groups] | setup |
| 17–18 | 14 | config | [tool.uv] | setup |
| 19–22 | 15 | config | [tool.pytest.ini_options] | setup |

### results.md
Blob `437b7b7075d66635b7536fe7c8e074bca2a12a38`; primary **metrics**; layer **Documentation**; members metrics; creation step **1162**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–33 | 1163 | markup | Day 06 — Self-Critiquing Technical Writer results | metrics |

### rubric.md
Blob `bfa61d96ff260e5e6fa7eac07701b516e491757e`; primary **rubric**; layer **Documentation**; members rubric; creation step **858**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 859 | markup | Day 06 shared technical-writing rubric (version 1) | rubric |
| 15–23 | 862 | markup | Critique and stopping rules | rubric |
| 24–32 | 863 | markup | Human calibration protocol (planned for Batch 05) | rubric |

### src/technical_writer/__init__.py
Blob `87489a7480ef71b13370b8da87c6664bdac5ff24`; primary **setup**; layer **Package**; members setup; creation step **16**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 17 | declaration | src/technical_writer/__init__.py | setup |

### src/technical_writer/budget.py
Blob `522322e9710249031b936b39346ea1e40988adeb`; primary **budget**; layer **Provider integration**; members admission, budget, transports; creation step **182**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 183 | import | imports | budget |
| 13–15 | 193 | type | BudgetError | budget |
| 16–16 | 191 | type | ProviderFailure | transports |
| 17–24 | 192 | method | ProviderFailure.__init__ | transports |
| 25–25 | 184 | type | ModelSpec | admission |
| 26–30 | 185 | declaration | ModelSpec.fields | admission |
| 31–31 | 186 | type | RolePlan | admission |
| 32–33 | 187 | declaration | RolePlan.fields | admission |
| 34–39 | 188 | method | RolePlan.unique_roles | admission |
| 40–42 | 189 | method | RolePlan.for_role | admission |
| 43–47 | 190 | method | RolePlan.offline | admission |
| 48–48 | 194 | type | ModelRate | budget |
| 49–52 | 195 | declaration | ModelRate.fields | budget |
| 53–53 | 196 | type | EmbeddingRate | budget |
| 54–56 | 197 | declaration | EmbeddingRate.fields | budget |
| 57–58 | 198 | type | PriceBook | budget |
| 59–65 | 199 | declaration | PriceBook.fields | budget |
| 66–79 | 200 | method | PriceBook.validate_sources | budget |
| 80–86 | 201 | method | PriceBook.validate_current | budget |
| 87–104 | 202 | method | PriceBook.cost | budget |
| 105–107 | 203 | method | add_units | budget |
| 108–110 | 204 | method | bounded_by | budget |
| 111–112 | 205 | type | Reservation | budget |
| 113–123 | 206 | declaration | Reservation.fields | budget |
| 124–131 | 207 | type | UsageLedger | budget |
| 132–149 | 208 | method | UsageLedger.__init__ | budget |
| 150–153 | 209 | method | UsageLedger.remaining | budget |
| 154–190 | 210 | method | UsageLedger.reserve | budget |
| 191–224 | 211 | method | UsageLedger.finish | budget |
| 225–236 | 212 | method | UsageLedger.summary | budget |

### src/technical_writer/calibration.py
Blob `68bd8fce4164965e1e66b19383e3b06ea8b2de70`; primary **calibration**; layer **Evaluation**; members calibration; creation step **873**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–24 | 874 | import | imports | calibration |
| 25–25 | 875 | type | CalibrationWorksheet | calibration |
| 26–32 | 876 | declaration | CalibrationWorksheet.fields | calibration |
| 33–42 | 877 | method | CalibrationWorksheet.integrity | calibration |
| 43–43 | 878 | type | HumanLabel | calibration |
| 44–54 | 879 | declaration | HumanLabel.fields | calibration |
| 55–60 | 880 | method | HumanLabel.explicit_true | calibration |
| 61–71 | 881 | method | HumanLabel.integrity | calibration |
| 72–72 | 882 | type | HumanLabelSet | calibration |
| 73–75 | 883 | declaration | HumanLabelSet.fields | calibration |
| 76–82 | 884 | method | HumanLabelSet.integrity | calibration |
| 83–92 | 885 | method | blank_labels | calibration |
| 93–118 | 888 | method | read_human_labels | calibration |
| 119–127 | 886 | method | _public_context | calibration |
| 128–138 | 887 | method | validate_labels | calibration |
| 139–149 | 889 | method | validate_rating | calibration |
| 150–150 | 890 | type | AgreementMetrics | calibration |
| 151–163 | 891 | declaration | AgreementMetrics.fields | calibration |
| 164–177 | 892 | method | _ranks | calibration |
| 178–189 | 893 | method | _spearman | calibration |
| 190–209 | 894 | method | agreement | calibration |
| 210–210 | 899 | type | CalibrationReport | calibration |
| 211–219 | 900 | declaration | CalibrationReport.fields | calibration |
| 220–243 | 901 | method | calibrate | calibration |
| 244–263 | 902 | method | render_worksheet | calibration |

### src/technical_writer/contracts.py
Blob `f22f443c79f415dafcaecc748c071b00936aa670`; primary **contracts**; layer **Contracts**; members budget, contracts, evidence, graph, judge, lesson, rubric; creation step **94**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 95 | import | imports | contracts |
| 15–15 | 96 | declaration | Task | contracts |
| 16–16 | 129 | declaration | Criterion | rubric |
| 17–17 | 97 | declaration | Role | contracts |
| 18–18 | 98 | declaration | Mode | contracts |
| 19–19 | 99 | declaration | Round | contracts |
| 20–20 | 131 | declaration | Score | rubric |
| 21–21 | 100 | declaration | Digest | contracts |
| 22–22 | 138 | declaration | SourceId | evidence |
| 23–23 | 139 | declaration | EvidenceId | evidence |
| 24–24 | 101 | declaration | IssueId | contracts |
| 25–25 | 102 | declaration | TaskId | contracts |
| 26–28 | 103 | declaration | T | contracts |
| 29–33 | 104 | method | as_tuple | contracts |
| 34–36 | 105 | declaration | Seq | contracts |
| 37–42 | 106 | method | digest | contracts |
| 43–50 | 107 | method | checked_text | contracts |
| 51–51 | 108 | type | Contract | contracts |
| 52–54 | 109 | declaration | Contract.fields | contracts |
| 55–55 | 132 | type | RubricScores | rubric |
| 56–61 | 136 | declaration | RubricScores.fields | rubric |
| 62–66 | 137 | method | RubricScores.overall | rubric |
| 67–67 | 140 | type | Evidence | evidence |
| 68–76 | 141 | declaration | Evidence.fields | evidence |
| 77–88 | 142 | method | Evidence.integrity | evidence |
| 89–89 | 143 | type | Citation | evidence |
| 90–92 | 146 | declaration | Citation.fields | evidence |
| 93–98 | 147 | method | Citation.check_quote | evidence |
| 99–99 | 110 | type | Claim | contracts |
| 100–102 | 144 | declaration | Claim.fields | contracts |
| 103–107 | 111 | method | Claim.check_claim | contracts |
| 108–114 | 145 | method | Claim.unique_citations | contracts |
| 115–115 | 112 | type | Draft | contracts |
| 116–120 | 113 | declaration | Draft.fields | contracts |
| 121–125 | 114 | method | Draft.check_title | contracts |
| 126–129 | 115 | method | Draft.body | contracts |
| 130–134 | 116 | method | Draft.word_count | contracts |
| 135–139 | 117 | method | Draft.fingerprint | contracts |
| 140–140 | 118 | type | Issue | contracts |
| 141–147 | 130 | declaration | Issue.fields | contracts |
| 148–152 | 119 | method | Issue.check_quote | contracts |
| 153–157 | 120 | method | Issue.check_description | contracts |
| 158–163 | 121 | method | Issue.check_requirement | contracts |
| 164–164 | 122 | type | Critique | contracts |
| 165–171 | 133 | declaration | Critique.fields | contracts |
| 172–183 | 134 | method | Critique.consistent_ids | contracts |
| 184–188 | 135 | method | Critique.overall | contracts |
| 189–189 | 123 | type | FixRecord | contracts |
| 190–192 | 124 | declaration | FixRecord.fields | contracts |
| 193–198 | 125 | method | FixRecord.check_description | contracts |
| 199–199 | 126 | type | Revision | contracts |
| 200–203 | 127 | declaration | Revision.fields | contracts |
| 204–210 | 128 | method | Revision.valid_revision | contracts |
| 211–211 | 224 | type | Lesson | lesson |
| 212–218 | 225 | declaration | Lesson.fields | lesson |
| 219–231 | 226 | method | Lesson.valid_lesson | lesson |
| 232–232 | 304 | type | JudgeAssessment | judge |
| 233–236 | 361 | declaration | JudgeAssessment.fields | judge |
| 237–242 | 362 | method | JudgeAssessment.check_rationale | judge |
| 243–243 | 176 | type | Units | budget |
| 244–249 | 177 | declaration | Units.fields | budget |
| 250–250 | 178 | type | UsageEntry | budget |
| 251–264 | 179 | declaration | UsageEntry.fields | budget |
| 265–265 | 180 | type | UsageSummary | budget |
| 266–281 | 181 | declaration | UsageSummary.fields | budget |
| 282–282 | 215 | type | RunReport | graph |
| 283–292 | 216 | declaration | RunReport.fields | graph |
| 293–311 | 217 | method | RunReport.consistency | graph |

### src/technical_writer/embeddings.py
Blob `bb24195ff9abcbbafc27208dff73f6343e1acef7`; primary **retrieval**; layer **Provider integration**; members retrieval, transports; creation step **254**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 255 | import | imports | retrieval |
| 13–13 | 258 | type | EmbeddingSpec | retrieval |
| 14–16 | 259 | declaration | EmbeddingSpec.fields | retrieval |
| 17–24 | 260 | method | EmbeddingSpec.size | retrieval |
| 25–29 | 261 | method | EmbeddingSpec.mode | retrieval |
| 30–33 | 262 | method | task_query | retrieval |
| 34–34 | 263 | type | EmbeddingRequest | retrieval |
| 35–39 | 264 | declaration | EmbeddingRequest.fields | retrieval |
| 40–52 | 265 | method | EmbeddingRequest.scope | retrieval |
| 53–59 | 266 | method | embedding_fingerprint | retrieval |
| 60–70 | 267 | method | vector_checked | retrieval |
| 71–77 | 268 | method | cosine | retrieval |
| 78–83 | 295 | method | validate_batch | retrieval |
| 84–85 | 296 | declaration | _STOP | retrieval |
| 86–87 | 297 | type | OfflineEmbeddings | retrieval |
| 88–103 | 469 | method | OfflineEmbeddings.embed | retrieval |
| 104–105 | 256 | type | _OpenAIEmbeddings | transports |
| 106–111 | 257 | method | _OpenAIEmbeddings.__init__ | transports |
| 112–131 | 428 | method | _OpenAIEmbeddings.embed | transports |

### src/technical_writer/evidence.py
Blob `e91e2adc00eb3eb593bfc27d8f1c5466a4b0ac14`; primary **evidence**; layer **Contracts**; members evidence; creation step **148**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 149 | import | imports | evidence |
| 8–12 | 150 | type | GroundingError | evidence |
| 13–23 | 151 | declaration | _UNSAFE | evidence |
| 24–27 | 152 | method | safe_content | evidence |
| 28–33 | 153 | method | safe_draft_text | evidence |
| 34–43 | 154 | method | validate_query | evidence |
| 44–75 | 155 | method | canonical_url | evidence |
| 76–92 | 156 | method | make_evidence | evidence |
| 93–95 | 157 | type | EvidenceRegistry | evidence |
| 96–100 | 158 | method | EvidenceRegistry.__init__ | evidence |
| 101–116 | 159 | method | EvidenceRegistry.add | evidence |
| 117–120 | 160 | method | EvidenceRegistry.records | evidence |
| 121–128 | 161 | method | EvidenceRegistry.lookup | evidence |
| 129–141 | 162 | method | EvidenceRegistry.validate_draft | evidence |
| 142–155 | 163 | method | EvidenceRegistry.attribution | evidence |

### src/technical_writer/experiment.py
Blob `37180503ba8e6444a3bfd1f587831c5348473d8e`; primary **experiment**; layer **Evaluation**; members experiment, judge, metrics, verification; creation step **909**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–22 | 910 | import | imports | experiment |
| 23–23 | 914 | declaration | Arm | experiment |
| 24–24 | 915 | declaration | ARMS | experiment |
| 25–27 | 916 | declaration | SEED | experiment |
| 28–28 | 917 | type | SourcePin | experiment |
| 29–32 | 918 | declaration | SourcePin.fields | experiment |
| 33–40 | 1019 | method | source_pins | verification |
| 41–41 | 919 | type | Slot | experiment |
| 42–45 | 920 | declaration | Slot.fields | experiment |
| 46–50 | 921 | method | Slot.key | experiment |
| 51–67 | 922 | method | slots | experiment |
| 68–68 | 923 | type | ExperimentPlan | experiment |
| 69–82 | 924 | declaration | ExperimentPlan.fields | experiment |
| 83–103 | 1020 | method | ExperimentPlan.integrity | experiment |
| 104–108 | 925 | method | ExperimentPlan.fingerprint | experiment |
| 109–114 | 1021 | method | make_offline_plan | experiment |
| 115–115 | 926 | type | RunManifest | experiment |
| 116–123 | 927 | declaration | RunManifest.fields | experiment |
| 124–131 | 928 | method | RunManifest.integrity | experiment |
| 132–136 | 929 | method | RunManifest.fingerprint | experiment |
| 137–137 | 911 | type | ScoredDraft | judge |
| 138–141 | 912 | declaration | ScoredDraft.fields | judge |
| 142–149 | 913 | method | ScoredDraft.integrity | judge |
| 150–150 | 930 | type | RawRun | experiment |
| 151–158 | 931 | declaration | RawRun.fields | experiment |
| 159–190 | 932 | method | RawRun.integrity | experiment |
| 191–195 | 937 | method | RawRun.stable_digest | experiment |
| 196–205 | 936 | method | stable_projection | metrics |
| 206–248 | 933 | method | evaluate_run | experiment |
| 249–274 | 1022 | method | run_offline_experiment | experiment |
| 275–281 | 934 | method | write_raw | experiment |
| 282–284 | 935 | method | read_raw | experiment |

### src/technical_writer/experiment_charts.py
Blob `82f18153035cfe436b03b537b2d0a6d4283314b7`; primary **metrics**; layer **Evaluation**; members metrics; creation step **537**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 538 | import | imports | metrics |
| 4–4 | 539 | declaration | matplotlib.use | metrics |
| 5–6 | 540 | import | imports | metrics |
| 7–9 | 541 | declaration | COLORS | metrics |
| 10–69 | 1043 | method | write_charts | metrics |

### src/technical_writer/experiment_fixtures.py
Blob `5d48302194837437d9107cb23ebb431eb17fa0da`; primary **experiment**; layer **Testing**; members experiment; creation step **513**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 514 | import | imports | experiment |
| 10–12 | 515 | declaration | TRAJECTORIES | experiment |
| 13–13 | 516 | type | ExperimentOfflineModels | experiment |
| 14–34 | 529 | method | ExperimentOfflineModels.complete | experiment |

### src/technical_writer/experiment_live.py
Blob `99c2b0a96c2f4a696b4ecfa55339a4202f29f10d`; primary **live_eval**; layer **Evaluation**; members admission, judge, live_eval; creation step **1023**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–21 | 1024 | import | imports | live_eval |
| 22–30 | 1029 | method | make_live_plan | live_eval |
| 31–31 | 1027 | type | JudgeGrant | judge |
| 32–36 | 1028 | declaration | JudgeGrant.fields | judge |
| 37–37 | 1030 | type | ArmGrant | live_eval |
| 38–42 | 1031 | declaration | ArmGrant.fields | live_eval |
| 43–48 | 1032 | method | ArmGrant.integrity | live_eval |
| 49–53 | 1033 | method | ArmGrant.max_cents | live_eval |
| 54–54 | 1034 | type | ExperimentAuthorization | live_eval |
| 55–59 | 1035 | declaration | ExperimentAuthorization.fields | live_eval |
| 60–65 | 1036 | method | ExperimentAuthorization.explicit_true | live_eval |
| 66–72 | 1037 | method | ExperimentAuthorization.integrity | live_eval |
| 73–77 | 1025 | method | settings_for | admission |
| 78–83 | 1026 | method | approval_matches | admission |
| 84–131 | 1038 | method | live_preflight | live_eval |
| 132–138 | 1039 | type | LiveExperimentSession | live_eval |
| 139–150 | 1040 | method | LiveExperimentSession.__init__ | live_eval |
| 151–199 | 1041 | method | LiveExperimentSession.execute_next | live_eval |

### src/technical_writer/experiment_metrics.py
Blob `c3ca5a694b879d53a42f79d2a8ef2b93c1ede973`; primary **metrics**; layer **Evaluation**; members metrics; creation step **938**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 939 | import | imports | metrics |
| 11–14 | 940 | method | avg | metrics |
| 15–21 | 941 | method | distribution | metrics |
| 22–28 | 942 | method | scores | metrics |
| 29–33 | 943 | method | unit_totals | metrics |
| 34–58 | 944 | method | usage | metrics |
| 59–62 | 945 | method | judge_entries | metrics |
| 63–67 | 946 | method | round_entries | metrics |
| 68–72 | 947 | method | nonround_entries | metrics |
| 73–94 | 948 | method | per_run_row | metrics |
| 95–103 | 949 | method | paired_lifts | metrics |
| 104–162 | 950 | method | arm_metrics | metrics |
| 163–173 | 951 | method | bootstrap | metrics |
| 174–198 | 952 | method | memory_ablation | metrics |
| 199–228 | 1042 | method | summarize | metrics |
| 229–237 | 953 | method | timing_report | metrics |

### src/technical_writer/fixtures.py
Blob `c2ae6c71e570d9718b7d367c7209f426df785864`; primary **transports**; layer **Testing**; members tasks, transports; creation step **331**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 332 | import | imports | transports |
| 9–9 | 333 | declaration | CORPUS_SHA256 | transports |
| 10–11 | 336 | declaration | SCORES | transports |
| 12–25 | 334 | method | load_corpus | tasks |
| 26–31 | 335 | method | search_fixture | tasks |
| 32–52 | 338 | method | model_fixture | transports |

### src/technical_writer/graph.py
Blob `2c046450e2f190c3099dca3f6cb63b96afe1b377`; primary **graph**; layer **Graph orchestration**; members evidence, graph, rubric; creation step **436**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–23 | 437 | import | imports | graph |
| 24–24 | 442 | declaration | StopReason | graph |
| 25–25 | 444 | declaration | WriterPolicy | graph |
| 26–28 | 445 | declaration | Stage | graph |
| 29–29 | 446 | type | SearchTrace | graph |
| 30–40 | 447 | declaration | SearchTrace.fields | graph |
| 41–41 | 448 | type | NodeTrace | graph |
| 42–48 | 449 | declaration | NodeTrace.fields | graph |
| 49–49 | 439 | type | Attribution | evidence |
| 50–60 | 440 | declaration | Attribution.fields | evidence |
| 61–61 | 450 | type | RoundHistory | graph |
| 62–68 | 451 | declaration | RoundHistory.fields | graph |
| 69–69 | 452 | type | GraphResult | graph |
| 70–78 | 453 | declaration | GraphResult.fields | graph |
| 79–93 | 454 | method | GraphResult.matched_history | graph |
| 94–99 | 455 | method | GraphResult.selected_draft | graph |
| 100–100 | 456 | type | GraphState | graph |
| 101–114 | 457 | declaration | GraphState.fields | graph |
| 115–128 | 443 | method | score_stop | rubric |
| 129–133 | 438 | method | best_round | rubric |
| 134–138 | 458 | method | initial_queries | graph |
| 139–148 | 459 | method | _fault | graph |
| 149–162 | 441 | method | _check_preservation | evidence |
| 163–305 | 460 | method | compile_writer | graph |
| 306–333 | 461 | method | run_writer | graph |
| 334–337 | 520 | method | run_offline | graph |

### src/technical_writer/graph_fixtures.py
Blob `bafde00bd2406fef3d3b17545c1f042ef46083d4`; primary **graph**; layer **Testing**; members evidence, graph, tasks; creation step **343**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 344 | import | imports | graph |
| 15–17 | 346 | declaration | GRAPH_CORPUS_SHA256 | graph |
| 18–33 | 347 | method | load_graph_corpus | tasks |
| 34–34 | 345 | type | GraphOfflineSearch | evidence |
| 35–45 | 412 | method | GraphOfflineSearch.search | evidence |
| 46–46 | 348 | type | GraphOfflineModels | graph |
| 47–72 | 462 | method | GraphOfflineModels.complete | graph |

### src/technical_writer/judge.py
Blob `99446dbdefcf313dc7aae79a120c1a34e6fa27e1`; primary **judge**; layer **Evaluation**; members admission, judge, rubric; creation step **484**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–18 | 485 | import | imports | judge |
| 19–19 | 864 | declaration | RUBRIC_SHA256 | rubric |
| 20–20 | 487 | declaration | CaseId | judge |
| 21–23 | 488 | declaration | Status | judge |
| 24–24 | 489 | type | PublicCase | judge |
| 25–31 | 865 | declaration | PublicCase.fields | judge |
| 32–64 | 866 | method | PublicCase.integrity | judge |
| 65–69 | 867 | method | PublicCase.body | judge |
| 70–70 | 490 | type | CaseMapping | judge |
| 71–82 | 491 | declaration | CaseMapping.fields | judge |
| 83–83 | 492 | type | PreparedCase | judge |
| 84–88 | 493 | declaration | PreparedCase.fields | judge |
| 89–97 | 494 | method | PreparedCase.integrity | judge |
| 98–98 | 495 | type | JudgeRating | judge |
| 99–112 | 868 | declaration | JudgeRating.fields | judge |
| 113–123 | 869 | method | JudgeRating.integrity | judge |
| 124–128 | 870 | method | judge_configuration_digest | judge |
| 129–129 | 496 | type | JudgeRecord | judge |
| 130–133 | 497 | declaration | JudgeRecord.fields | judge |
| 134–148 | 871 | method | JudgeRecord.integrity | judge |
| 149–180 | 498 | method | prepare_case | judge |
| 181–186 | 499 | method | blinded_order | judge |
| 187–190 | 486 | method | default_judge_spec | admission |
| 191–215 | 528 | method | _judge_gateway | judge |
| 216–248 | 872 | method | evaluate_case | judge |

### src/technical_writer/judge_contracts.py
Blob `21f9f2394fe67418a9b2dabd1a80b165e67a6e9f`; primary **judge**; layer **Contracts**; members judge; creation step **363**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 364 | import | imports | judge |
| 9–9 | 365 | declaration | JUDGE_PROTOCOL | judge |
| 10–12 | 375 | declaration | RUBRIC_VERSION | judge |
| 13–13 | 376 | type | CriterionNote | judge |
| 14–20 | 377 | declaration | CriterionNote.fields | judge |
| 21–36 | 378 | method | CriterionNote.integrity | judge |
| 37–37 | 379 | type | IndependentAssessment | judge |
| 38–42 | 380 | declaration | IndependentAssessment.fields | judge |
| 43–52 | 381 | method | IndependentAssessment.integrity | judge |
| 53–62 | 382 | method | validate_notes | judge |
| 63–68 | 383 | method | validate_assessment | judge |

### src/technical_writer/judge_fixtures.py
Blob `c5b5f61c1d49b99fe1280bbcb484f1ac47ca8f61`; primary **judge**; layer **Testing**; members judge; creation step **480**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 481 | import | imports | judge |
| 6–6 | 482 | type | IndependentOfflineJudge | judge |
| 7–26 | 483 | method | IndependentOfflineJudge.complete | judge |

### src/technical_writer/judge_metrics.py
Blob `d5596ff08d879ccc19601852fcdb2734509b69cc`; primary **judge**; layer **Evaluation**; members calibration, judge; creation step **895**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 896 | import | imports | judge |
| 7–46 | 898 | method | compare_cases | calibration |
| 47–68 | 897 | method | compare_passes | judge |

### src/technical_writer/lesson_extraction.py
Blob `7dae0d9d72953bc477524e7b5bb91339a0ac3e25`; primary **lesson**; layer **Graph orchestration**; members lesson; creation step **463**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 464 | import | imports | lesson |
| 13–13 | 465 | type | ExtractionResult | lesson |
| 14–18 | 466 | declaration | ExtractionResult.fields | lesson |
| 19–75 | 467 | method | extract_lessons | lesson |

### src/technical_writer/lesson_schema.py
Blob `7dbac0349fe60d81452b1961c58589d2d778eff7`; primary **lesson**; layer **Contracts**; members lesson; creation step **227**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 228 | import | imports | lesson |
| 11–11 | 229 | declaration | Scope | lesson |
| 12–12 | 230 | declaration | Origin | lesson |
| 13–15 | 231 | declaration | ReviewStatus | lesson |
| 16–21 | 232 | declaration | _BAD | lesson |
| 22–24 | 233 | declaration | _START | lesson |
| 25–30 | 234 | declaration | _WRITING | lesson |
| 31–34 | 235 | method | normalized_rule | lesson |
| 35–44 | 236 | method | validate_rule | lesson |
| 45–45 | 237 | type | IssueSource | lesson |
| 46–54 | 238 | declaration | IssueSource.fields | lesson |
| 55–62 | 239 | method | IssueSource.acquisition_only | lesson |
| 63–63 | 240 | type | Candidate | lesson |
| 64–68 | 241 | declaration | Candidate.fields | lesson |
| 69–84 | 242 | method | Candidate.integrity | lesson |
| 85–89 | 243 | method | Candidate.fingerprint | lesson |
| 90–90 | 244 | type | Review | lesson |
| 91–94 | 245 | declaration | Review.fields | lesson |
| 95–108 | 246 | method | Review.integrity | lesson |
| 109–112 | 247 | method | memory_id | lesson |
| 113–113 | 248 | type | StoredLesson | lesson |
| 114–122 | 249 | declaration | StoredLesson.fields | lesson |
| 123–141 | 251 | method | StoredLesson.integrity | lesson |
| 142–145 | 250 | method | StoredLesson.source_task_ids | lesson |
| 146–154 | 252 | method | StoredLesson.as_lesson | lesson |
| 155–163 | 253 | method | validate_injected_lesson | lesson |

### src/technical_writer/memory.py
Blob `af6575e8f492dad15b1f10d476fb0221b79345dd`; primary **retrieval**; layer **Graph orchestration**; members retrieval; creation step **470**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–17 | 471 | import | imports | retrieval |
| 18–18 | 472 | type | RetrievedLesson | retrieval |
| 19–24 | 473 | declaration | RetrievedLesson.fields | retrieval |
| 25–25 | 474 | type | MemoryRun | retrieval |
| 26–35 | 475 | declaration | MemoryRun.fields | retrieval |
| 36–47 | 476 | method | MemoryRun.integrity | retrieval |
| 48–64 | 478 | method | retrieve | retrieval |
| 65–122 | 479 | method | run_with_memory | retrieval |
| 123–126 | 524 | method | run_memory_offline | retrieval |

### src/technical_writer/memory_fixtures.py
Blob `db505ea9c20e93467b127996ef477866cc04712b`; primary **lesson**; layer **Testing**; members lesson; creation step **349**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 350 | import | imports | lesson |
| 11–22 | 351 | declaration | FAMILY_RULES | lesson |
| 23–29 | 352 | declaration | GLOBAL_RULES | lesson |
| 30–33 | 353 | method | fixture_rules | lesson |
| 34–46 | 354 | method | fixture_review | lesson |
| 47–47 | 355 | type | MemoryOfflineModels | lesson |
| 48–64 | 468 | method | MemoryOfflineModels.complete | lesson |

### src/technical_writer/memory_store.py
Blob `3e28e67d243ac7d9e583e80be499d79885ed4a35`; primary **store**; layer **Persistence**; members store; creation step **269**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–15 | 270 | import | imports | store |
| 16–17 | 271 | declaration | MAX_STORE_BYTES | store |
| 18–18 | 272 | type | StoreError | store |
| 19–20 | 273 | declaration | StoreError.Pass statement | store |
| 21–21 | 274 | type | MemoryConfig | store |
| 22–28 | 275 | declaration | MemoryConfig.fields | store |
| 29–29 | 276 | type | MemorySnapshot | store |
| 30–34 | 277 | declaration | MemorySnapshot.fields | store |
| 35–51 | 278 | method | MemorySnapshot.integrity | store |
| 52–56 | 279 | method | MemorySnapshot.fingerprint | store |
| 57–57 | 280 | type | UpdateResult | store |
| 58–63 | 281 | declaration | UpdateResult.fields | store |
| 64–84 | 282 | method | _read | store |
| 85–92 | 283 | method | _packed | store |
| 93–106 | 284 | method | _atomic | store |
| 107–107 | 285 | type | JsonLessonStore | store |
| 108–114 | 286 | method | JsonLessonStore.__init__ | store |
| 115–135 | 287 | method | JsonLessonStore._locked | store |
| 136–142 | 288 | method | JsonLessonStore.inspect | store |
| 143–152 | 289 | method | JsonLessonStore._save | store |
| 153–165 | 290 | method | JsonLessonStore.recover | store |
| 166–214 | 360 | method | JsonLessonStore.upsert | store |
| 215–237 | 291 | method | JsonLessonStore.review | store |
| 238–244 | 292 | method | JsonLessonStore.reset | store |
| 245–256 | 293 | method | JsonLessonStore.freeze | store |
| 257–262 | 294 | method | JsonLessonStore.read_frozen | store |

### src/technical_writer/preflight.py
Blob `e23beeaa75c5f3e892212ab19e5cf8e15bc986ec`; primary **admission**; layer **Automation**; members admission; creation step **172**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 173 | import | imports | admission |
| 10–32 | 174 | method | main | admission |
| 33–34 | 175 | declaration | entrypoint | admission |

### src/technical_writer/prompts.py
Blob `64952d33ae3d2e32f6110a3eefcbb6c7cc017fc6`; primary **prompts**; layer **Contracts**; members evidence, judge, lesson, prompts; creation step **305**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–17 | 306 | import | imports | prompts |
| 18–18 | 308 | type | Wire | prompts |
| 19–20 | 311 | declaration | Wire.fields | prompts |
| 21–21 | 309 | type | CitationWire | evidence |
| 22–24 | 310 | declaration | CitationWire.fields | evidence |
| 25–25 | 312 | type | ClaimWire | prompts |
| 26–28 | 313 | declaration | ClaimWire.fields | prompts |
| 29–29 | 314 | type | DraftWire | prompts |
| 30–32 | 315 | declaration | DraftWire.fields | prompts |
| 33–33 | 316 | type | ScoresWire | prompts |
| 34–39 | 317 | declaration | ScoresWire.fields | prompts |
| 40–40 | 318 | type | IssueWire | prompts |
| 41–46 | 319 | declaration | IssueWire.fields | prompts |
| 47–47 | 320 | type | CritiqueWire | prompts |
| 48–51 | 321 | declaration | CritiqueWire.fields | prompts |
| 52–52 | 322 | type | FixWire | prompts |
| 53–55 | 323 | declaration | FixWire.fields | prompts |
| 56–56 | 324 | type | RevisionWire | prompts |
| 57–59 | 325 | declaration | RevisionWire.fields | prompts |
| 60–60 | 367 | type | JudgeWire | judge |
| 61–63 | 369 | declaration | JudgeWire.fields | judge |
| 64–64 | 370 | type | JudgeNoteWire | judge |
| 65–71 | 371 | declaration | JudgeNoteWire.fields | judge |
| 72–72 | 372 | type | IndependentJudgeWire | judge |
| 73–76 | 374 | declaration | IndependentJudgeWire.fields | judge |
| 77–77 | 356 | type | LessonWire | lesson |
| 78–80 | 357 | declaration | LessonWire.fields | lesson |
| 81–81 | 358 | type | LessonsWire | lesson |
| 82–83 | 359 | declaration | LessonsWire.fields | lesson |
| 84–85 | 368 | declaration | SCHEMAS | prompts |
| 86–86 | 326 | declaration | PROMPT_VERSION | prompts |
| 87–92 | 327 | declaration | RULES | prompts |
| 93–100 | 328 | declaration | RUBRIC_ANCHORS | prompts |
| 101–108 | 329 | declaration | ROLE_PROMPTS | prompts |
| 109–111 | 373 | method | wire_schema | prompts |
| 112–115 | 366 | method | request_prompt_version | prompts |
| 116–130 | 307 | method | validate_critique | evidence |
| 131–131 | 330 | type | RoleRequest | prompts |
| 132–143 | 337 | declaration | RoleRequest.fields | prompts |
| 144–151 | 339 | method | RoleRequest.registry | prompts |
| 152–189 | 340 | method | RoleRequest.scope | prompts |
| 190–225 | 341 | method | RoleRequest.messages | prompts |
| 226–232 | 342 | method | _draft | prompts |
| 233–280 | 384 | method | convert_output | prompts |

### src/technical_writer/providers.py
Blob `2732bb866442bdc18cdf6f0930a94a3dc3ad0410`; primary **admission**; layer **Provider integration**; members admission, budget, evidence, retrieval, transports; creation step **385**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–21 | 386 | import | imports | admission |
| 22–24 | 392 | type | AdmissionError | admission |
| 25–25 | 387 | type | SearchRequest | evidence |
| 26–30 | 388 | declaration | SearchRequest.fields | evidence |
| 31–31 | 393 | type | OperationApproval | admission |
| 32–34 | 394 | declaration | OperationApproval.fields | admission |
| 35–35 | 395 | type | LiveApproval | admission |
| 36–42 | 396 | declaration | LiveApproval.fields | admission |
| 43–48 | 397 | method | LiveApproval.unique_operations | admission |
| 49–51 | 398 | method | LiveApproval.permits | admission |
| 52–57 | 399 | method | model_fingerprint | admission |
| 58–64 | 400 | method | search_fingerprint | admission |
| 65–66 | 411 | type | TransportResponse | transports |
| 67–69 | 413 | declaration | TransportResponse.fields | transports |
| 70–70 | 414 | type | ModelTransport | transports |
| 71–72 | 415 | method | ModelTransport.complete | transports |
| 73–73 | 416 | type | SearchTransport | transports |
| 74–75 | 417 | method | SearchTransport.search | transports |
| 76–76 | 418 | type | OfflineModels | transports |
| 77–81 | 419 | method | OfflineModels.complete | transports |
| 82–82 | 420 | type | OfflineSearch | transports |
| 83–85 | 421 | method | OfflineSearch.search | transports |
| 86–93 | 429 | method | _usage | budget |
| 94–98 | 431 | method | _credits | budget |
| 99–113 | 422 | method | _translate | transports |
| 114–116 | 423 | type | _OpenAIModels | transports |
| 117–123 | 424 | method | _OpenAIModels.__init__ | transports |
| 124–157 | 430 | method | _OpenAIModels.complete | transports |
| 158–160 | 425 | type | _TavilySearch | transports |
| 161–166 | 427 | method | _TavilySearch.__init__ | transports |
| 167–210 | 432 | method | _TavilySearch.search | transports |
| 211–233 | 390 | method | convert_sources | evidence |
| 234–234 | 401 | import | imports | admission |
| 235–235 | 389 | type | SearchOutcome | evidence |
| 236–240 | 391 | declaration | SearchOutcome.fields | evidence |
| 241–242 | 402 | declaration | _GATEWAY_FACTORY | admission |
| 243–245 | 403 | type | ProviderGateway | admission |
| 246–259 | 407 | method | ProviderGateway.__init__ | admission |
| 260–284 | 517 | method | ProviderGateway.offline | admission |
| 285–306 | 426 | method | ProviderGateway.live | admission |
| 307–310 | 405 | method | ProviderGateway.evidence_records | evidence |
| 311–313 | 406 | method | ProviderGateway.attribution | evidence |
| 314–322 | 410 | method | ProviderGateway._admit | admission |
| 323–356 | 433 | method | ProviderGateway._attempt | budget |
| 357–383 | 435 | method | ProviderGateway.model | transports |
| 384–399 | 477 | method | ProviderGateway.embed | retrieval |
| 400–417 | 434 | method | ProviderGateway.search | evidence |
| 418–423 | 408 | method | _verify_task | admission |
| 424–434 | 409 | method | _assert_safe_provider_environment | admission |

### src/technical_writer/registry.py
Blob `83565cddcf34fe94f56478f6ea1170f219d0a254`; primary **tasks**; layer **Contracts**; members tasks; creation step **61**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 62 | import | imports | tasks |
| 13–13 | 63 | declaration | ROOT | tasks |
| 14–14 | 64 | declaration | TASKS_PATH | tasks |
| 15–17 | 65 | declaration | MANIFEST_PATH | tasks |
| 18–18 | 66 | declaration | MANIFEST_SHA256 | tasks |
| 19–19 | 67 | declaration | TASK_IDS | tasks |
| 20–20 | 68 | declaration | DOMAIN_RE | tasks |
| 21–30 | 69 | declaration | ALLOWED_PUBLIC_DOMAINS | tasks |
| 31–34 | 70 | type | RegistryError | tasks |
| 35–38 | 71 | method | sha256 | tasks |
| 39–44 | 72 | method | clean_text | tasks |
| 45–47 | 73 | type | WritingTask | tasks |
| 48–56 | 74 | declaration | WritingTask.fields | tasks |
| 57–61 | 75 | method | WritingTask.validate_text | tasks |
| 62–69 | 76 | method | WritingTask.tuple_from_json | tasks |
| 70–80 | 77 | method | WritingTask.validate_requirements | tasks |
| 81–90 | 78 | method | WritingTask.validate_domains | tasks |
| 91–96 | 79 | method | WritingTask.fingerprint | tasks |
| 97–105 | 80 | method | unique_object | tasks |
| 106–113 | 81 | method | _read_limited | tasks |
| 114–118 | 83 | method | load_tasks | tasks |
| 119–141 | 82 | method | _parse_tasks | tasks |
| 142–159 | 84 | method | load_pinned_registry | tasks |

### src/technical_writer/rubric.py
Blob `a4cafbe151f741e737c50f1898b9f17fd085069f`; primary **rubric**; layer **Contracts**; members rubric; creation step **90**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 91 | import | imports | rubric |
| 6–8 | 92 | declaration | CRITERIA | rubric |
| 9–19 | 93 | method | score_mean | rubric |

### src/technical_writer/settings.py
Blob `18a3cb5bad47bacdb86560017a8f3e014fe22351`; primary **admission**; layer **Configuration**; members admission, budget; creation step **164**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–16 | 165 | import | imports | admission |
| 17–19 | 169 | type | BudgetLimits | budget |
| 20–36 | 213 | declaration | BudgetLimits.fields | budget |
| 37–45 | 214 | method | BudgetLimits.validate_limits | budget |
| 46–46 | 166 | type | RunSettings | admission |
| 47–56 | 170 | declaration | RunSettings.fields | admission |
| 57–57 | 167 | type | PreflightResult | admission |
| 58–67 | 168 | declaration | PreflightResult.fields | admission |
| 68–104 | 171 | method | preflight | admission |

### tests/conftest.py
Blob `8bef202d58f5ccc807b3db9b6a7a3417dc1937a8`; primary **verification**; layer **Testing**; members verification; creation step **828**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 829 | import | imports | verification |
| 8–16 | 830 | method | block_network | verification |

### tests/test_batch02_budget.py
Blob `1ec8fb492272c669824f90cfdb247bc50d6d4003`; primary **budget**; layer **Testing**; members admission, budget; creation step **691**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 692 | import | imports | budget |
| 11–13 | 693 | method | task | budget |
| 14–14 | 694 | type | Clock | budget |
| 15–15 | 695 | declaration | Clock.fields | budget |
| 16–17 | 696 | method | Clock.__call__ | budget |
| 18–21 | 697 | method | model_roles | budget |
| 22–27 | 698 | method | book | budget |
| 28–30 | 699 | method | live_settings | budget |
| 31–35 | 701 | method | approval | budget |
| 36–44 | 702 | method | test_live_gate_before_credentials | admission |
| 45–56 | 703 | method | test_live_exact_operation_rejects_changed_query_no_provider_attempt | admission |
| 57–62 | 704 | method | test_price_math_and_no_hidden_discount | budget |
| 63–67 | 705 | method | test_cost_cap_before_request | budget |
| 68–71 | 706 | method | test_token_caps_before_request | budget |
| 72–78 | 707 | method | test_search_phase_attempt_limit | budget |
| 79–93 | 708 | method | test_request_retries_count_and_unknown_usage_reservation | budget |
| 94–102 | 709 | method | test_permanent_error_no_retry_and_no_exception_leak | budget |
| 103–109 | 710 | method | test_retry_budget_consumed_before_second_attempt | budget |
| 110–118 | 711 | method | test_missing_usage_halts | budget |
| 119–126 | 712 | method | test_malformed_output_with_known_usage_retained | budget |
| 127–134 | 713 | method | test_overrun_reported_halts_and_counts_actual | budget |
| 135–145 | 714 | method | test_request_deadline_and_total_deadline | budget |
| 146–148 | 715 | method | test_malformed_usage | budget |
| 149–151 | 716 | method | test_malformed_credits | budget |
| 152–153 | 717 | method | test_valid_usage | budget |
| 154–159 | 718 | method | test_inflight_prevents_double_reservation | budget |
| 160–195 | 700 | method | test_mocked_live_gateway_exact_approval_and_metering | admission |

### tests/test_batch02_contracts.py
Blob `25ab82717cbd352ce5d8edd6ea4d8ec900cacfe9`; primary **contracts**; layer **Testing**; members admission, contracts, evidence, lesson, prompts, rubric; creation step **646**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 647 | import | imports | contracts |
| 11–19 | 648 | method | setup | contracts |
| 20–27 | 649 | method | test_strict_rubric | rubric |
| 28–32 | 650 | method | test_exact_criterion_mean | rubric |
| 33–40 | 656 | method | test_draft_attribution_scope | evidence |
| 41–46 | 657 | method | test_invented_quotes_rejected | evidence |
| 47–52 | 658 | method | test_missing_and_fabricated_citation | evidence |
| 53–58 | 659 | method | test_wrong_evidence_identity | evidence |
| 59–64 | 660 | method | test_forged_evidence_not_retrieved_by_gateway | evidence |
| 65–71 | 672 | method | test_cross_task_and_altered_task_rejected | admission |
| 72–83 | 721 | method | test_critic_validates_quote_required_issue_and_no_model_overall | prompts |
| 84–96 | 722 | method | test_role_judge_blind_and_revisor_changelog | prompts |
| 97–105 | 753 | method | test_lesson_provenance_and_report | lesson |
| 106–111 | 754 | method | test_held_out_lesson_write_not_allowed | lesson |
| 112–122 | 661 | method | test_model_inline_fake_reference_rejected | evidence |
| 123–126 | 673 | method | test_public_constructor_not_a_live_admission_shortcut | admission |

### tests/test_batch02_sdk.py
Blob `b6c31a7d1649980cc6174dafc774dfcd04340878`; primary **transports**; layer **Testing**; members transports; creation step **686**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 687 | import | imports | transports |
| 13–18 | 688 | method | actor | transports |
| 19–47 | 689 | method | test_real_langchain_openai_wire | transports |
| 48–67 | 690 | method | test_real_tavily_sdk_wire_and_redirect_control | transports |

### tests/test_batch02_search.py
Blob `861901fd6ca0bacbabf4a02172383da14a4faec7`; primary **evidence**; layer **Testing**; members evidence; creation step **662**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 663 | import | imports | evidence |
| 9–12 | 664 | method | task | evidence |
| 13–29 | 665 | method | test_source_boundaries | evidence |
| 30–40 | 666 | method | test_canonical_source_id_and_dedup | evidence |
| 41–48 | 667 | method | test_query_scope | evidence |
| 49–54 | 668 | method | test_untrusted_search_content_rejected | evidence |
| 55–58 | 669 | method | test_malformed_search | evidence |
| 59–62 | 670 | method | test_empty_search_visible | evidence |
| 63–72 | 671 | method | test_all_twenty_pinned_offline_search_and_drafts_judges | evidence |

### tests/test_batch03_graph.py
Blob `e9763473ceef77716262688a31ee13b2dcb08bd4`; primary **graph**; layer **Testing**; members budget, evidence, graph, lesson, prompts, rubric; creation step **723**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–16 | 724 | import | imports | graph |
| 17–21 | 725 | method | gateway | graph |
| 22–22 | 730 | type | Models | graph |
| 23–26 | 734 | method | Models.__init__ | graph |
| 27–33 | 735 | method | Models.complete | graph |
| 34–34 | 736 | type | Search | graph |
| 35–38 | 739 | method | Search.__init__ | graph |
| 39–44 | 740 | method | Search.search | graph |
| 45–64 | 741 | method | scripted_scores | graph |
| 65–86 | 743 | method | test_actual_graph_all_tasks | graph |
| 87–112 | 742 | method | test_stop_precedence_and_cap | rubric |
| 113–128 | 744 | method | test_graph_edges_and_immutable_history | graph |
| 129–148 | 733 | method | test_prompt_roles_task_lessons_and_new_evidence | prompts |
| 149–159 | 745 | method | test_initial_search_bound | graph |
| 160–166 | 746 | method | test_no_revision_search_policy | graph |
| 167–199 | 737 | method | test_search_failure_routes | evidence |
| 200–210 | 747 | method | test_empty_first_search_recovers_with_later_evidence | graph |
| 211–232 | 748 | method | test_model_error_preserves_best_evaluated | graph |
| 233–253 | 749 | method | test_critic_invalid_payload | graph |
| 254–278 | 731 | method | test_revision_rejects_invalid_or_discarded_evidence | evidence |
| 279–286 | 726 | method | test_model_budget_guard | budget |
| 287–294 | 727 | method | test_deadline_guard_before_any_provider_dispatch | budget |
| 295–307 | 728 | method | test_provider_overrun_routes_to_budget | budget |
| 308–318 | 738 | method | test_search_retry_reservation_cap | budget |
| 319–324 | 750 | method | test_all_supplements_have_distinct_pinned_excerpts | graph |
| 325–340 | 732 | method | test_actor_grounding_before_critic | evidence |
| 341–352 | 751 | method | test_second_revision_failure_preserves_round_one | graph |
| 353–357 | 729 | method | test_token_budget_reservation_prevents_dispatch | budget |
| 358–365 | 752 | method | test_unsafe_lessons_rejected_before_dispatch | lesson |

### tests/test_batch04_memory.py
Blob `27a740e2eeeedf5dc7c76cb7957c3472087b3211`; primary **store**; layer **Testing**; members admission, budget, lesson, retrieval, store; creation step **755**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–25 | 756 | import | imports | store |
| 26–26 | 759 | declaration | TASKS | store |
| 27–27 | 762 | declaration | APPROVE | store |
| 28–30 | 763 | declaration | REJECT | store |
| 31–34 | 764 | method | gateway | store |
| 35–38 | 767 | method | store | store |
| 39–46 | 771 | method | candidate | store |
| 47–50 | 773 | method | vector | store |
| 51–54 | 774 | method | put | store |
| 55–75 | 768 | method | test_actual_acquisition_recurring_grounded_sources | lesson |
| 76–87 | 775 | method | learned | store |
| 88–100 | 776 | method | test_ten_task_learning_and_exact_consolidation | store |
| 101–117 | 789 | method | test_frozen_held_out_retrieval_and_scope | retrieval |
| 118–134 | 777 | method | test_restart_in_new_python_process | store |
| 135–142 | 790 | method | test_memory_off_never_touches_store | retrieval |
| 143–151 | 791 | method | test_held_out_rejects_live_store_or_learning | retrieval |
| 152–171 | 758 | method | test_unsafe_or_task_answer_rules_rejected | lesson |
| 172–184 | 772 | method | test_candidate_scope_and_recurrence_rejected | lesson |
| 185–193 | 761 | method | test_no_recurrence_skips_extractor | lesson |
| 194–201 | 765 | method | test_extraction_requires_bound_result_and_acquisition | lesson |
| 202–223 | 769 | method | test_extraction_rejects_bad_wire_or_unrecurring | lesson |
| 224–236 | 778 | method | test_pending_review_then_approval_and_rejection | store |
| 237–247 | 779 | method | test_exact_merge_support_unique_task | store |
| 248–260 | 780 | method | test_similarity_threshold_and_provenance | store |
| 261–270 | 781 | method | test_similarity_pending_does_not_extend_approval | store |
| 271–285 | 782 | method | test_capacity_no_silent_eviction | store |
| 286–297 | 783 | method | test_namespace_and_frozen_isolation_and_reset | store |
| 298–319 | 784 | method | test_explicit_backup_recovery_and_atomic_failure | store |
| 320–332 | 785 | method | test_store_integrity_rejects_corrupt_snapshot | store |
| 333–361 | 792 | method | test_retrieval_top_five_deterministic_support_and_id_tie | retrieval |
| 362–366 | 793 | method | test_invalid_embedding | retrieval |
| 367–379 | 794 | method | test_embedding_determinism_and_budget | retrieval |
| 380–393 | 795 | method | test_embedding_attempt_failures_and_usage | retrieval |
| 394–427 | 760 | method | test_live_embedding_real_sdk_mock_and_exact_admission | admission |
| 428–437 | 766 | method | test_unrelated_and_held_out_injected_lessons_are_rejected | lesson |
| 438–446 | 796 | method | test_embedding_mode_and_vector_dimension_guard | retrieval |
| 447–453 | 786 | method | test_missing_primary_explicit_recovery | store |
| 454–463 | 787 | method | test_review_rejects_stale_decision_and_fixture_overreach | store |
| 464–471 | 797 | method | test_embedding_exhaustion_after_graph_preserves_no_memory_writes | retrieval |
| 472–478 | 770 | method | test_failed_extraction_no_memory_writes | lesson |
| 479–485 | 798 | method | test_off_rejects_contradictory_learning_and_frozen | retrieval |
| 486–496 | 788 | method | test_frozen_snapshot_config_and_no_write_even_after_mutation | store |
| 497–501 | 757 | method | test_missing_embedding_price_guard | budget |

### tests/test_batch05_judge.py
Blob `692a38d14bcca8fec8d031c0ed47b1c3e530844a`; primary **judge**; layer **Testing**; members admission, calibration, judge; creation step **1055**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–25 | 1056 | import | imports | judge |
| 26–28 | 1058 | declaration | TASKS | judge |
| 29–33 | 1060 | method | writer | judge |
| 34–43 | 1061 | method | prepared | judge |
| 44–50 | 1062 | method | worksheet | judge |
| 51–56 | 1063 | method | ratings | judge |
| 57–72 | 1064 | method | test_actual_independent_judge_all_twenty_drafts | judge |
| 73–90 | 1065 | method | test_blind_prompt_only_exact_cited_evidence | judge |
| 91–102 | 1066 | method | test_judge_only_gateway_rejects_other_operations | judge |
| 103–111 | 1067 | method | test_modified_source_case_and_unknown_round_rejected | judge |
| 112–142 | 1068 | method | test_invalid_judge_reply_not_scored | judge |
| 143–157 | 1069 | method | test_judge_provider_failure_independent_of_writer | judge |
| 158–168 | 1070 | method | test_judge_budget_and_model_config | judge |
| 169–175 | 1057 | method | test_live_mode_does_not_dispatch_from_fixture_writer | admission |
| 176–197 | 1071 | method | test_real_sdk_independent_judge_wire_mock | judge |
| 198–209 | 1078 | method | test_worksheet_blind_and_blank | calibration |
| 210–217 | 1079 | method | test_empty_template_pending | calibration |
| 218–225 | 1072 | method | mock_human | judge |
| 226–236 | 1080 | method | test_actual_label_schema_and_no_fixture_calibration | calibration |
| 237–250 | 1081 | method | test_mock_complete_live_shaped_calibration_branch | calibration |
| 251–272 | 1082 | method | test_reject_invalid_human_input | calibration |
| 273–276 | 1073 | method | scores | judge |
| 277–287 | 1083 | method | test_agreement_exact_arithmetic_and_denominator | calibration |
| 288–295 | 1084 | method | test_spearman_ties_and_nonmeaningful | calibration |
| 296–306 | 1085 | method | test_comparison_and_writer_cost_dedup | calibration |
| 307–318 | 1074 | method | test_repeat_and_reversed_order | judge |
| 319–347 | 1075 | method | test_labels_judge_ratings_never_sent_to_writer_or_extractor | judge |
| 348–358 | 1076 | method | test_public_case_rejects_unblinded_or_fabricated_payload | judge |
| 359–423 | 1059 | method | test_live_shaped_separate_judge_approval_and_cost | admission |
| 424–436 | 1077 | method | test_compare_failure_retains_null_not_zero | judge |
| 437–440 | 1086 | method | test_calibration_rejects_duplicate_rating_and_missing_pairs | calibration |

### tests/test_batch06_experiment.py
Blob `a8ffdc9acaa3ed2fdc104e29ad1e15ce4b036618`; primary **experiment**; layer **Testing**; members experiment, live_eval, metrics; creation step **1087**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–20 | 1088 | import | imports | experiment |
| 21–23 | 1089 | declaration | TASKS | experiment |
| 24–30 | 1090 | method | actual | experiment |
| 31–38 | 1091 | method | test_plan_frozen_and_full_scope | experiment |
| 39–51 | 1092 | method | test_invalid_plan | experiment |
| 52–65 | 1093 | method | test_actual_normal_forced_shared_prefix | experiment |
| 66–78 | 1094 | method | test_actual_memory_pair | experiment |
| 79–95 | 1111 | method | test_actual_complete_metrics | metrics |
| 96–104 | 1095 | method | test_raw_roundtrip_and_timing_digest | experiment |
| 105–116 | 1096 | method | test_raw_contract_rejects_tamper | experiment |
| 117–122 | 1097 | method | test_incomplete_or_misordered_experiment | experiment |
| 123–128 | 1112 | method | test_distribution | metrics |
| 129–135 | 1113 | method | test_paired_bootstrap_and_no_imputation | metrics |
| 136–142 | 1098 | method | test_forced_no_grounded_issues_is_failure | experiment |
| 143–149 | 1099 | method | test_forced_never_exceeds_budget | experiment |
| 150–156 | 1100 | method | test_bad_policy_and_ambiguous_fixture | experiment |
| 157–166 | 1101 | method | test_judge_failure_is_not_score | experiment |
| 167–174 | 1114 | method | test_actual_timing_not_live | metrics |
| 175–227 | 1102 | method | live_bundle | experiment |
| 228–231 | 1103 | method | test_live_absent_preflight_never_dispatches | live_eval |
| 232–246 | 1104 | method | test_live_preflight_rejects_bad_approval | live_eval |
| 247–267 | 1105 | method | test_live_mock_session_exact_grants_and_cost | live_eval |
| 268–273 | 1106 | method | test_live_grants_do_not_authorize_offline | live_eval |
| 274–286 | 1115 | method | test_memory_missing_pair_not_zero | metrics |
| 287–297 | 1107 | method | test_live_usage_unknown_never_zero | live_eval |
| 298–302 | 1108 | method | test_live_boolean_authorization_strict | live_eval |
| 303–308 | 1109 | method | test_live_preflight_unsafe_endpoint | live_eval |
| 309–314 | 1110 | method | test_judge_mismatched_draft_grant_no_dispatch | live_eval |

### tests/test_batch07_workspace.py
Blob `e1f83fd6488a07977b0652941277237b94640097`; primary **workspace**; layer **Testing**; members admission, metrics, presentation, store, workspace; creation step **799**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–16 | 800 | import | imports | workspace |
| 17–17 | 801 | declaration | sys.path.insert | workspace |
| 18–22 | 1116 | import | imports | workspace |
| 23–24 | 802 | declaration | TASKS | workspace |
| 25–28 | 1117 | method | spec | workspace |
| 29–35 | 803 | method | finish | workspace |
| 36–38 | 804 | method | widget | workspace |
| 39–44 | 805 | method | app | workspace |
| 45–51 | 806 | method | run | workspace |
| 52–55 | 807 | method | view | workspace |
| 56–64 | 1120 | method | test_scope_rejects | workspace |
| 65–68 | 1121 | method | test_heldout_rejects_active_memory | workspace |
| 69–87 | 1122 | method | test_actual_graph_export_and_off_isolation | workspace |
| 88–112 | 809 | method | test_app_inputs_history_and_stale | workspace |
| 113–146 | 1054 | method | test_memory_ui_review_freeze_heldout_reset | store |
| 147–155 | 1119 | method | test_review_compare_and_swap | store |
| 156–171 | 1123 | method | test_budget_and_cancel | workspace |
| 172–188 | 810 | method | test_app_cancel_and_failure | workspace |
| 189–195 | 811 | method | test_safe_markdown_and_links | presentation |
| 196–202 | 808 | method | test_actual_evaluation_view | metrics |
| 203–222 | 1118 | method | test_live_admission_mock_only | admission |
| 223–238 | 1124 | method | test_failed_search_ui_and_corrupt_store | workspace |

### tests/test_registry.py
Blob `826292b4c1be2490cf43e2d7a5ad984fdaa74a7b`; primary **tasks**; layer **Testing**; members tasks; creation step **634**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 635 | import | imports | tasks |
| 13–27 | 636 | method | test_pinned_corpus_integrity_and_split | tasks |
| 28–36 | 637 | method | test_fingerprint_is_stable_and_content_bound | tasks |
| 37–43 | 638 | method | mutate | tasks |
| 44–59 | 639 | method | test_invalid_task_fields | tasks |
| 60–72 | 640 | method | test_invalid_collection | tasks |
| 73–79 | 641 | method | test_valid_but_changed_task_is_not_admitted | tasks |
| 80–86 | 642 | method | test_rewritten_manifest_cannot_self_authorize | tasks |
| 87–93 | 643 | method | test_duplicate_json_keys_rejected | tasks |
| 94–103 | 644 | method | test_oversize_and_non_utf8 | tasks |
| 104–108 | 645 | method | test_missing_final_newline | tasks |

### tests/test_rubric.py
Blob `5356b886bf340c31248095d14782841eb8e58267`; primary **rubric**; layer **Testing**; members rubric; creation step **651**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 652 | import | imports | rubric |
| 8–14 | 653 | method | test_rubric_boundaries_and_exact_arithmetic | rubric |
| 15–20 | 654 | method | test_invalid_score | rubric |
| 21–27 | 655 | method | test_criteria_exact | rubric |

### tests/test_settings.py
Blob `5f971a9d7577371f5a1a973b250f3eb450b06094`; primary **admission**; layer **Testing**; members admission, budget; creation step **674**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 675 | import | imports | admission |
| 8–8 | 676 | type | NoRead | admission |
| 9–12 | 677 | method | NoRead.get | admission |
| 13–21 | 678 | method | exact_settings | admission |
| 22–27 | 679 | method | test_offline_default_does_not_read_environment | admission |
| 28–31 | 680 | method | test_offline_keys_cannot_enable_live | admission |
| 32–45 | 681 | method | test_invalid_live_requires_nonsecret_checks_first | admission |
| 46–51 | 682 | method | test_no_keys_reports_pending_after_valid_admission | admission |
| 52–57 | 683 | method | test_tracing_opt_in_blocks | admission |
| 58–63 | 684 | method | test_endpoint_override_blocks | admission |
| 64–70 | 685 | method | test_config_ready_is_not_network_permission_and_does_not_leak_tokens | admission |
| 71–83 | 719 | method | test_budget_bounds | budget |
| 84–87 | 720 | method | test_can_select_lower_budget | budget |

### tests/test_stack.py
Blob `6f9c76220d090fd91350a87cb0f8fac44935c7b3`; primary **verification**; layer **Testing**; members verification; creation step **831**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 832 | import | imports | verification |
| 10–17 | 833 | method | test_stack_installed | verification |
| 18–36 | 834 | method | test_actual_langgraph_compile_and_conditional_routing | verification |
| 37–50 | 835 | method | test_provider_interfaces_import_without_clients | verification |
| 51–60 | 836 | method | test_matplotlib_offline_render | verification |

### tools/audit_batch02.py
Blob `29f710cf7966dd9b594fd91cfcb3e1258bf6dd10`; primary **verification**; layer **Testing**; members verification; creation step **575**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 576 | import | imports | verification |
| 8–9 | 577 | declaration | ROOT | verification |
| 10–12 | 578 | method | require | verification |
| 13–43 | 579 | method | main | verification |
| 44–44 | 580 | declaration | entrypoint | verification |

### tools/audit_batch03.py
Blob `b2ed4c1943a45b11dc00fe9342a63c3a7ff3e674`; primary **verification**; layer **Testing**; members verification; creation step **581**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 582 | import | imports | verification |
| 11–13 | 583 | declaration | ROOT | verification |
| 14–18 | 584 | method | require | verification |
| 19–23 | 585 | method | digest | verification |
| 24–95 | 586 | method | main | verification |
| 96–97 | 587 | declaration | entrypoint | verification |

### tools/audit_batch04.py
Blob `5296ee381794dabd1607626533898ed06ff2c535`; primary **verification**; layer **Testing**; members verification; creation step **588**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 589 | import | imports | verification |
| 11–13 | 590 | declaration | ROOT | verification |
| 14–17 | 591 | method | require | verification |
| 18–21 | 592 | method | digest | verification |
| 22–115 | 593 | method | main | verification |
| 116–116 | 594 | declaration | entrypoint | verification |

### tools/audit_batch05.py
Blob `62e35111ccda9974d0d8f14e1c1191a7e8cf336b`; primary **verification**; layer **Testing**; members verification; creation step **595**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 596 | import | imports | verification |
| 11–11 | 597 | declaration | ROOT | verification |
| 12–14 | 598 | declaration | CRITERIA | verification |
| 15–18 | 599 | method | require | verification |
| 19–22 | 600 | method | digest | verification |
| 23–27 | 601 | method | mean | verification |
| 28–34 | 602 | method | rank | verification |
| 35–52 | 603 | method | metrics | verification |
| 53–56 | 604 | method | compare_metrics | verification |
| 57–167 | 1050 | method | main | verification |
| 168–168 | 1051 | declaration | entrypoint | verification |

### tools/audit_batch06.py
Blob `6f6131b12bd00667c7d2ac3a7ff1a27311fd49e5`; primary **verification**; layer **Testing**; members verification; creation step **605**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 606 | import | imports | verification |
| 14–15 | 607 | declaration | ROOT | verification |
| 16–16 | 608 | method | load | verification |
| 17–18 | 609 | method | lines | verification |
| 19–19 | 610 | method | digest | verification |
| 20–23 | 611 | method | stable | verification |
| 24–24 | 612 | method | score | verification |
| 25–25 | 613 | method | isclose | verification |
| 26–31 | 614 | method | dist | verification |
| 32–39 | 615 | method | ledger | verification |
| 40–46 | 616 | method | usage | verification |
| 47–50 | 617 | method | scores | verification |
| 51–52 | 618 | method | judge_entries | verification |
| 53–215 | 860 | method | main | verification |
| 216–216 | 861 | declaration | entrypoint | verification |

### tools/audit_batch07.py
Blob `74298f34ef8ec058cf5cd01b68e40571c6acded5`; primary **verification**; layer **Testing**; members verification; creation step **619**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 620 | import | imports | verification |
| 9–9 | 621 | declaration | ROOT | verification |
| 10–10 | 622 | method | sha | verification |
| 11–11 | 623 | method | stable | verification |
| 12–12 | 624 | method | read | verification |
| 13–25 | 625 | method | check_export | verification |
| 26–43 | 626 | method | browser_audit | verification |
| 44–62 | 1052 | method | main | verification |
| 63–63 | 1053 | declaration | entrypoint | verification |

### tools/audit_foundation.py
Blob `2a3ecbfb50cdd84c58d66ca06c1db23828e4264b`; primary **verification**; layer **Testing**; members verification; creation step **627**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 628 | import | imports | verification |
| 10–12 | 629 | declaration | ROOT | verification |
| 13–16 | 630 | method | digest | verification |
| 17–21 | 631 | method | check | verification |
| 22–67 | 632 | method | main | verification |
| 68–69 | 633 | declaration | entrypoint | verification |

### tools/browser_batch07.cjs
Blob `8fb8e6954ea22569b646b9f2577b14c192269e5f`; primary **presentation**; layer **Testing**; members presentation; creation step **812**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 813 | declaration | fs | presentation |
| 7–7 | 814 | declaration | os | presentation |
| 8–8 | 815 | declaration | path | presentation |
| 9–11 | 816 | declaration | assert | presentation |
| 12–12 | 817 | declaration | root | presentation |
| 13–13 | 818 | declaration | out | presentation |
| 14–14 | 819 | declaration | sha | presentation |
| 15–15 | 820 | declaration | pause | presentation |
| 16–16 | 821 | declaration | button | presentation |
| 17–17 | 822 | declaration | text | presentation |
| 18–18 | 823 | declaration | ready | presentation |
| 19–25 | 824 | method | download | presentation |
| 26–28 | 825 | method | chooseView | presentation |
| 29–149 | 826 | method | run | presentation |
| 150–150 | 827 | declaration | entrypoint | presentation |

### tools/calibrate_batch05.py
Blob `36ed97f1d876d70c88552f481296eb4c7a1d4a6e`; primary **calibration**; layer **Automation**; members calibration; creation step **509**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 510 | import | imports | calibration |
| 6–6 | 511 | declaration | ROOT | calibration |
| 7–7 | 512 | declaration | sys.path.insert | calibration |
| 8–11 | 906 | import | imports | calibration |
| 12–29 | 907 | method | main | calibration |
| 30–30 | 908 | declaration | entrypoint | calibration |

### tools/probe_batch02.py
Blob `abc186fd513790fb91863c75db52e0a5c5197cb2`; primary **contracts**; layer **Automation**; members contracts; creation step **85**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 86 | import | imports | contracts |
| 7–7 | 87 | declaration | ROOT | contracts |
| 8–8 | 88 | declaration | sys.path.insert | contracts |
| 9–14 | 404 | import | imports | contracts |
| 15–17 | 89 | method | deny_network | contracts |
| 18–49 | 518 | method | main | contracts |
| 50–50 | 519 | declaration | entrypoint | contracts |

### tools/probe_batch03.py
Blob `0d246d14a53134c4edeb387bf8505cc2aad79f4e`; primary **graph**; layer **Automation**; members graph; creation step **218**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 219 | import | imports | graph |
| 9–9 | 220 | declaration | ROOT | graph |
| 10–10 | 221 | declaration | sys.path.insert | graph |
| 11–16 | 521 | import | imports | graph |
| 17–22 | 222 | method | deny_network | graph |
| 23–35 | 223 | method | stable_trace | graph |
| 36–69 | 522 | method | main | graph |
| 70–71 | 523 | declaration | entrypoint | graph |

### tools/probe_batch04.py
Blob `8e522a5ee2f88afc68eeb56c1552a0a9b6295868`; primary **retrieval**; layer **Automation**; members retrieval; creation step **298**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 299 | import | imports | retrieval |
| 10–10 | 300 | declaration | ROOT | retrieval |
| 11–11 | 301 | declaration | sys.path.insert | retrieval |
| 12–16 | 525 | import | imports | retrieval |
| 17–21 | 302 | method | deny_network | retrieval |
| 22–37 | 303 | method | row | retrieval |
| 38–86 | 526 | method | main | retrieval |
| 87–87 | 527 | declaration | entrypoint | retrieval |

### tools/probe_batch05.py
Blob `422dbfa8e2e5321670d530f71702fce677c835a6`; primary **judge**; layer **Automation**; members judge; creation step **500**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 501 | import | imports | judge |
| 9–9 | 502 | declaration | ROOT | judge |
| 10–10 | 503 | declaration | sys.path.insert | judge |
| 11–18 | 903 | import | imports | judge |
| 19–23 | 504 | method | deny_network | judge |
| 24–30 | 505 | method | stable_usage | judge |
| 31–35 | 506 | method | stable_record | judge |
| 36–39 | 507 | method | write_json | judge |
| 40–43 | 508 | method | write_jsonl | judge |
| 44–114 | 904 | method | main | judge |
| 115–115 | 905 | declaration | entrypoint | judge |

### tools/probe_batch06.py
Blob `93068a059da56a4c308c4882e39508021a51ce9e`; primary **experiment**; layer **Automation**; members experiment; creation step **530**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 531 | import | imports | experiment |
| 9–9 | 532 | declaration | ROOT | experiment |
| 10–10 | 533 | declaration | sys.path.insert | experiment |
| 11–16 | 1044 | import | imports | experiment |
| 17–20 | 534 | method | write_json | experiment |
| 21–71 | 535 | method | render_report | experiment |
| 72–76 | 536 | method | deny_network | experiment |
| 77–111 | 1045 | method | main | experiment |
| 112–113 | 1046 | declaration | entrypoint | experiment |

### tools/probe_batch07.py
Blob `bc0944b196fa6b3ec5c1487d5fb0b1fa7ed33552`; primary **workspace**; layer **Automation**; members workspace; creation step **542**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 543 | import | imports | workspace |
| 8–8 | 544 | declaration | ROOT | workspace |
| 9–9 | 545 | declaration | Assign statement | workspace |
| 10–14 | 999 | import | imports | workspace |
| 15–18 | 546 | method | blocked | workspace |
| 19–19 | 547 | declaration | sys.addaudithook | workspace |
| 20–21 | 548 | declaration | TASKS | workspace |
| 22–28 | 995 | method | run | workspace |
| 29–62 | 1000 | method | main | workspace |
| 63–63 | 1001 | declaration | entrypoint | workspace |

### ui/runtime.py
Blob `f526bc9e2530191ddae7d5457827e1cacddf0fa0`; primary **workspace**; layer **User interface**; members admission, presentation, store, workspace; creation step **954**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–31 | 955 | import | imports | workspace |
| 32–34 | 965 | declaration | MemoryMode | workspace |
| 35–35 | 966 | type | WorkspaceSpec | workspace |
| 36–46 | 967 | declaration | WorkspaceSpec.fields | workspace |
| 47–61 | 968 | method | WorkspaceSpec.exact_scope | workspace |
| 62–66 | 969 | method | WorkspaceSpec.fingerprint | workspace |
| 67–68 | 956 | type | LocalLiveBundle | admission |
| 69–75 | 957 | declaration | LocalLiveBundle.fields | admission |
| 76–80 | 958 | method | LocalLiveBundle.fingerprint | admission |
| 81–85 | 970 | method | runtime_root | workspace |
| 86–89 | 963 | method | local_store | store |
| 90–102 | 964 | method | frozen_ids | store |
| 103–110 | 959 | method | read_live_bundle | admission |
| 111–116 | 960 | method | settings_for_live | admission |
| 117–141 | 961 | method | live_status | admission |
| 142–151 | 962 | method | consume_live_grant | admission |
| 152–152 | 971 | type | Progress | workspace |
| 153–159 | 972 | declaration | Progress.fields | workspace |
| 160–160 | 973 | type | WorkspaceResult | workspace |
| 161–166 | 974 | declaration | WorkspaceResult.fields | workspace |
| 167–183 | 975 | method | WorkspaceResult.identity | workspace |
| 184–186 | 976 | declaration | STAGES | workspace |
| 187–187 | 977 | type | GraphObserver | workspace |
| 188–188 | 978 | declaration | GraphObserver.fields | workspace |
| 189–190 | 979 | method | GraphObserver.__init__ | workspace |
| 191–198 | 983 | method | GraphObserver.on_chain_start | workspace |
| 199–208 | 986 | method | GraphObserver.on_chain_end | workspace |
| 209–213 | 984 | method | GraphObserver.on_chain_error | workspace |
| 214–215 | 980 | type | WorkspaceJob | workspace |
| 216–224 | 981 | method | WorkspaceJob.__init__ | workspace |
| 225–227 | 982 | method | WorkspaceJob.emit | workspace |
| 228–232 | 985 | method | WorkspaceJob.observe | workspace |
| 233–238 | 987 | method | WorkspaceJob.snapshot | workspace |
| 239–244 | 991 | method | WorkspaceJob.start | workspace |
| 245–247 | 988 | method | WorkspaceJob.cancel | workspace |
| 248–250 | 989 | method | WorkspaceJob._guard | workspace |
| 251–317 | 990 | method | WorkspaceJob._execute | workspace |
| 318–322 | 996 | method | diff_text | presentation |
| 323–329 | 997 | method | export_json | presentation |
| 330–347 | 998 | method | export_markdown | presentation |

### ui/safe_render.py
Blob `065c7de13afb38b2aeebb4eb0a00ad3cd0ec5604`; primary **presentation**; layer **User interface**; members evidence, presentation; creation step **570**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 571 | import | imports | presentation |
| 7–9 | 573 | declaration | _MARKDOWN | presentation |
| 10–15 | 574 | method | escaped | presentation |
| 16–22 | 572 | method | safe_source_url | evidence |

### ui/views.py
Blob `4e682f2a7159d2313d4cfe146658256959742c7a`; primary **presentation**; layer **User interface**; members evidence, metrics, presentation, retrieval, rubric, store; creation step **1002**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–15 | 1003 | import | imports | presentation |
| 16–21 | 1007 | declaration | STAGE_NAMES | presentation |
| 22–25 | 1008 | method | text_md | presentation |
| 26–29 | 1004 | method | unit_label | metrics |
| 30–51 | 1013 | method | render_progress | presentation |
| 52–58 | 1012 | method | draft_card | presentation |
| 59–71 | 1010 | method | evidence_view | evidence |
| 72–107 | 1009 | method | rubric_view | rubric |
| 108–143 | 1014 | method | round_view | presentation |
| 144–158 | 1005 | method | score_trend | metrics |
| 159–192 | 1006 | method | usage_view | metrics |
| 193–213 | 1011 | method | memory_run_view | retrieval |
| 214–240 | 1015 | method | result_view | presentation |
| 241–245 | 1016 | method | _active | presentation |
| 246–272 | 1017 | method | _mutation | store |
| 273–320 | 1018 | method | memory_manager | store |
| 321–348 | 1047 | method | evaluation_view | metrics |

## Residual static ordering exceptions

All hard constraints are satisfied; static pairs that cannot precede their consumer in the acyclic learning order retain their original evidence and appear in the dependency audit.

- `src/technical_writer/experiment.py#L33-L40` (step 1019) → `tests/test_batch06_experiment.py#L1-L20` (step 1088); Source path literal; src/technical_writer/experiment.py:36 ROOT / "tools/probe_batch06.py", ROOT / "tools/audit_batch06.py", ROOT / "tests/test_batch06_experiment.py",; target-before-source.

The experiment source-pin function references its own experiment test file while that test requires experiment implementation; the dependency is retained as a literal source pin, not a runtime call.

## Learning phase runs

Every file creation is a separate event immediately before its earliest block. First Day 06 IDE: no legacy replay exists; current revision is persisted and incompatible sessions rejected.

- 2–137: Foundations (119 blocks)
- 138–143: Grounded writing (6 blocks)
- 144–145: Foundations (2 blocks)
- 146–223: Grounded writing (73 blocks)
- 224–255: Persistent memory (30 blocks)
- 256–257: Grounded writing (2 blocks)
- 258–303: Persistent memory (44 blocks)
- 304–304: Measured evaluation (1 blocks)
- 306–333: Grounded writing (27 blocks)
- 334–335: Foundations (2 blocks)
- 336–346: Grounded writing (10 blocks)
- 347–347: Foundations (1 blocks)
- 348–348: Grounded writing (1 blocks)
- 350–360: Persistent memory (11 blocks)
- 361–365: Measured evaluation (4 blocks)
- 366–366: Grounded writing (1 blocks)
- 367–367: Measured evaluation (1 blocks)
- 368–368: Grounded writing (1 blocks)
- 369–372: Measured evaluation (4 blocks)
- 373–373: Grounded writing (1 blocks)
- 374–383: Measured evaluation (10 blocks)
- 384–403: Grounded writing (19 blocks)
- 404–404: Foundations (1 blocks)
- 405–437: Grounded writing (32 blocks)
- 438–438: Foundations (1 blocks)
- 439–442: Grounded writing (4 blocks)
- 443–443: Foundations (1 blocks)
- 444–462: Grounded writing (19 blocks)
- 464–479: Persistent memory (15 blocks)
- 481–485: Measured evaluation (4 blocks)
- 486–486: Grounded writing (1 blocks)
- 487–516: Measured evaluation (27 blocks)
- 517–517: Grounded writing (1 blocks)
- 518–519: Foundations (2 blocks)
- 520–523: Grounded writing (4 blocks)
- 524–527: Persistent memory (4 blocks)
- 528–541: Measured evaluation (12 blocks)
- 543–571: Local application and checks (27 blocks)
- 572–572: Grounded writing (1 blocks)
- 573–633: Local application and checks (54 blocks)
- 635–811: Verification tests (168 blocks)
- 813–827: Local application and checks (15 blocks)
- 829–836: Verification tests (7 blocks)
- 838–859: Documentation and local use (17 blocks)
- 860–861: Local application and checks (2 blocks)
- 862–863: Documentation and local use (2 blocks)
- 864–864: Foundations (1 blocks)
- 865–953: Measured evaluation (85 blocks)
- 955–955: Local application and checks (1 blocks)
- 956–962: Grounded writing (7 blocks)
- 963–964: Persistent memory (2 blocks)
- 965–1003: Local application and checks (38 blocks)
- 1004–1006: Measured evaluation (3 blocks)
- 1007–1008: Local application and checks (2 blocks)
- 1009–1009: Foundations (1 blocks)
- 1010–1010: Grounded writing (1 blocks)
- 1011–1011: Persistent memory (1 blocks)
- 1012–1016: Local application and checks (5 blocks)
- 1017–1018: Persistent memory (2 blocks)
- 1019–1019: Local application and checks (1 blocks)
- 1020–1024: Measured evaluation (4 blocks)
- 1025–1026: Grounded writing (2 blocks)
- 1027–1047: Measured evaluation (21 blocks)
- 1048–1053: Local application and checks (6 blocks)
- 1054–1124: Verification tests (69 blocks)
- 1126–1167: Documentation and local use (37 blocks)
- 1169–1185: Local application and checks (17 blocks)
