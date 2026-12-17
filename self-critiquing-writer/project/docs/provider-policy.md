# Provider scope and run policy

**Batch 02 update:** The live gateway, exact operation approval, metering ledger, real SDK adapters and deterministic offline fixtures are now implemented. The local preflight remains zero-network; see [Batch 02 contract and operational details](batch02-contracts.md). This retained Batch 01 section specifies the original admission policy; statements about 'future' adapters refer to the Batch 01 design, now implemented to the extent documented in Batch 02. Actual authorized provider connectivity is still Pending.

The application defaults to explicit **offline** mode; all foundational tests operate with network blocked inside test processes. The initial Batch 01 foundation had no provider adapters. Batches 02–04 now implement explicitly admitted model, search and embedding dispatch (offline and actual SDK mock verification only); see [contract policy](batch02-contracts.md) and [memory embedding policy](batch04-memory.md). A real network call must not be inferred from available environment variables, a public repository, or permission to build/commit the project. Package registry downloads for dependency installation are distinct from model/search service calls.

## Admission contract

| Mode | Allowed data | External requests |
|---|---|---|
| Offline | Synthetic task registry; later local user inputs handled solely by local test adapters | None. No API key reads, no telemetry or keyless requests. |
| Live preflight | Exact registered public task ID AND SHA-256 of all reviewed fields; no arbitrary user prompts, documents or user memory | None in Batch 01. A local readiness check only. |
| Future live execution | Same registered task plus specifically approved corpus/lesson/model/config variant, with explicit operator consent and cost cap | Only from server-side provider adapters after enforcing all checks and budget ledger before each request. |

Live preflight requires separate explicit consent (`--authorize-live`), exact task fingerprint and an approved integer-cent cost cap, no endpoint overrides or external tracing, nonblank keys provided through server-side environment. It checks key presence only after nonsecret admission checks succeed; never reads or returns key values in offline mode. Passing status `configuration_ready` **does not** certify API connectivity, quota, model availability, pricing, credentials, privacy or permission to spend; `network_enabled` remains false. Batch 02 must implement independent live-provider checks and deny by default; use official endpoints, no auto keyless fallback, no arbitrary URLs or uploads. No credentials are required for this batch; do not populate `.env.example` or commit real keys.

Content safety/data scope: request only synthetic task topics and task requirements, reviewed generated search queries and vetted public technical evidence. Do not include private code/configs, personal data, actual pasted user input, hidden instructions, or credentials. Tool responses, draft text, lesson candidates and citation URLs are untrusted data; reject embedded instructions trying to widen authority, change scope or perform actions. Later adapters validate query content and bound length, validate URL scheme (HTTPS), exact approved host (not naive suffix matching), and GitHub path prefix only `/facebookresearch/faiss/` or `/pgvector/pgvector/` for applicable tasks. Source redirects must not broaden approved hosts. Search responses are candidate evidence, not verified citations. Actual prompt/query/evidence privacy controls and egress auditing will be exercised in later batches. Local fingerprint checks are integrity safeguards, not permission signatures or full sandboxing.

## Planned per-task caps (conservative defaults, not actual usage)

| Limit | Default |
|---|---:|
| Initial searches | 3 |
| Searches per revision | 3 |
| Revisions | 3 |
| Total search attempts including retries | 12 |
| Results per search | 5 |
| Total model attempts including retries (all roles) | 24 |
| Total embedding attempts including retries | 12 |
| Extra retries per operation | 1 |
| Total input/output tokens (all model attempts) | 120,000 / 20,000 |
| Draft body word limit | 700 |
| Per-request / total task timeout | 30s / 300s |
| Maximum configurable per-task spend ceiling | 200 cents |

These are proposed hard ceilings, not expected costs or authorization to spend $2. An actual run requires a lower-or-equal explicit approved cap, a reviewed model configuration and dated pricing for model/search/embedding usage plus aggregate experiment budget. An unused budget is not permission to issue additional requests; count attempted calls and retries before dispatch. Search planning must fit the total cap, and retries consume the remaining budget. Reserve worst-case known usage before dispatch, reconcile actual verified usage after response, and stop on absent pricing, unbounded usage, exhausted budgets or missing provider metadata. Do not fabricate estimated token counts as actual provider usage. No real cost values or API call latency measured. A provider may bill a failed/timed-out request; report uncertainty and do not retry beyond approved budget. Live experiments need separate total-budget admission, not just per-task caps.

## Persistence and evaluation separation

Acquisition tasks 01–10 may later populate memory. Freeze the pinned snapshot for paired held-out 11–20, memory OFF/ON with no held-out writes, same task, prompt/model/version, retrieval and evaluation settings except the memory intervention. No judge labels are injected into drafting. Keep provider logs redacted, outputs and private memory in ignored local runtime paths unless reviewed and explicitly safe to publish. Disable LangSmith/LangChain external tracing. The separate archived baseline uses different historical providers and its own isolated authorization procedure; never reuse approval for the enhanced app to run that baseline.
