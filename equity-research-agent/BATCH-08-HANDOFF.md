# Batch 8 / 15 — Adaptive Replanner and LangGraph Orchestration

**Scope:** Project 6 / 20 as assigned in the prompt (source plan Day 07).
Actual adaptive research-phase workflow complete for pinned fictional inputs
and scripted model services. External model/market/news runs Pending.
No plain ReAct comparator, report renderer, UI/IDE, catalog listing or release.

## Published inputs and repository preservation

- Started at published Batch 7 commit
  `75af700d2fdbfac2b661bf45523d9a76acb17ff4`, root tree
  `4e3f965603d76b579a6240ff98132615c20e6a21`.
  Verified local target subtree `2c3c6bdbbce5d97a38396362abc54ca47b2aea8c`
  and project subtree `27b98504f945dc43b630d49e8d9ec50a55a7d411`
  match published bytes. AGENTS.md blob
  `a3f2eb969d30289ec08f05b50c1aef59f067cc67` unchanged.
  Read earlier handoffs, actual state contracts, planner, executor,
  provider/cache tools and numeric ledger/verification. Before editing,
  actual full suite **316 passed in 26.45s**.
- Main independently advanced to `f6669167f1a81cefe69f54a633318c85374381d7`,
  tree `dfbb0fed8824cdaae0fd5275c5dbb2442f462805`. GitHub comparison
  showed only the separate self-critiquing-writer release, its workflow,
  release receipt and catalog diff. Target tree and AGENTS.md unchanged;
  latest catalog blob `96af76a285199771676b876665a6c67783bf7206` lists
  Self-Critiquing Technical Writer as completed project 6 / 20. Preserve
  that actual catalog exactly; the user's original equity batch label
  conflicts with the newly released entry, so reconcile numbering at
  the final release only, not in Batch 8. No overwrite or unrelated edits.
- Original baseline's six tracked source/license blobs, fixture source and
  expected answers, baseline and enhanced dependency locks, Batch 2
  schemas and prior evidence artifacts preserved. New research-phase
  state is deliberately separate from the strict original ResearchState
  report contract. No invented source records, report or revision.
- Tested application subtree: **61341f4576c1cb9ab0a857e9ce3ea1a477a17932**.
  Git commit containing this handoff is the exact authored Batch 8 revision.

## Seven tasks — reconciliation

| Task | Actual completion |
| --- | --- |
| 1. StateGraph | Seven actual LangGraph nodes, explicit conditional edges, private single-use local session, typed serializable immutable GraphState snapshots, separate original transport/numeric ledger. |
| 2. Structured Replanner | Actual structured continue/modify/finish with evidence-derived dated margin investigation keys, immutable completed steps, exact dependencies, no-progress/duplicate/drop validation and eight-section checklist; ALPHA expanded from 8 to 12 total executed steps. |
| 3. Whole-run budgets | One ModelBudget/cancel/deadline across plan, execution and amendments; actual step/tool/model/validation counts, token metadata or null, separate terminal rate-limit and permission failures. Peer fan-out stops new fetches after hard source faults. |
| 4. Monotonic accounting | Append-only plan history, immutable receipt/attempt/event snapshots, explicit cumulative counters, graph-input-prefix coherence, terminal validation and one-time session invocation; cancellation drains blocking work. |
| 5. Routing/guard tests | Initial validation, plan, execute, replan, continue, modify, finish, fail, handoff, exhausted/cancelled and actual GraphRecursionError guard; no invented decisions on hard-stop paths. |
| 6. Deterministic services | Controlled invalid initial/replan structures, no-progress, duplicate/unauthorized/fabricated references, missing/injected evidence, bounded fan-out, malformed tool outputs, cancellation, rate limits, timeout, token unknown/ceiling, isolated concurrent sessions. Actual saved events plus test outcomes. |
| 7. Actual offline integration | Three full graph executions with genuine fixture subprocess and SQLite cache; a meaningful evidence-triggered plan amendment, two partial runs; three separately observed boundary runs. Verified full canonical typed logs. |

## Changed files

All application paths relative to project/ unless noted.

