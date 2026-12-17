# Batch 02 — contracts, providers and grounded evidence

## Implementation and module responsibility

| Module | Responsibility and boundaries |
|---|---|
| `contracts.py` | Strict frozen typed Task alias, Evidence, Citation, Claim, Draft, Issue, Critique, Revision, Lesson, JudgeAssessment, RunReport, metering Units/UsageEntry/UsageSummary. All IDs/rounds/field bounds validated. Five exact integer scores; overall calculated with Batch 01 Decimal rubric, absent from provider schema. |
| `prompts.py` | Five independent role prompts and minimal required-field structured wire schemas. Convert locally to strict domain types, require task-linked draft fingerprint, verbatim issue spans, exact known requirement, source IDs and quote matching, issue-linked change coverage, candidate lesson provenance. Judge receives no round/critique/lessons/split/arm. |
| `evidence.py` | Canonical HTTPS URLs constrained to task-specific exact hosts and official allowed GitHub path prefixes; no host/credential/port confusion, dot or encoded path traversal, nontracking query arguments, or URL fetching/redirect following. Stable SHA-256 source IDs and excerpt+origin evidence IDs, exact excerpt quote containment and source attribution records. |
| `fixtures.py`, `evals/corpus.jsonl` | All 20 reviewed synthetic records, byte-hash pinned; scoped deterministic offline corpus and five role outputs. URLs are illustrative public-document locators, snippets are authored, **not downloaded or verified quotations**. Fixture model scores, changes, and usage counters are scripted, not benchmark outcomes. |
| `budget.py` | Sequential run ledger, operation/phase/retry limits, input/output/credit/cost reservations, monotonic remaining time, redacted attempt records, no hidden SDK retries; uncertain failure retains reservations. Immutable role plan and operator-reviewed price book. |
| `providers.py` | One gateway per exact pinned task/mode, provider interfaces, default local deterministic adapters, separate admitted OpenAI/Tavily SDK implementations, exact operation fingerprint/approval and scoped returned evidence registry. |
| `tests/test_batch02_*.py` | Schema/grounding/admission/usage adversarial tests, real installed SDKs using dummy mocked transport, no actual socket egress. |
| `tools/probe_batch02.py`, `tools/audit_batch02.py` | Deterministic manual role-contract probe over all 20 tasks and independent stdlib verification. Not a running writer graph, persistent memory or independent model quality benchmark. |

## Operational model

```
SearchRequest -> validated query/domain and approval -> budget reserve -> adapter -> usage validation
  -> source filtering / canonical ID / exact duplicate handling -> run evidence registry
RoleRequest -> fixed role prompt + bounded structured data -> reviewed exact digest -> budget reserve
  -> model adapter -> strict wire parse -> domain validation + quote/issue/attribution validation
  -> typed result OR categorized failure; ledger reconciled even when output is rejected
```

Each role is independent, using separate prompt responsibilities and a configurable model ID/output cap. No tool invocation by a model: the only accepted tool-shaped reply is the expected structured schema, with exactly one tool call, no extra prose/refusal/invalid calls, and correct finish reason/model basis. The local conversion rejects coercion, extra fields, unknown IDs, invented quote spans, missing citations, fake inline link/numbered citation markers, unsafe content and incomplete revision changelog. Critic issue quotes must point to the supplied draft body; omitted items must be an exact must-cover requirement. Lesson extraction is restricted to acquisition tasks; later persistent store/deduplication is Batch 04. The scripted judge exercises a different prompt and blinds round and critic metadata; **actual independent model grading/calibration is not implemented or measured until Batch 05/06**.

## Reproduce the foundation probe

```bash
cd self-critiquing-writer/project
uv sync --locked
uv run --locked pytest -q --junitxml=/tmp/day06-batch02-pytest.xml
uv run --locked python tools/probe_batch02.py
python tools/audit_batch02.py
```

Example local API (no secrets or calls):

```python
from technical_writer.registry import load_pinned_registry
from technical_writer.providers import ProviderGateway, SearchRequest
from technical_writer.prompts import RoleRequest
task = load_pinned_registry()["T01"]
gateway = ProviderGateway.offline(task)
sources = gateway.search(SearchRequest(task=task, query="HNSW IVF indexes", round=0))
draft = gateway.model(RoleRequest(task=task, role="actor", round=0,
                                  evidence=sources.records))
critique = gateway.model(RoleRequest(task=task, role="critic", round=0,
                                     evidence=gateway.evidence_records, draft=draft))
print(critique.overall, gateway.attribution(draft), gateway.ledger.summary())
```

