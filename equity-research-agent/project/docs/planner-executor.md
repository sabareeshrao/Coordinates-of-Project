# Structured planner and bounded step executor (Batch 7)

This batch implements two independently callable components. The pinned
fictional dataset and Batch 6 five-tool registry remain authoritative.
There is **no adaptive planning/execution graph**, whole-run planner loop,
ReAct comparison baseline, final report synthesis, UI, or public runtime.
The local demonstration deliberately invokes only selected steps rather
than running the whole plan. No investment advice, forecasts, price targets,
recommendations or trading.

## Verified integration and choice of equivalent

Reviewed official [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents)
and [ChatOpenAI structured output and usage metadata](https://docs.langchain.com/oss/python/integrations/chat/openai)
documentation. Installed locked versions observed: langchain 1.7.0,
langchain-core 1.9.5, langchain-openai 1.8.10, langgraph 1.3.4, OpenAI
2.54.0, Pydantic 2.14.4. Inspected the installed
`ChatOpenAI.with_structured_output(schema, method, include_raw, strict,
tools, **kwargs)` and `langchain.agents.create_agent(..., middleware,
response_format, ...)` signatures. The official docs describe tool-using
agents as a model/action loop.

The project uses a **justified structured ReAct equivalent** instead of
giving create_agent native executable tools and accumulating an agent
message history. `LangChainStructuredModel` calls the actual LangChain
`ChatOpenAI.with_structured_output(schema.model_json_schema(),
method="function_calling", include_raw=True)` API. The schema is passed
as a JSON schema so the locally strict immutable Pydantic contracts
validate JSON arrays as tuples at the boundary. No executable application
tools are bound to the model. The installed SDK/runnable was exercised with
a controlled local HTTP response through httpx.MockTransport and actual
LangChain/OpenAI parsing, including the real usage-metadata field shape.
No external model call or performance measurement was made. A separate
mock adapter tests parameters and role separation.

The executor is a small explicit observe -> propose -> admit -> execute ->
observe loop; it **does not** use create_agent or claim a LangGraph
execution trace. This choice gives one serial, audited dispatch boundary
for every proposal, including a model's multi-action response, and rebuilds
a compact state projection rather than supplying the entire message
transcript. No reliance on prompt limits, recursion_limit, or a provider's
parallel-tool behavior for the hard six-call bound. Adaptive LangGraph
orchestration and plain ReAct comparison are future batches.

## Planner and existing state contracts

`plan_research(manifest, bundle, model, budget)` first verifies the supplied
`RunManifest` against the pinned fictional dataset, issuer/peer/benchmark,
as-of and initial `ResearchState` contract. Only approved preset identities and
an initial planning run are admitted. The model sees a target symbol,
configured peers/benchmark, cutoff and allowed topic/output/tool contracts,
not source documents. `PlanDraft` is a Pydantic structured response with
6–10 allowed ordered slots. Six primary topics are required exactly once;
the two cross-cutting sections (risks/limitations and provenance) can be
attached to primary topics or requested as independent evidence steps.
The implemented policy therefore produces 6–8 meaningful steps (no duplicate
or filler topics merely to reach ten); tests exercise 6, 7 and 8. The
model chooses ordering within prerequisites and attachment of cross-cutting
sections; goal text is canonical and not arbitrary model-authored instructions.

| Primary topic | Expected output | Permitted tools | Completion check |
|---|---|---|---|
| Business overview | metadata | get_financials | real business source record |
| Historical revenue | financials | get_financials, python_calc | five available annual revenues and exact full-window CAGR; shorter/unknown coverage partial |
| Margins | calculations | python_calc | three verified latest eligible fiscal margin ratios, with actual completed historical-revenue prerequisite |
| Price vs benchmark | prices | get_price_history, python_calc | same approved aligned price window, both return components and relative difference |
| Peer valuation | peers | get_peers_metrics | at least one configured peer, all comparison metrics comparable; individual valid metrics without a complete comparison are partial |
| Recent news/catalysts | news | search_news | verified attributable articles, no claim of causality; empty window no approved evidence |

Dedicated risk/provenance steps use verified financial evidence and actual
source warnings/audits, not model-generated risk claims. Cross-cutting
coverage identifies which evidence/warnings a later report can inspect.
This batch does not actually write the eight report sections.

`materialize` builds actual existing `Step`/`Plan` contracts with stable
`step_id = stable_id("step", run_id, topic)`; prerequisite keys are translated
into the exact future StepResult ID and must be produced by an earlier plan
step. Duplicate sections/steps, unknown expected outputs, tool hints or
dependencies, forward/cyclic dependencies and unexpected fields fail before
execution. The executor further requires the *actual completed* result from
the same registry to use that dependency. No invented result IDs,
reconstructed history or automatic fallback plan on model failure.

## Model interface, context and dispatch

`ModelBudget.ask` passes precisely one system role and one human role
containing canonical JSON for the **current** task. It checks a 24,000-byte
combined system/data payload ceiling (not a provider token estimate) and
32,000-byte local parsed-response cap. At most initial + two validation
retries per call, subject to the existing run limits (default 40 model
boundary calls, six validation retries and 300-second wall budget).
Permanent errors return a safe terminal outcome, not an unbounded retry.
The provider adapter requires an explicitly authorized model name and
OPENAI_API_KEY, API endpoint fixed, tracing disabled, temperature 0,
max output 4,000 tokens, SDK retries zero, per-request timeout no more than
20 seconds and remaining run time. Model/token metadata is recorded only
when returned, otherwise null. The offline `ScriptedModel` has no token
usage estimates; test-only controlled values are never real provider usage.
Model IDs/credentials/authorization are trusted local operator configuration,
never model parameters. No raw provider errors or rejected strings are saved.

`EvidenceRegistry(manifest, ToolSuite(...))` requires a fresh empty suite
and verifies the supplied manifest/dataset, then only admits the exact
newly appended actual ToolRecord after checking normalized source request
identity, venue, reporting/trading currency, dates, cadence, adjustment,
cutoff and approved source/cache context. It independently invokes Batch 6's
`numeric_verify.verify` against the complete ledger before admission.
Valid observations/actions/businesses/articles require original approved
evidence; computed values require independently verified actual inputs and
receive deterministic ApprovedEvidence IDs. No arbitrary lookup of the
unexecuted pinned fixture. Quarantine the run on malformed/forged tool
output; do not credit that result or dispatch further.

Each turn selects only the compact evidence from genuinely required,
completed prerequisite receipts and the current step's verified records.
The renderer omits raw text (including business descriptions, news titles,
excerpts, arbitrary URLs and vendor responses) entirely. It exposes
provenance-bound IDs, topic-appropriate dates/metrics, finite typed
quantities, metadata and safe diagnostic codes. The evidence view is
deterministically ordered latest-first and capped at 13,500 bytes;
omitted-count explicit. The original ledger contains the local attributable
source records, but the model sees no source prose or entire transcript.
Even a valid source may be adversarial; this is structural isolation, not
a claim that lexical prompt-injection detection is universally complete.
Only record/producer pairs included in the particular prompt may become
calculation operands. A later proposal must observe newly admitted results
in a new turn rather than inventing them inside the same parallel batch.

`execute_step(planned, step_id, registry, model, budget)` returns an immutable
`StepReceipt` with original `StepResult`, proposed-vs-admitted audit
events, original `ToolRequest` IDs/ordinals for each actual boundary
invocation, exact Batch 6 ToolRecord IDs and evidence IDs, model attempts,
finish references, limitations and terminal reason. It does not select or
schedule the next step. A caller shares the same run registry and ModelBudget
with the planner; once execution starts the registry binds the plan and
budget instance. Repeated step IDs/changed plan or mismatched run rejected.

Source argument schema permits only `security_id`; runtime chooses exact
target, optional configured benchmark and configured peers, not arbitrary
tickers, URLs or dates. The fixed price window is prior calendar year-end
through fixture cutoff; split-adjusted price-only returns. News uses 30
calendar days, max 10. Financials use existing annual history convention.
Calculate accepts `metric` and two `{producer_id,record_id}` operands; the
runtime constructs the Batch 6 CalcRequest with exact expected context and
actual alignment, never evaluates a model expression. Allowed metrics
are topic-specific. Full original batch6 source/valuation/currency/period
checks still apply. Role/goal and expected output are not model-writable.
Unknown tool, extra/duplicate/malformed argument fields, unobserved or
unapproved IDs, cross-scope requests, duplicates and over-limit proposals
are denied before dispatch. Only canonical normalized accepted arguments
are stored; rejected payloads retain a bounded digest and safe reason.
Malformed entire structured envelopes cause bounded validation retry and
a model-attempt outcome, not invented per-tool events.

The dispatcher serializes a batch of up to 16 proposals and reserves one
budget slot **before** any actual tool method invocation, including failed or
exceptional calls. At most min(6, run step cap) invocations per step and
remaining whole-run cap; no retry of identical admitted arguments within
step. Provider transport retries and peer multi-issuer requests are
separately metered in the real Batch 3/6 ledger (one admitted peer tool can
issue up to four transport requests). The executor takes at most 8
proposal/observation turns, validates bounded model attempts and cooperatively
cancels source calls using remaining wall-time via Event and existing gateway
timeout. SDK request timeouts are not an absolute process-kill guarantee;
no further tool is invoked after the deadline. Results are assessed from
typed evidence and expected goal independently of the model's finish
claim. Partial/failed results and exact diagnostic reasons are visible;
an invented finish reference never grants evidence. Tool-budget exhaustion
may still complete a goal if all required evidence was actually obtained.

## State projection and integration boundary

The existing core schema module hashes are unchanged. Call IDs and
StepResult IDs use the existing run contract; the independent StepReceipt
binds each logical tool request to the verified source/calc ledger record.
`registry.admitted_bundle()` returns a validated local DataBundle containing
only approved actual emitted observations/derived values/actions/businesses/
news and their exact original fixture provenance, source/payload metadata.
It does not manufacture per-tool source retrieval events (one logical peer
invocation can contain multiple distinct transport events and mixed cache
hits). This bundle is for local integration, never sent to the model.
`ResearchState` currently additionally requires a replan decision between
consecutive results and its own provenance/call accounting; Batch 7 does
not fabricate those decisions/events to serialize a full running state.
Batch 8 must map StepReceipt + exact transport records to appropriate
state/provenance contracts, preserve the original events/cache distinctions,
and integrate the actual adaptive graph. Do not treat the independent
exercise of selected steps as a full plan execution, report or model trace.
New execution generates new invocation IDs/timestamps; recorded fictional
trace replay checks typed receipts, actual ledger relationships, deterministic step
completion against the saved evidence and independent Batch 6 numeric/source
proof, not model output reproducibility or independent human review.

## Reproduce

From project/:

    uv run --locked --offline pytest -q tests/test_agent_components.py
    uv run --locked --offline pytest -q
    uv run --locked --offline python tools/agent_probe.py --output /tmp/agent-probe.json
    uv run --locked --offline python tools/agent_probe.py --verify evals/batch7-component-probe.json

No credentials required. The versioned probe contains actual local fixture
subprocess gateway/tool outputs, bounded scripted actions, validated results,
proof DAGs and safe traces. It exercises three fictional primary issuers and
an explicit separate adversarial fan-out run. It is not adaptive
orchestration, real market evidence, LLM quality, actual provider spend,
or actual model token usage. Live source and model access remain Pending:
no explicit authorization, no independent source-rights grants, no active
Tavily credential. The model adapter could separately be enabled only for
approved fictional input with explicit local authorization, a real model
name and OpenAI credentials; no such call has been made. Actual real market
data admission and terms are still blocked under prior policy.
