# Independent Day 06 release requirement review

This matrix reconciles the original plan (72 tasks) with the actual pinned implementation, prior batch handoffs and fresh release verification. Scope is offline implementation and static Pages release; live provider calls, genuine human labels and hosted Streamlit are not implied. The application source and preserved baseline bytes have not been modified since the pin.

Evidence for each eight-task group: the corresponding [prior handoffs](BATCH-PLAN.md), machine-readable independent audits in [release evidence](release-evidence/), [original pinned results](project/results/), [source audit](coverage.md), [independent Git/AST verifier](verify-ast.py), [Node verification](verify.cjs), [actual browser](browser-smoke.cjs), [Pages byte check](verify-pages.py), [catalog inventory](verify-catalog.cjs). Final handoff records actual CI verification; no network provider call was made.


## Batch 01 — tasks 01–08

Original implementation evidence: [Batch 01 handoff](BATCH-01-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 1 | Audit and pin the original Reflection and Reflexion notebooks, licenses, archived history and dependencies. The archival update is [fbcb8a911b626b4373fd4aff9624124e9532987f](https://github.com/langchain-ai/langgraph/commit/fbcb8a911b626b4373fd4aff9624124e9532987f); locate and verify the historical runnable revision before copying. | Four original upstream SHA-256/Git blob pairs and immutable provenance reviewed. |
| 2 | Preserve unmodified baseline artifacts, provenance, hashes and isolated baseline setup; record actual baseline preflight and, only when authorized, execution. | Separate historical baseline lock, original source hashes and safe actual preflight; live notebook execution Pending. |
| 3 | Review official current graph/store, model and Tavily docs; document distinctions in NOTES.md. | NOTES.md and pinned baseline code/references identify the historical architecture. |
| 4 | Set up Python package structure, pyproject.toml, uv lock, config and ignored secret/runtime paths. | Both uv lock checks; fresh locked full-suite execution. |
| 5 | Specify real/offline modes, authorization, allowed benchmark corpus and provider budget limits. | Zero provider requests; denied unauthorized live preflight and tested typed gates. |
| 6 | Create the 20 technical tasks with unique IDs, target audiences and must-cover requirements; split 01–10 for lesson acquisition and 11–20 for frozen held-out comparison. | 20 exact synthetic task fingerprints, 100 requirements and 10 matched families. |
| 7 | Write five-criterion rubric with anchors at 3/6/9, scoring rules and human calibration protocol. | Five equal weights and actual anchor arithmetic; genuine human ratings Pending. |
| 8 | Add reproducible fixture/validation tests and document completion evidence. | 81 fresh exact-scope tests; baseline preflight and foundation auditor. |

## Batch 02 — tasks 09–16

Original implementation evidence: [Batch 02 handoff](BATCH-02-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 9 | Define typed Task, Draft, Citation, Evidence, Critique, Issue, Revision, Lesson, RunReport and usage contracts. | Typed role contracts and schema validation; 169 exact-scope tests. |
| 10 | Enforce exactly five integer rubric scores 1–10; calculate overall as the mean, not an unchecked model claim. | Exactly five integer scores with computed equal-weight arithmetic; unchecked model claim rejected. |
| 11 | Build role-specific model/prompt configuration and constrained structured output validation. | Five separate role prompts, typed schemas and deterministic fingerprints. |
| 12 | Implement explicitly authorized OpenAI/LangChain and offline deterministic adapters behind interfaces. | Typed SDK adapters with mocked transports; zero actual model/search calls. |
| 13 | Implement Tavily search wrapper and offline corpus adapter; enforce query/result and time budgets, canonical source IDs, deduplication and failure handling. | Real Tavily SDK behind admitted adapter plus offline corpus; query, result, time and dedupe contracts. |
| 14 | Create evidence registry, citation validation and source attribution; distinguish retrieved evidence from factual verification. | Exact source IDs/registry, URL/query/citation/evidence validation; candidate search not entailment. |
| 15 | Add bounded retry, token/cost/search-credit accounting, redacted logs, timeout and total budget guards. | Attempt ledger, bounded retries, redaction, search/token/cost/budget/time checks. |
| 16 | Test schema rejection, missing/fake sources, malformed replies, search failure, budget exhaustion and no-network mode. | Batch 02 independent probe and validation report; byte comparison. |

## Batch 03 — tasks 17–24

Original implementation evidence: [Batch 03 handoff](BATCH-03-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 17 | Define graph state and record immutable round history. | Actual LangGraph compiled state and typed transitions. |
| 18 | Implement Actor: topic/audience/must-cover/retrieved lessons, up to 3 initial searches, bounded length and citations. | Actor initial evidence and structured draft/citation checks. |
| 19 | Implement Critic: distinct prompt, rubric anchors, quoted draft evidence for each issue, bounded targeted queries. | Critic five grounded issues/scores, exact evidence span checks. |
| 20 | Validate quoted spans, issues, score arithmetic and query safety; reject invented quotations. | Grounded verbatim spans, validated issue/score/query checks and invented-quote rejection. |
| 21 | Implement search node that grounds revisions in newly retrieved evidence; handle empty or failed queries. | Actual targeted search node, novel candidate evidence and empty/failed-query stop paths. |
| 22 | Implement Revisor and issue-linked changelog, preservation of valid evidence, length cap and citation checks. | Revisor and issue-linked changelog, preserved validated sources and length/citation checks. |
| 23 | Implement conditional graph routing, threshold/diminishing returns/max-three-revisions, guard/failure paths, best-draft selection and stop reasons. | Best eligible draft, earlier ties, stop/failure reasons. |
| 24 | Test every path including 3 offline task traces, no exceeding round cap, declining scores, invalid outputs and provider errors. | 259 exact-scope tests, 20 real offline graph runs and 3 exact complete traces. |

## Batch 04 — tasks 25–32

Original implementation evidence: [Batch 04 handoff](BATCH-04-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 25 | Define persistent lesson schema, provenance, source task/issue IDs, support count and scope. | Persistent lesson schema with source task/issue IDs, support and scope. |
| 26 | Extract concise generalizable rules from recurring grounded critic issues; reject task-specific answers. | Grounded extraction, reject task-specific or malicious material. |
| 27 | Build local persistent JSON store with atomic updates, schema validation and recovery; do not confuse graph checkpoint with cross-task memory. | Atomic local JSON store, restart and corrupt-path checks. |
| 28 | Add swappable embedding interface (online model with authorization, offline deterministic test double). | Swappable offline deterministic and admitted live embedding interfaces. |
| 29 | Implement configurable similarity-based deduplication, exact-match consolidation, bounded size and review. | Similarity/exact deduplication and bounded lesson store. |
| 30 | Implement top-five relevant lesson retrieval with scores, deterministic ties and actor injection. | Top-five retrieval, deterministic ties, injected actor prompt. |
| 31 | Add memory ON/OFF, frozen snapshots, namespaces, inspection, review and reset; guard untrusted instructions and personal data in lessons. | OFF/read/learn/frozen isolation, review and reset. |
| 32 | Test restart persistence, dedupe, relevance, retrieval cap, malicious/invalid lesson rejection, memory-off isolation and ten-task learning trace. | 336 exact-scope tests, 10 acquisition and 10 held-out runs, 13 rules. |

## Batch 05 — tasks 33–40

Original implementation evidence: [Batch 05 handoff](BATCH-05-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 33 | Implement judge with separate role, prompt and configurable model, not the in-loop critic. | Separate independent judge role/model and isolated gateway. |
| 34 | Score same five rubric criteria against task requirements and cited evidence. | Five same rubric criteria against task/evidence. |
| 35 | Record raw scores, rationale, validation, provenance and failure status, with blinded draft order. | Blinded records, raw ratings/rationales and failure provenance. |
| 36 | Create ten-draft human-scoring worksheet and calibration input schema with actual independent human labels. | Ten-draft human worksheet, real label schema, zero supplied labels. |
| 37 | Define agreement metrics (MAE, exact/within-one agreement; rank correlation when meaningful). | Calibration metrics validated; actual paired human metrics Pending. |
| 38 | Compare critic and judge discrepancies, and score quality/cost without using judge output in the writer loop. | Independent discrepancy and usage analysis; no judge-driven stopping. |
| 39 | Add repeatability and order-bias probes; hold out evaluation answers/labels from prompts and lesson extraction. | Actual repeated/reversed scripted ratings, held-out separation. |
| 40 | Test judge independence, validation, absent-human-label status and reproducible metrics. | 414 exact-scope tests and independent Batch 05 audit; Pending calibration. |

## Batch 06 — tasks 41–48

Original implementation evidence: [Batch 06 handoff](BATCH-06-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 41 | Build a reproducible experiment runner, immutable run manifests, output schemas and saved raw round evidence. | Immutable experiment manifest, 70 run slots, raw gzip records. |
| 42 | Experiment 1: score all 20 tasks across round 0 through up to round 3, record observed counts and stop reasons; separate forced-round benchmark from normal early stopping. | 20 normal and 20 forced tasks, observed draft counts 40/80. |
| 43 | Compare score lift, per-round gain, variability, negative revisions and acceptance rate. Distinguish critic threshold from judge-based acceptance. | Independent raw score/acceptance and negative revision reconciliation. |
| 44 | Record actual token counts, configured price basis, search/embedding costs and latencies; missing live values remain null/Pending; compare cost per accepted answer against forced-round policy. | Separate scripted ledger units; actual provider tokens/cost/latency null. |
| 45 | Train/acquire lessons only on tasks 01–10, freeze store, run held-out 11–20 under memory OFF/ON with otherwise identical conditions and no test-time writes. | Ten acquisition, frozen 13 rules; ten paired held-out tasks, no writes. |
| 46 | Report paired first-draft lift, uncertainty and per-task differences (no presumption of improvement). | Mean paired lift zero with descriptive bootstrap interval; no efficacy claim. |
| 47 | Generate matplotlib score/cost-vs-round chart and memory ablation chart/table; save machine-readable results and results.md. | Both Matplotlib charts, paired results and canonical JSON report. |
| 48 | Run deterministic regression and adversarial/failure probes; implement live preflight, authorization and independent arithmetic checks. | 491 exact-scope tests, audit, failed-live preflight exit 2. |

## Batch 07 — tasks 49–56

Original implementation evidence: [Batch 07 handoff](BATCH-07-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 49 | Build task/audience/requirements inputs, offline default and memory controls. | Actual Streamlit inputs, offline default and control tests. |
| 50 | Display the actual graph's live progress and round history; render safe markdown and linked evidence. | Real graph history and safe evidence display; real browser result screenshot. |
| 51 | Present five-part rubric, critic issue quotes, search queries and revision changelog. | Critique/issue/queries/changelog shown and validated. |
| 52 | Show side-by-side drafts and difflib additions/deletions, score trends, best draft and stop reason. | Adjacent difflib drafts, score trends, best round/stop reason. |
| 53 | Add lesson retrieval/extraction views, local review/reset and frozen snapshots. | Actual lesson review/reset, digest-bound frozen store, held-out isolation. |
| 54 | Add per-round usage, evaluation report view, download/export and explicit offline/live badges. | Usage and evaluation chart/download views; 5 browser downloads rechecked. |
| 55 | Handle stale state on configuration changes, failures, cancellation/limits and accessibility/responsive behavior. | Stale/cancel/budget/failure, keyboard, mobile viewport tested. |
| 56 | Test AppTest, real local Chromium at desktop and narrow widths, export correctness, and no accidental real calls. | 510 full suite, real Chromium 6 screenshots, independent export audit. |

## Batch 08 — tasks 57–64

Original implementation evidence: [Batch 08 handoff](BATCH-08-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 57 | Complete app documentation and tests, pin actual source revision, inventory all tracked files/exclusions. | Immutable pinned 168 entries, 88 indexed/80 exclusions, zero unreadable. |
| 58 | Generate exact meaningful, non-overlapping AST-backed source block ranges and stable IDs; audit fallback parser and coverage. | 1,097 ranges; 1,780 independent AST units; 9,620 nonblank lines covered. |
| 59 | Derive functional domains/technical layers from actual blocks, including mixed files; do not set target counts arbitrarily. | 23 populated responsibilities, 26 mixed files, 13 technical layers. |
| 60 | Map source-supported dependencies and hard prerequisites, audit history and unresolved references, construct dependency-informed replay. | 2,975 pairs/3,228 hard constraints; zero hard violations, one static cycle. |
| 61 | Generate versioned project-specific source/data/artifacts; each file has one empty creation event before first block. | Versioned asset data; 88 file creations, 1,185 events. |
| 62 | Reuse authorized repo IDE infrastructure while preserving mandated layout, exact source, stepwise reveal, color/shape, connections, explorer and navigation behaviors from AGENTS.md. | Local and deployed real canvas/editor/tree, history, source copies and controls. |
| 63 | Generate source/dependency/domain coverage and actual Git history; validate all counts, source excerpt copies, replay, migration if applicable, and all IDs. | Eight actual source commits; every exact block and session prefix checked. |
| 64 | Test deterministic rebuilds, every step forward/backward, scope/layout/selection and actual Chromium acceptance at desktop/narrow widths. | 41 deterministic assets; 2,370 real DOM transitions and 1,097 clipboard copies on local AND deployed browser. |

## Batch 09 — tasks 65–72

Original implementation evidence: [Batch 09 handoff](BATCH-09-HANDOFF.md).

| Task | Original requirement | Independent acceptance finding |
|---:|---|---|
| 65 | Independent review of all requirements, evidence and baseline hashes, pin and artifact consistency. | Independent source/byte/baseline/replay/results review plus this matrix. |
| 66 | Re-run locked app tests, all probes and offline benchmark; independently reproduce usage and quality summaries. | Fresh exact historical subsets, full tests, regenerated probes and raw metric audit. |
| 67 | Run CI with baseline preflight, app tests, browser application smoke, IDE regeneration and exact-source browser tests. | Existing two workflows on verified IDE commit; rerun on release commit. |
| 68 | Verify UI screenshots and critical controls; fix failures and repeat actual browser tests. | Reviewed actual local app, local IDE and deployed browser screenshots/controls. |
| 69 | Document commands, architecture, rubric, actual results, limitations and live authorization/calibration steps. | RELEASE-GUIDE.md: commands, architecture, rubric, measured scripted results, pending live/human steps. |
| 70 | Publish versioned static IDE to public GitHub Pages; validate assets, pin, final counts and interactions on the deployed version. | 36 HTTPS public asset byte checks plus full actual Chromium acceptance on versioned Pages URL. |
| 71 | Update catalog to 6/20 and recompute totals from verified inventory; preserve prior entries and links. | Computed all 10 completed project inventories and preserved prior catalog links; 6/20 AI agents. |
| 72 | Record final acceptance handoff, exact commits, CI, source, audit and public links, with all pending live metrics explicitly identified. | Batch 09 handoff, exact source/IDE pins, checks, public link and pending external work. |