| File | Function |
| --- | --- |
| `orchestration.py` | actual StateGraph, GraphState/ResearchSnapshot/RunEvent/RunTrace, bounded single-use session and terminal handoff |
| `replanner.py` | ReplanDraft, coverage checklist, current-step/replacement policy, prior-period margin candidates and trigger audit |
| `orchestration_verify.py` | full trace revalidation, actual dispatch scope/visible operand checks, numeric replay, event and plan/receipt reconciliation |
| `agent_model.py` | replanner phase, cooperative cancellation, shared actual reported-token cap/unknown policy, distinct model rate-limit status |
| `planner.py` | revision-aware PlannedResearch and fixed dated investigation policies; original initial-plan constraints retained |
| `evidence_registry.py` | factor exact request-scope check for trace verifier; date-scoped margin evidence view |
| `executor.py` | bounded historical-period calculation support, cancellation signal, hard provider failure stop |
| `peer_tools.py` | latch terminal provider permission/rate/quota failure, remaining peer entries cancelled/no actual fetch |
| `tools/orchestration_probe.py` | actual graph probe on three primary fictional issuers, exact canonical trace verification |
| `tools/orchestration_boundaries.py` | actual fan-out, repeated no-progress and cancelled paths |
| `tools/orchestration_events.py` | readable SHA-256/event inventory generator and check |
| `tests/test_orchestration.py` | 37 additional graph/terminal/validation/budget/integrity tests |
| `docs/orchestration.md` | actual graph, contracts, policy, limits and commands |
| `evals/batch8-graph-{alpha,beta,gamma,fanout,no-progress,cancelled}.json.gz` | six full canonical compressed typed trace artifacts |
| `evals/batch8-event-index.json` | readable actual transition, result ID, attempt, amendment, coverage and hash inventory |
| `evals/batch8-test-summary.json` | exact actual full-suite result/cases and trace summary |
| `README.md`, `results.md`, `evals/README.md` | status, reproducibility and results |
| `../BATCH-08-HANDOFF.md` | this handoff |

## Actual architecture and budgets

See [orchestration documentation](project/docs/orchestration.md) for the
actual graph diagram, typed contracts and fixed policy. Verified official
LangGraph Graph API and recursion-limit documentation; installed/pinned
LangGraph 1.3.4, LangChain 1.7.0, langchain-core 1.9.5,
langchain-openai 1.8.10, Pydantic 2.14.4, OpenAI 2.54.0. Actual graph:
START → validate → plan → execute → replan; continue/amend loops to
execute; finish derives coverage → report_handoff → END. Any hard failure
routes to fail → report_handoff → END. GraphRecursionError is separately
observed by outer guard; no fabricated graph-node event. No model request
on invalid preflight or pre-cancellation. Hard stops may prevent the next
replan invocation; the reason and actual edge are recorded.

Within a run, one private temporary cache/gateway, one immutable ledger and
one shared monotonic ModelBudget. Max 12 executed steps (including failed),
six logical admitted calls per step, whole-run tool cap default 60, default
model cap 40, validation retries globally six and max two per structured
call, 300-second default wall deadline, 40 graph supersteps. ALPHA probe
sets max model calls to 60 at run creation, never changes it. Optional
reported-token limit stops next calls on cap crossing or missing usage;
one call may cross it, no provider-side hard total token guarantee. Scripted
usage absent, not zero. Source gateway has its own per-request timeout and
three attempts default; terminal permission/auth/quota/rate stop other
dispatches and peer fan-out fetches; no unauthorized retry. Cancellation
is cooperative for synchronous model invocation, with bounded SDK timeout
and gateway child process draining. A blocked/hanging external model is not
claimed to be forcibly terminated. No restart/resume, cross-run state
sharing, durable persistence or untrusted remote service; unique run key
and fresh model instance per session. Original fixture facts and transport
records stay independent of immutable logical step receipts and model
summaries, so multi-transport/cache use does not create fake captures.

Replan amendments keep eligible remaining step IDs/semantics and actual
completed result IDs. Dated previous fiscal periods are offered only
when a completed source step actually produced approved revenue and
three income ingredients (not the latest period already assigned to
the main margins step). Historical-review calculations only use those
periods and the named prerequisite. No progress amendment is invalid.
Finish derives research coverage from credited StepReceipts; cross-cutting
sections indicate evidence availability rather than validated final
qualitative analysis. Complete/partial/failed are code-derived; cancellation,
exhaustion and permanent failure retain the actual coverage but withhold
report handoff. ReportSpec and comparator are not built here.

## Actual six saved runs

| Case | Terminal outcome | Plans | Executed steps | Admitted tools | Scripted model calls | Validation retries | Node events |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ALPHA, four dated investigations | completed, 8/8 sections | 2 | 12 | 27 | 41 | 1 | 56 |
| BETA | partial, news unavailable | 1 | 8 | 15 | 28 | 0 | 40 |
| GAMMA | partial, peer valuation partial | 1 | 8 | 15 | 28 | 0 | 40 |
| ALPHA fan-out | exhausted: tool cap | 1 | 1 | 6 | 3 | 0 | 10 |
| ALPHA no-progress | exhausted: validation | 1 | 1 | 1 | 6 | 2 | 12 |
| ALPHA cancelled before plan | cancelled | 0 | 0 | 0 | 0 | 0 | 6 |
| Total | six separate actual graph invocations | 6 | 30 | 64 | 106 | 3 | 164 |

