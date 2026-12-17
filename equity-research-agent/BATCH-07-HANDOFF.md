# Batch 7 / 15 — Structured Planner and Bounded ReAct Executor

**Status:** independently implemented and verified for the pinned fictional
dataset, deterministic scripts and controlled SDK responses. Actual external
model/live financial and news trials remain Pending. Project 6 / 20 (source
plan Day 07). No adaptive orchestration or future-batch work.

## Source revision and scope

- Published Batch 6: `a524d6bd0464f109d58218204d239be2545505f9`,
  root tree `dffc742e999a7dc0a10ce09675072a9a109208fa`. Local tested
  Batch 6 application subtree `d64bf37b89ef00550a6e5a7a2779afc997403804`
  is identical to published source. Before modifications:
  **275 passed in 12.80s**. Read AGENTS.md, catalog, earlier handoffs and
  actual state/source/calculation/ledger code.
- Main advanced independently during work to
  `b126aeb0aac4019ce9ce6bcc6623b4424e408da4`, root
  `89edda706e5c9085232b932394e99558f9774968` (Day 06 Batch 8).
  GitHub compare confirmed all 65 changed paths were unrelated writer
  IDE/workflow paths; equity-research-agent tree
  `9fa88052a2d35e11541fd196059d5c9ee03acff7`, AGENTS.md
  `a3f2eb969d30289ec08f05b50c1aef59f067cc67`, and catalog
  `31cd57cbd983eea5482a7276bcf42a8b289c0d8c` remained identical.
  Commit uses the current remote tree as base, preserving unrelated changes.
- Exact enhanced application subtree staged/tested:
  `27b98504f945dc43b630d49e8d9ec50a55a7d411`. The new containing
  commit identifies itself; no invented self-referential commit hash.
- Original archived baseline, source/license manifests, existing
  data/state contracts and numeric tools, dependency lock, fixture generator
  and expected answers, prior artifacts, unrelated projects, catalog,
  repository visibility and profile settings unchanged.

## Changed file inventory

Paths relative to project/.

| File | Actual responsibility |
|---|---|
| `agent_model.py` | typed structured model interface; role separation, bounded context/response, actual usage metadata, model/validation limits, safe API denial and deterministic scripted service |
| `planner.py` | validated initial PlanDraft, canonical topic/goal/tool/output contracts, exact section coverage and stable step/result IDs |
| `evidence_registry.py` | scope-bound actual tool admission and pinned numeric verifier, deterministic context selection and local DataBundle projection |
| `executor.py` | independent step-local structured ReAct loop, per-proposal boundary, exact admitted ToolRequest/StepResult/ToolRecord relationships, goal-specific evidence checks |
| `tools/agent_probe.py` | explicit selected-step fixture exercises, extra adversarial fan-out, canonical saved trace and replay verification |
| `tests/test_agent_components.py` | 41 new component cases (including real installed LangChain parser with local HTTP mock, no external request) |
| `docs/planner-executor.md` | integration references, actual policy, limits, scope, local run/replay and Batch 8 adapter requirements |
| `evals/batch7-component-probe.json` | observed typed planner/step/model/dispatch events and actual fixture ledger snapshots |
| `evals/batch7-test-summary.json` | actual test stdout/counts/case list and verified trace metrics |
| `README.md`, `results.md`, `evals/README.md` | reproducibility commands, status, measured fixture-only results |
| `../BATCH-07-HANDOFF.md` | this handoff |

## Completed work and model/settings

