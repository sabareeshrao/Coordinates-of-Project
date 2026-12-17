# Adaptive research graph (Batch 8)

The enhanced application now executes an actual local **LangGraph StateGraph**
using the independently tested structured planner, step-local executor and
verified numeric tool ledger. This is the research phase only. It is not a
report renderer, a plain ReAct comparator, a trading agent, or the educational
source-construction replay.

## Actual routing

```mermaid
flowchart TD
    Start([START]) --> Validate[validate]
    Validate -->|valid| Plan[plan]
    Validate -->|blocked or cancelled| Fail[fail]
    Plan -->|validated initial plan| Execute[execute]
    Plan -->|failure or budget| Fail
    Execute -->|one receipt, no hard stop| Replan[replan]
    Execute -->|hard stop| Fail
    Replan -->|continue or validated amendment| Execute
    Replan -->|finish| Finish[finish: evidence coverage]
    Replan -->|invalid/exhausted/cancelled| Fail
    Finish --> Handoff[report_handoff]
    Fail --> Handoff
    Handoff --> End([END])
```

`orchestration.ResearchSession.run()` calls the compiled graph's invoke
method with a typed GraphState and an explicit 40-superstep recursion limit.
The actual installed LangGraph 1.3.4 StateGraph/add_node/add_edge/
add_conditional_edges/compile/invoke APIs are used; official
[Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) and
[recursion-limit guidance](https://docs.langchain.com/oss/python/langgraph/graph-api#recursion-limit)
were checked. The graph contains seven nodes; the outer recursion guard
records a distinct event if LangGraph stops before terminal nodes can execute.
This guard is not an invented graph node. Malformed manifest/dataset or
insufficient initial plan capacity is rejected during typed preflight before
graph invocation. The validate node additionally checks model identity and
cancellation/deadline before any model request.

## Contracts and isolation

- `RunManifest` is the immutable user input (fictional target, explicit peers,
  benchmark, as-of, dataset, model and budget). A session is single-use,
  locked against concurrent invocation, with its own model budget, registry,
  fixture gateway and temporary SQLite cache. The cache is disposed of after
  the synchronous graph returns. Create a new manifest with a unique run key
  and fresh model instance for every new run; never reuse the same script/model
  instance across concurrent runs. The trusted local caller owns the model.
  No globals carry run state, no shared default disk cache, no checkpoint or
  resume API and no public unauthenticated service. Compilation is private
  to the session and cannot reset the budget.
- GraphState contains a serializable immutable `ResearchSnapshot` and routing
  label; the same session owns the local service objects outside serialized
  state. Tuples preserve planner outcome, ordered plan revisions, StepReceipt
  and ReplanOutcome records, ModelAttempt records, event snapshots, usage,
  section checklist and terminal outcome. Actual ledger values/transport
  events remain in a separate typed RegistrySnapshot, not mutable model prose.
  RunTrace is the research-phase wire artifact with both snapshots; it
  retains the existing v1 manifest/ledger contracts. Stable source IDs
  are independent of logical step/tool-call IDs and transport IDs.
- Original ResearchState (Batch 2 schema) is still the stricter *report*
  contract with a ReportSpec and one source provenance event per logical
  request. Batch 8 intentionally uses a separate research-phase snapshot:
  the actual Batch 6 peer invocation may have mixed cache hits and multiple
  original captures, and the report is not built yet. No invented capture,
  model summary or ReportSpec to fit the earlier shape. Later report
  construction must bind actual result/evidence IDs, not equate logical
  dispatches with transport attempts.
- All accepted tool outputs undergo the prior exact scope and pinned
  numeric verifier. Quarantined unverified tool records are never credited;
  a failed/cancelled step cannot claim evidence. No source prose, raw errors,
  commands, credentials or arbitrary URLs in replan prompts. Only bounded
  fiscal quantities and evidence identities, section statuses, remaining
  keys and actual available prerequisites. A model cannot author facts.
- Event records are appended when a real graph node enters and returns.
  Their ordinal and cumulative counts are immutable; the active plan/result
  IDs plus receipts reconstruct the exact step lifecycle. Model calls,
  logical dispatcher calls (including failures), transport invocations and
  individual retry attempts are independently counted. The handoff node
  records readiness only for completed/partial evidence coverage, not a
  rendered report. No handoff on quarantine, failure, cancellation or
  exhausted budgets. Reports and final section-quality assessment are later.

## Replan validation and meaningful new work

After each executed step with available budget and no hard stop, ask
`ReplanDraft` using the same ModelBudget. Continue must have an eligible next
step; modify must keep all eligible remaining steps (can reorder), exclude
executed/blocked steps, and respect real completed prerequisite IDs, strict
stable step meanings, ordered dependencies and the residual **whole-run**
step cap. An identical replacement or unknown, repeated, omitted eligible,
forward-dependent or fabricated key is invalid and can only be re-asked
within bounded validation policy. When a prerequisite failed, explicitly
record blocked step IDs and remove them via modification (or finish with
unmet sections). Finish may be early, but the model cannot choose its status.

Supplemental investigations are intentionally narrow: after the historical
revenue step actually completes, compute the set of earlier fiscal period
ends with all four verified revenue/profit observations. Only these keys
(`margin_review_YYYY-MM-DD`) are offered. The latest fiscal period is reserved
for the existing margins step, so no duplicate calculation for that period.
Each accepted new step uses the named completed revenue prerequisite, exact
period-scoped source operands and three deterministic margin calculations.
Trigger evidence IDs are recorded on the amendment. With five observations,
four distinct earlier periods are possible, so the full eight-step initial
plan can expand to 12 total (not 8+12). The probe chooses optional prior fiscal
periods from actual observed ingredients; its single-period mode chooses
the largest absolute operating-margin contrast using Decimal. The all-period
mode exercises the cap. This is a scripted decision, not learned reasoning
or an assertion of economic causality.

Coverage is recomputed from receipts, not a model's complete/partial claim.
Each primary section is available only from a completed matching step,
partial only with credited evidence; otherwise unavailable. Risk/provenance
may be assigned to an explicit cross-cutting step or attached to the
appropriate initial topic; they represent research evidence availability,
not a finished risk assessment or a guarantee that a later narrative is
correct. Margin investigations add evidence to risks/limitations rather
than substituting for primary margins. The checklist enumerates all eight
sections (and reason for each unavailable or partial section). A normal
finish is completed if all eight available, partial with some evidence, or
failed with none. Hard stops remain cancelled/exhausted/failed even if some
or all sections were gathered; the actual partial coverage remains visible.

## Bounds and failure policy

| Control | Actual enforcement |
| --- | --- |
| Steps | At most 12 / stricter manifest cap, counted once by immutable StepReceipt; amended plan size includes all earlier executed steps including failed ones. |
| Tool calls | Max six per step and manifest whole-run cap, reserved before invocation; fan-out serial admission, duplicate requests denied. Each gateway request has its separate finite attempt/deadline cap. |
| Model | Shared max_model_calls; initial plus max two local-validation retries per structured call and global max_validation_retries. Permanent model failures and rate limits are distinct, not retried. |
| Time | Single monotonic run start, checked before graph/model/dispatch boundaries and after blocking work. Model SDK deadline min(20s, remaining); fixture process cancellation/deadline enforced by gateway. Synchronous model cancellation is cooperative: drain return/timeout, then discard response, do not claim an instantaneous process kill. Drain can exceed the deadline; success withheld. |
| Token metadata | Each ModelAttempt records actual provider usage if supplied. Unknown usage remains null, never estimated as zero. Optional reported-token ceiling stops further calls if reported sum reaches/exceeds limit or if usage missing. This is a post-call accounting cap, not a guaranteed hard provider-side token ceiling; one call can cross it. No resetting on amendment. Default has no additional reported-token ceiling; SDK per-response cap and model-call bounds apply. |
| Source failures | Gateway bounded retries for authorized transient/rate/timeout errors only; permission/auth/quota/live-disabled never retried. On terminal rate/permission fault stop step dispatch and whole run; peer fan-out emits typed cancelled/no-fetch audit for remaining peers. No automatic fictional fallback. |
| Recursion | 40 LangGraph supersteps, independently of manually enforced limits; stricter override test records actual GraphRecursionError guard. |
| Cancellation | External Event before model/tool/graph transitions; combined deadline/cancel signal travels into provider gateway, which drains/terminates child process. No further dispatch or model calls after observed cancellation. |

A hard stop can prevent a replanner invocation after a receipt. This is
recorded as a real execute→fail or replan→fail edge with the exact reason,
not a fabricated finish decision. Invalid replanner output consumes actual
model attempts. The local trusted caller must not mutate session internals;
resume after crash, externally enforced hard model termination, multi-user
durable storage, and real LLM/provider performance remain unsupported.

## Reproduce and inspect

From project/ (no keys, real providers or network needed):

```bash
uv run --locked --offline python tools/orchestration_probe.py --output /tmp/alpha.json.gz --symbol DEMO-ALPHA --amend --all-periods --invalid-initial --max-model-calls 60
uv run --locked --offline python tools/orchestration_probe.py --output /tmp/beta.json.gz --symbol DEMO-BETA
uv run --locked --offline python tools/orchestration_probe.py --output /tmp/gamma.json.gz --symbol DEMO-GAMMA
uv run --locked --offline python tools/orchestration_probe.py --verify evals/batch8-graph-alpha.json.gz
uv run --locked --offline python tools/orchestration_events.py evals --check
uv run --locked --offline pytest -q
```

The six saved GZIP files contain canonical JSON with complete typed
fixture traces (compressed to keep repository size reasonable); use
`gzip -dc <file>` to see exact bytes. The readable event index records
actual transitions/counts/result IDs/amendment evidence and SHA-256
for each compressed and uncompressed trace. The additional boundary probe
generates observed fan-out exhaustion, no-progress validation exhaustion
and pre-cancellation cases in a supplied local directory. Replay verifies
the pinned source/numeric DAG, exact approved record IDs, actual request
scope, visible operands and producer identities, independently calculated
numeric values, step completeness, amendment policy and event order/counts.
This is inspection/re-verification, not re-execution of model decisions.
Fresh run timestamps and invocation IDs differ. The verifier reuses policy
and normalizers; it is not an independent external audit.