ALPHA's initial 8-step plan became 10 *remaining* steps after two completed
steps; added four distinct earlier fiscal date investigations (2021-12-31,
2022-12-31, 2023-12-31, 2024-12-31) from actual approved observations.
No repeated step and maximum total executed 12; every new step's result
points to plan revision 1 and credited evidence. This all-period scripted
case specifically exercises the cap; a separate test selects a single
prior period by actual operating-margin contrast, not invented decline
or model reasoning. The three full probes each had at most five admitted
tools in any step. Boundary fan-out reached six, denied injected/duplicate/
over-budget calls, with actual tool budget exhaustion. Across six separate
runs: 35 typed fixture transport invocations, 23 actual fixture attempts,
12 cache hits, 0 market/news SDK HTTP starts and 0 external model calls.
106 local scripted model boundary invocations are not provider metrics.
No usage or spend is inferred. The event index has actual elapsed
milliseconds, not live latency or performance comparisons.

[Actual event index](project/evals/batch8-event-index.json) SHA-256:
`c168dcc09fef7dada947a0f59181d66d293e07d9c6be941a7ab5f1a10990e335`.
All six complete canonical trace bytes are compressed for storage; the index
lists hashes of both compressed and canonical files, actual graph node
ordinals/counters/plan and result IDs, amendment evidence, and full numeric
verifier results. Replay checks the prior independently recomputed numeric
DAG, exact source scope and visible operands, typed receipt and goal
completeness, actual amendment policy and event lifecycle. Quarantined
data cannot gain credit. These are actual *fixture* execution traces,
not source-coordinate historical chronology, genuine LLM reasoning,
market evaluation or final report quality.

## Actual commands and results

From project/ (locked Python 3.12, offline):
- `uv lock --check --offline` — resolved 96 packages.
- `uv run --locked --offline python verify_baseline.py` — six unchanged blobs.
- `uv run --locked --offline python tools/schema_manifest.py` — 31 existing fingerprints/two module hashes.
- `uv run --locked --offline python fixtures/generate_fixtures.py --check` — twice identical to original manifest.
- `uv run --locked --offline python fixtures/check_expected.py` — 20 passed.
- `uv run --locked --offline python tools/peer_manifest.py` — 15 reviewed fictional pairs verified.
- `uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json` — 29 tools, 485 nodes, 1,038 edges; exact prior source replay.
- `uv run --locked --offline python tools/agent_probe.py --verify evals/batch7-component-probe.json` — prior four independent component runs verified.
- `uv run --locked --offline python tools/orchestration_probe.py --output evals/batch8-graph-alpha.json.gz --symbol DEMO-ALPHA --amend --all-periods --invalid-initial --max-model-calls 60` — completed, exact counts above.
- Same probe with `--output evals/batch8-graph-beta.json.gz --symbol DEMO-BETA`, and GAMMA equivalent — partial, above.
- `uv run --locked --offline python tools/orchestration_boundaries.py evals` — six-call tool-budget, no-progress validation, cancelled paths.
- `uv run --locked --offline python tools/orchestration_events.py evals` then with `--check` — indexed and verified 6 actual traces, readable event index byte-identical.
- `uv run --locked --offline python tools/provider_smoke.py --preflight` — offline, false live flag, no Tavily key, no active grant; installed source SDK versions match.
- `uv run --locked --offline pytest -q --junitxml=/tmp/batch8-candidate-tests.xml` — **353 passed in 67.18s (0:01:07)**, 316 prior + 37 new, exact stdout and per-case list in [test summary](project/evals/batch8-test-summary.json).

During development the rate-limit assertion initially expected two
attempts instead of the actual default three. Corrected the assertion;
a scope-check refactor also initially dropped the local manifest binding
and caused safe quarantines. Restored the binding, reran the tests and
regenerated all six traces. Final consistency guard validates input
graph state prefix and actual terminal event. No failed intermediate
trace substituted for a successful final measurement.

## Batch 9 prerequisites and limitations

Use actual `RunTrace`/ResearchSnapshot, typed receipts and exact
RegistrySnapshot tool values as an adapter for comparison, not legacy
baseline output. Comparator must be a separate plain ReAct architecture
with same evidence eligibility, model/settings, tool/time/model/retry
budgets and source snapshot; report renderer and quality evaluation are
later work. No automatic source access or LLM authorization. Real model
trial needs explicit fictional-input authorization, model and API key.
Live market/news ingestion additionally needs verified source rights
and retention/model-transmission authorization, appropriate grants and
credentials, and point-in-time/vintage evidence. Original two-ticker trial
Pending 0/2. No claim of production system, live token/cost measurement,
investment analysis, advice, recommendations, or model comparative
performance. No catalog entry or coordinate IDE yet. Stop after Batch 8.