Set `PYTHONPATH=src` when running as a script from the project root. Scripted scores/usage are not verified quality, real token counts or costs. Search outcomes explicitly report rejected, duplicate and empty result counts; canonical URLs deduplicate each search's sources (first acceptable result), same URL/new excerpt can be retained across searches; same exact excerpt keeps original provenance. Claim attribution is **retrieved excerpt match only**, not proof of entailment, authority or factual correctness. No URL beyond the approved API is fetched, and returned URLs identify candidate sources without claiming a subsequent visit or verified redirect destination.

## Live integration — disabled until operator review

The real SDK pathways are implemented and exercised with mock HTTP responses plus dummy keys. No external provider call made for this batch. `preflight()` remains a zero-network configuration check. To build an admitted gateway, call `ProviderGateway.live(task, settings, roles, pricing, approval, environment)` inside trusted application code. It demands:
1. Exact pinned task fingerprint + task ID and explicit `mode="live"`, `authorize_live=True`, approved positive cost cap.
2. A complete `RolePlan` for all five roles with operator-selected exact provider IDs, per-request token caps. Provider model snapshot must match returned model name; aliases that return an unpriced model fail closed. No model names/prices assumed available. Judge model selection/capability and calibration must be reviewed for real experiments.
3. Dated `PriceBook` checked within 30 days, all role-model rates, official source URLs, basic Tavily credits and unit prices. Operator must confirm actual current provider billing/credit terms. No hardcoded live price table. Test prices/IDs are invented dummy values, not quotes.
4. `LiveApproval` binding the exact task, role-plan digest, price-book digest, budget digest, cap and exact allowed operation fingerprints. Use `model_fingerprint(request, roles.for_role(...))` and `search_fingerprint(request)` to review generated query/prompt/schema and approve only that request. A changed operation requires new reviewed approval; no blanket permission based on task ID. Approval is local operator attestation, not a cryptographic signature or privacy proof.
5. Server-side keys, no provider endpoint/proxy/organization/project overrides or external tracing; recheck environment at dispatch. LangSmith tracing explicitly disabled. SDKs use official single endpoints, explicit credentials, no keyless mode, no auto retry or HTTP redirect, no environment proxy. OpenAI is invoked via LangChain `ChatOpenAI.with_structured_output(...,method="function_calling",strict=True,include_raw=True)`; Tavily uses basic general search, exact allowlisted domains, fixed explicit bounded parameters and include_usage. A gateway only permits its own retrieved evidence; actor/reviewer request cannot smuggle fabricated registry entries. Generated queries and snippets are untrusted and reviewed; no arbitrary user prompt/URL. This is a trusted Python code API, not an OS sandbox or comprehensive PII/injection filter.

Official API basis reviewed: [ChatOpenAI integration](https://docs.langchain.com/oss/python/integrations/chat/openai), [OpenAI structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs), [Tavily search endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/search). Actual capability/authorization on provider accounts, model/price availability and network remain Pending. No API keys or live pricing in files.

## Usage and failure behavior

Per attempt the ledger reserves input tokens conservatively from UTF-8 request/schema bytes plus protocol allowance and output cap (a conservative local estimate, **not a guaranteed provider-side input limit**), basic search credit, and configured cost where live. Output limit is sent to SDK. Price math integer micro-USD rounded up; cost uses undiscounted configured rates (not invoice); per-task approved cents converted to micro-USD. Report provider usage only from valid SDK response fields with matching model and meter kind. Offline counters explicitly scripted, provider cost null. Missing/unpriced successful usage halts and holds reservation. A transient connection/timeout/rate-limit/server error may retry at most the configured one extra attempt, with another preflight reservation and phase caps. Failed unknown-billing attempts retain full reservations; total known user-billed cost unknown, not zero. Overrun/late result halts, even if it otherwise passed schema. The ledger never logs raw request/response, exception text, keys, URLs, or task content; only operation/role/digest, status, metering, elapsed time. Explicit request timeouts are SDK per-I/O timeouts; monotonic deadline checked before and after each request; a slow trickling network response can exceed this in-process deadline. No hard process kill or global experiment cap yet; do not confuse local dispatch guards with provider billing guarantees. Response snippets/results bounded; no independent factual verification or comprehensive prompt-injection defense. Embedding units reserved in contract, with actual embedding dispatch/pricing left to Batch 04. No network access in offline tests; only mock test harness bypasses actual I/O for SDK wire verification.

All 20 tasks are probed with local scripted evidence and five-role contracts, with lesson extractor on acquisition only. No evaluation score gains, measured latency/cost or production model claims. Batch 03 builds real graph routing/termination using these contracts.
