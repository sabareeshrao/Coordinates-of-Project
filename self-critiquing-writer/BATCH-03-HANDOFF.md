# Day 06 Batch 03 — LangGraph actor / critic / revisor workflow

**Local acceptance: PASS for Tasks 17–24.** Actual compiled, offline LangGraph execution
with complete round history and failure-aware selection. Persistent memory, independent
judge/calibration, real provider calls, measured results, app, IDE and release are later
batches. Live provider execution remains **Pending**.

## Task-by-task acceptance

| Task | Status | Implementation and evidence |
|---|---|---|
| 17: Define graph state and immutable history | Pass | [GraphState and GraphResult](project/src/technical_writer/graph.py), immutable append-only tuples, exact prior fingerprints, attributed RoundHistory, immutable node and search events with attempt linkage; frozen contract and JSON round-trip tests. |
| 18: Actor and initial research | Pass | Actual initial_search/actor nodes use at most three deterministic topic/requirement queries, exact pinned task, audience, all requirements, optional top-five supplied lessons, word budget, run-owned evidence and validated citations. Zero/one/two/three search bounds, lesson isolation, empty/invalid evidence and actor failure tests. |
| 19: Critic prompt and rubric | Pass | Actual critic node, separate review prompt with five anchored criteria, issue evidence quotes, issue explanations/fixes and at most three targeted queries. Role scope tested; no Judge or extractor dispatch in loop. |
| 20: Validate critique | Pass | Existing strict Batch 02 contracts actively enforced by graph; revalidate current fingerprint, round, exact spans, 1–10 integer scores and local Decimal mean, exact known requirements and safe bounded queries. Graph tests reject invented quotes, extra score, wrong type, missing issue, unsafe/excess queries. |
| 21: Ground revision search | Pass | [Pinned supplementary corpus](project/evals/graph-corpus.jsonl) separately authored; real graph search node retrieves new candidate excerpt, records unique evidence IDs, empty/duplicate/rejected/error events and attempts. If requested queries retrieve no new evidence, preserve best and stop. Zero requested queries explicitly reported, existing-evidence revision permitted. |
| 22: Revisor and changelog | Pass | Exact prior draft and critique plus new evidence IDs, one changelog per issue, at least one new citation if novel results, preserve unrelated prior exact citations, bounded length and all evidence matches. Invalid issue, missing/fake quote, discarded protected citation, missing novel citation and overlength rejected before appending; previous best retained. |
| 23: Conditional routing, stopping and selection | Pass | Actual StateGraph directed conditional edges, quality >=8, gain <0.3, cap 0–3, deadline/attempt/token/response overrun guards and provider/contract failures. Stable highest eligible evaluated mean, earliest tie; failure after earlier rounds preserves best, unscored partial draft remains traceable but ineligible. |
| 24: All termination/failure tests and offline traces | Pass | [90 new graph tests](project/tests/test_batch03_graph.py), [259 full test cases](project/results/batch03-pytest.xml), [20-task probe](project/results/batch03-probe.json), [independent audit](project/results/batch03-audit.json) and three complete named traces. Tests cover exact threshold, +0.2 vs +0.4, decline/plateau, cap and priority, initial or later provider/validation/budget failures, no queries and novel search. |

## Actual local execution

- `uv lock --check --offline`: existing 83 package lock unchanged.
- `uv run --locked --no-sync pytest -q --junitxml=results/batch03-pytest.xml`:
  **259 passed, zero failures/errors/skips**, 169 inherited + 90 new.
- `uv run --locked --no-sync python tools/probe_batch03.py`: actual LangGraph runs
  on all 20 tasks, 40 drafts, 40 critiques, 20 revisions, 80 scripted model and
  80 scripted search attempts; **0 real provider attempts**, cost null. Seven
  threshold stops, thirteen diminishing-return stops: designed fixture trajectories,
  not quality statistics. Every revised draft references the supplemental candidate.
- `python tools/audit_batch03.py`: PASS, independently reconciled raw scores, selected
  rounds, exact identities, attribution, changelogs, traces, usage and test inventory.
- Re-executed Batch 02 probe; byte-identical to earlier committed capture. Existing
  baseline notebooks, locks, registry, rubric, earlier tests/results and catalog preserved.
  CI independently runs prior tests and probes, baseline preflight, new full test suite,
  new traces and audits, and uploads evidence.

| Actual graph trace | Scripted critic scores | Termination | Selected round |
|---|---|---|---|
| [T01 HNSW/IVF](project/results/batch03-trace-T01.json) | 6 → 8 | quality_threshold | 1 |
| [T02 B-tree](project/results/batch03-trace-T02.json) | 6 → 6 | diminishing_returns | 0 (earliest tie) |
| [T03 transaction isolation](project/results/batch03-trace-T03.json) | 6 → 5 | diminishing_returns | 0 (previous best) |

A separate regression fixture exercises the hard three-revision cap with rising
scores, as well as stop precedence at that cap. The saved normal task traces are
intentionally one-revision cases.

## Design decisions and limitations

- Up to three initial search attempts (including retries). Requested follow-up queries
  must produce novel candidate evidence for a research-backed revision; explicit
  no-query situations may revise using existing evidence. Failures are recorded and
  stop rather than inventing sources. New evidence may be another excerpt of the
  same canonical source; source/quote matching is not factual verification.
- Preserve exact citations of claims without directly quoted issues. A targeted
  claim can be removed or reworked. Semantic equivalence, relevance and completeness
  cannot be guaranteed by citation identities alone; independent grading in Batch 05.
- Tested all 20 tasks with no live network. Authored excerpts and scripted critic
  trajectories are not real retrieved documentation, factual verification, observed
  quality changes or costs. Live API credentials, exact dynamic request approval,
  actual billing and real independent labels remain unverified/Pending.
- Reproducible traces omit runtime elapsed_ms rather than inventing a fixed timing.
  The actual run result retains measured local ledger elapsed_ms and all attempts.
  Memory retrieval is injection-only in Batch 03; no lesson persistence/extraction
  nor judge occurs in the writer.
- No project catalog update or claims of deployed UI/IDE. Next: **Batch 04 Tasks
  25–32 — persistent lesson memory, extraction, embeddings, deduplication and
  bounded retrieval with held-out isolation.**

See [graph architecture and run commands](project/docs/batch03-graph.md).