Official [ChatOpenAI integration](https://docs.langchain.com/oss/python/integrations/chat/openai)
and [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents)
docs checked. Locked installed signatures and versions:
LangChain 1.7.0, langchain-core 1.9.5, langchain-openai 1.8.10,
LangGraph 1.3.4, Pydantic 2.14.4, OpenAI 2.54.0.
Actual `with_structured_output(..., method="function_calling", include_raw=True)`
uses the schema JSON and validates returned structured data locally. Real
pinned SDK parser/usage metadata tested using httpx.MockTransport, not
live calls. `create_agent` signature checked; implemented justified
**structured ReAct equivalent**, not native create_agent. The model gets
no executable tools or full transcript. One serial, auditable dispatcher
controls admission including multi-proposal fan-out and failures. The source
adapter and calculator remain the original bounded Batch 6 implementations.

- `plan_research(manifest, bundle, model, budget) -> PlannerOutcome`;
  checks actual pinned manifest and initial ResearchState contract,
  six primary topics once, every required section exactly once, optional
  two separate cross-cutting steps (6–8 meaningful plans within 6–10 bound).
  Stable step IDs and actual future prerequisite result identities validated
  in the existing Plan schema. No arbitrary goals, instructions or
  unknown tools. No fallback invented plan.
- `EvidenceRegistry(manifest, empty_suite)` owns one run-local evidence
  registry with actual prior receipts; each accepted record must be an
  exact new Batch 6 ledger record, match exact authorized scope, currency,
  period, cut-off and original fixture/cache provenance and independently
  verify. Only available approved evidence/derived values projected. Raw
  source prose, arbitrary URLs, source instructions and raw errors never
  enter model context. Verified record/producer pairs only; omitted-count
  explicit, 13,500-byte evidence projection, 24,000-byte combined context
  cap, 32,000-byte parsed response cap (bytes, not estimated token count).
- `execute_step(planned, step_id, registry, model, budget) -> StepReceipt`;
  same run and actual completed named prerequisite only, no automatic next
  step. StepReceipt binds original ToolRequest and StepResult contracts
  to actual tool IDs/evidence and model-attempt/rejection/terminal metadata.
  Six admitted tool invocations max (or stricter run cap), slot reserved
  before actual invocation including failed methods; up to 16 proposals
  per response processed serially, duplicate/unauthorized/malformed/unseen/
  over-cap denied. Peer tool can make several individual transport
  requests, and gateway retry attempts are separately audited. At most
  eight executor action/observation turns, no invented source IDs or
  model-authored numeric values. Explicit no-evidence/partial/failed
  handling; completion determined by typed output, not model finish
  assertion. Quarantine forged or malformed actual output.
- Shared ModelBudget: default run max 40 model calls, six validation
  retries total, 300s wall budget; per structured-call initial attempt
  plus at most two validation retries; provider errors permanent.
  Cooperative cancellation for remaining wall time; SDK timeout not a
  process-kill guarantee. Optional authorized adapter uses explicit
  local model/key/authorization, fixed OpenAI endpoint, temperature 0,
  max output 4,000 tokens, SDK max_retries 0, timeout at most 20 seconds
  and remaining time, disabled tracing. Actual public traces used only
  `scripted-fixture`, null token usage, no model endpoint request.
  Controlled mocked metadata is test-only, not measured real provider
  usage. See [full policy](project/docs/planner-executor.md).

## Actual independent probe and replay

`project/evals/batch7-component-probe.json`,
438,209 bytes, SHA-256
`84a72c86ab92493379a952c34d995aea7dcbad15b8a9eec1a3c894e1ef1253e6`.
Real local fixture subprocess and SQLite gateway, no external model or
market/news source. The scripted decisions are controlled, not model
accuracy, source latency or investment performance. Explicit independent
step selection, **not execution of the full plan**.

| Run | Plan size | Selected steps / actual status | Admitted tools |
|---|---:|---|---:|
| DEMO-ALPHA | 6 | revenue completed; margins completed; price comparison completed | 2 + 3 + 5 |
| DEMO-BETA | 7 | recent news failed: no approved articles | 1 |
| DEMO-GAMMA | 8 | peer valuation partial; business overview completed | 1 + 1 |
| separate DEMO-ALPHA adversarial | 6 | revenue completed from actual evidence; tool_budget terminal | 6 |

Total 4 plans for 3 primary issuers; 7 independently selected steps,
5 completed, 1 partial, 1 failed. 28 proposals, 19 admitted tool
invocations, 9 rejected. In the adversarial run 15 proposals, six
actual admitted calls, four early denials (unauthorized tool, wrong
security, malformed arguments, duplicate call), five over-budget
denials. Actual separate fixture transport invocations/attempts 10/10;
21 scripted model boundary calls (4 planner, 17 executor). Zero real
SDK financial HTTP requests, live source calls or external model calls;
no actual provider token/cost/latency evidence. Across four separate
DAGs 385 nodes, 801 edges, 115 numeric source uses and 30 calculation
uses; not a combined runtime workflow. All admitted numbers retain
original lineage and exact prior producer references.

Saved trace replay checks canonical bytes, typed plans/receipts, run/
prerequisite IDs, actual invocation and model-attempt inventory, approved
evidence, deterministic goal-completion check and independent Batch 6
numeric/source proofs. Test alters peer partial into completed without
changing genuine evidence and verifier rejects it. Reprojection and
goal-completeness checks intentionally reuse production contracts;
independent numeric proof uses Batch 6's Fraction/integer method.
No claim of independent human review or actual model behavior.

## Actual verification

From project/:

| Command | Observed |
|---|---|
| `uv lock --check --offline` | resolved 96 packages |
| `uv run --locked --offline python verify_baseline.py` | 6 unchanged original source/license blobs |
| `uv run --locked --offline python tools/schema_manifest.py` | 31 fingerprints, two module hashes |
| `uv run --locked --offline python fixtures/generate_fixtures.py --check` | two fresh generations byte-for-byte identical to versioned manifest |
| `uv run --locked --offline python fixtures/check_expected.py` | 20 independent expected-answer checks passed |
| `uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json` | exact prior 29 tools, 485 nodes, 1,038 edges verified |
| `uv run --locked --offline python tools/agent_probe.py --output evals/batch7-component-probe.json` | real scripted/fixture trace above |
| `uv run --locked --offline python tools/agent_probe.py --verify evals/batch7-component-probe.json` | four run traces replay; all actual ledger counts match and step completion rechecked |
| `uv run --locked --offline pytest -q --junitxml=/tmp/batch7-tests.xml` | **316 passed in 27.08s**, 275 prior + 41 new, zero errors/failures/skips |
| `uv run --locked --offline python tools/provider_smoke.py --preflight` | offline, explicit live authorization false, 0 active grants, no Tavily credential, yfinance 1.8.0 and Tavily 0.8.5 matching pins; no request |

Actual test stdout, per-case list, trace checksum, replay outputs and
statuses are in `project/evals/batch7-test-summary.json`.
Tests cover 6/7/8-step plans, structural rejects including unknown
schemas/dependencies, retries, SDK structured parsing and token metadata
under mock HTTP, context limits, no full transcript, injected source prose,
wrong security/producer/unknown finish, budget fan-out and duplicate
requests, failed provider and malformed/forged output, step completion
from actual data vs unsupported model self-report, fresh run scope,
actual local numeric references and saved-trace forgery. Existing 275
tests retained. None of these are actual model/provider performance tests.

## Remaining limitations and orchestration prerequisites

No source or model live smoke authorized. Actual market/news source access
needs verified rights, scope/retention grants, explicitly authorized run,
credentials where applicable and original point-in-time/vintage evidence.
Real model trial separately needs authorized approved fictional input,
chosen model and API credentials. Original historical baseline two-ticker
execution Pending (0/2). No spend, true model token counts, latency,
investment outcome or comparative quality claim.

Batch 8 may use existing `Plan`/`Step`, StepReceipt and actual verified
ledger IDs, `registry.admitted_bundle()` (validated local DataBundle)
and shared ModelBudget. No adaptive graph, replan decisions, plan runner,
plain ReAct comparator, report sections or final report made here.
Existing ResearchState requires actual decisions between ordered steps and
its own provenance/call-accounting rules. A logical peer invocation can
have several transport events and mixed cache hits. Integrate a truthful
state/provenance adapter in Batch 8 retaining exact transport and logical
call accounting, not fabricated provenance/events or decisions. No replay
claim of model determinism. Model receives metadata and typed numeric
evidence, not source prose; later report implementation will require
separate controlled evidence-grounded rendering. Current local in-process
interface trusts local caller ownership; a remote untrusted API is not
implemented. No catalog or Pages changes in this batch. Stop here.
