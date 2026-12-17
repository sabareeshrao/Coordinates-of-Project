# Day 06 — Released Self-Critiquing Technical Writer

**Public version:** [Code Coordinate IDE V1](https://sabareeshrao.github.io/Coordinates-of-Project/self-critiquing-writer/?v=v1-03298d98150c).
**Application source:** [immutable Batch 07 pin](https://github.com/sabareeshrao/Coordinates-of-Project/tree/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project).
**Static release:** [Batch 08 IDE implementation and asset tree](https://github.com/sabareeshrao/Coordinates-of-Project/commit/b126aeb0aac4019ce9ce6bcc6623b4424e408da4). The V1 asset bytes remain unchanged in Batch 09. GitHub Pages hosts the source-learning interface, **not** a hosted Python writer or paid provider service.

The application README inside the exact pinned source is deliberately historical; this release guide supersedes its statements about pending IDE/publication only. The unchanged application and workflows remain reproducible from the source pin.

## 1. Architecture and workflow

```mermaid
flowchart TD
    A[Reviewed task, audience, requirements] --> B[Validated request and budget gateway]
    B --> C[Initial search / candidate evidence]
    M[Reviewed read-only lessons, optional] --> D[Actor draft]
    C --> D
    D --> E[Critic: five equal-weight scores + grounded issues]
    E --> F{Quality, gain, cap or failure?}
    F -->|Revise| G[Targeted search / validate new evidence]
    G --> H[Revisor: issue-linked changes]
    H --> E
    F -->|Stop| I[Best eligible draft and immutable trace]
    I --> J[Independent blinded judge, separate ledger]
    I --> K[Acquisition-only lesson extractor]
    K --> L[Review, dedupe, persist, freeze]
    L --> M
    I --> U[Local Streamlit UI and export]
    J --> U
```

Actual LangGraph conditional nodes implement the writer. Provider gateway validates typed operation, expected role/request fingerprints, source/query domain scope, retries, usage budgets and pricing. Actor, Critic, Revisor, lesson extractor and blinded judge have distinct prompts/contracts. The critic drives stopping and classic reflection; the extractor learns reusable rules (Reflexion style). A separate persistent atomic JSON memory supports deterministic embedding fixtures or admitted live embeddings, similarity dedupe, top-five relevant rules and frozen namespaces. Independent judge sees neither round, selected status, policy, memory condition nor critic scores. Results are typed and raw evidence is preserved. [Graph](project/docs/batch03-graph.md), [memory](project/docs/batch04-memory.md), [judge](project/docs/batch05-judge.md), [experiment](project/docs/batch06-evaluation.md), [provider contracts](project/docs/batch02-contracts.md).

### Rubric, selection and guardrails

Each criterion is an integer 1–10. Correctness, completeness, clarity, evidence/citations and concision each have 20% weight; overall = sum / 5. [Exact anchors 3/6/9 and missing evidence protocol](project/rubric.md). Round 0 is original, rounds 1–3 are revisions. On valid scored drafts, stop at critic score >= 8, improvement < 0.3 relative to preceding score (including negative), or after three revisions; hard budget/invalid evidence/failure overrides apply anytime. The best eligible draft is retained (earlier on tie); unscored invalid drafts cannot become final. A search failure may stop revision and preserve the previous valid draft. The independent Judge never controls writer stopping or memory. Offline mode is default; provider requests require reviewed grants, not mere key presence.

## 2. Run real local Python application

Python 3.12; uv 0.13.15. From repository root:

```bash
cd self-critiquing-writer/project
uv sync --locked
uv lock --check --offline
uv run --locked pytest -q
uv run --locked streamlit run app.py
```

Use the printed loopback URL (typically http://127.0.0.1:8501). Select a registered task, retain reviewed audience/requirements, choose offline, and run. Use draft/critique tabs, comparison diff, memory review/freeze/reset, evaluation charts and safe JSON/Markdown downloads. Live mode may only be selected with exact authorization described below. Do not bind to public addresses or share the local workspace without a separate authentication, resource isolation and security review. Runtime state is ignored.

Historical baseline has its own environment; no provider-driven baseline notebook execution is claimed:

```bash
cd baseline
uv sync --locked
uv lock --check --offline
uv run --locked python preflight.py
```

The archived Reflection + Reflexion notebooks, original license and historical docs dependency file are unchanged. Baseline preflight parses/imports and exercises pure routing only. See [baseline provenance](project/baseline/provenance.json) and [Batch 01](BATCH-01-HANDOFF.md).

## 3. Offline measurement and honest interpretation

All 70 scheduled runs use the real writer graph and scripted model/search/embedding fixtures, not actual model research. The fresh canonical results and run index were compared to the committed benchmark; independent Python reconciles raw score arithmetic, usage ledgers, frozen memory, provenance and null live metrics.

| Arm | Tasks | Evaluated drafts | Critic-selected >=8 | Independent scripted judge >=8 on selected draft | Writer models | Search | Embedding | Judge attempts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Normal | 20 | 40 | 7/20 | 0/20 | 80 | 80 | 0 | 40 |
| Forced three revisions | 20 | 80 | 14/20 | 0/20 | 160 | 80 | 0 | 80 |
| Acquisition | 10 | see raw index | not benchmark acceptance | not judged | 50 | 40 | 19 | 0 |
| Held-out OFF | 10 | 20 | not benchmark acceptance | see paired evidence | 40 | 40 | 0 | 20 |
| Held-out ON | 10 | 20 | not benchmark acceptance | see paired evidence | 40 | 40 | 10 | 20 |

Normal critic means 6.0 and 6.4 at rounds 0/1 (20 each); forced critic means 6.0, 6.4, 6.7, 7.7 (20 each). Normal judge fixture means 6.4 and 7.0; forced judge fixture means 6.4, 7.0, 7.0, 7.0. Negative critic revisions 6/20 normal and 13/60 forced. Normal uses 80 fewer scripted writer model attempts (50% fewer); that is not a claim about real token/billing savings or quality. No accepted judge outputs at the 8 threshold for either policy.

Memory: 10 acquisition tasks produce 13 frozen fixture-reviewed lessons, with T11–T20 paired OFF/ON unchanged and no test-time writes. Independent scripted first-draft judge mean 6.4 in both arms; mean paired lift 0.00, descriptive bootstrap interval [0.00, 0.00]; the actor fixture deliberately ignores lesson content when generating outputs, so the zero effect is expected and does not establish live efficacy. 160 independent scripted ratings over the 70 runs; zero actual provider attempts.

[Complete results and charts](project/results/batch06-results.md), [machine-readable evidence](project/results/batch06-results.json), [raw recorded runs](project/results/batch06-raw.jsonl.gz), [audit](project/results/batch06-audit.json). Local timings are actual local instrumentation, not service latency. Actual provider input/output tokens, billed costs/cost per accepted answer, service latency, calibration statistics and live score lift remain Pending/null.

## 4. Reproduce offline acceptance and source IDE

From project/ (temporary output, do not overwrite committed historical evidence):

```bash
out="$(mktemp -d)"
uv run --locked python tools/probe_batch02.py > "$out/batch02-probe.json"
uv run --locked python tools/probe_batch03.py --results-dir "$out"
uv run --locked python tools/probe_batch04.py --results-dir "$out"
uv run --locked python tools/probe_batch05.py --results-dir "$out"
uv run --locked python tools/probe_batch06.py --results-dir "$out"
uv run --locked python tools/probe_batch07.py --results-dir "$out"
uv run --locked python tools/probe_batch06.py --live-preflight
# expected exit 2 Pending; no API call
```

For the exact historical-scope JUnit and independent audit commands, use the [application CI workflow](../.github/workflows/self-critiquing-writer.yml); it checks subsets 81/169/259/336/414/491 and complete 510, actual probes, canonical results/index, raw arithmetic, frozen data, live Pending and baseline preflight. Both applications' browser checks require a real Chromium install and Playwright core pinned 1.62.1. See also [IDE guide](IDE-GUIDE.md).

From self-critiquing-writer/:

```bash
python verify-ast.py
node verify.cjs
python generate-data.py "$(mktemp -d)"
node verify-catalog.cjs
npm install --prefix /tmp/day06-browser --no-save --no-package-lock playwright-core@1.62.1
/tmp/day06-browser/node_modules/.bin/playwright-core install chromium
NODE_PATH=/tmp/day06-browser/node_modules IDE_QA_DIR=qa node browser-smoke.cjs
python verify-browser.py qa
python verify-pages.py --output qa/pages-assets.json
IDE_LIVE_URL='https://sabareeshrao.github.io/Coordinates-of-Project/self-critiquing-writer/?v=v1-03298d98150c' \
 NODE_PATH=/tmp/day06-browser/node_modules IDE_QA_DIR=qa/pages node browser-smoke.cjs
python verify-browser.py qa/pages
```

CI compares all 41 generated files byte-for-byte. Browser acceptance uses actual DOM and navigator clipboard across every coordinate and event. For restricted proxy environments only, `IDE_BROWSER_PROXY` may explicitly select the local egress proxy (browser proxy TLS interception permitted for that case; independent `verify-pages.py` uses curl with ordinary TLS verification and compares exact Git bytes). Browser blocks unrelated origins. Pages has 1,097 coordinates + 88 creations = 1,185 steps, 23 domains, 13 technical layers, 26 mixed files. All 9,620 nonblank lines covered, 168 tracked/88 indexed/80 accounted exclusions, no unreadable sources. 2,975 source-supported static pairs, 3,228 valid hard prerequisites, one explained static cycle, 489 unresolved sites and 377 external import sites. Learning replay is distinct from actual history and runtime.

## 5. Live operation and human calibration — explicit Pending gates

No authorization or genuine human labels were supplied, so no paid requests, real benchmark claims, invented scores or credentials. The local UI is writer-only, no live judge/embedding/memory. For future authorized operation:

1. Review exact synthetic task ID and fingerprint, corpus, role model IDs/settings, API endpoint allowlist, prompts, lesson policy, data privacy and dated price basis for model/search/embedding. No personal/private source or unreviewed arbitrary prompts. Review expected requests and exact operation fingerprints before dispatch.
2. Operator approves both per-run units/time/spend caps and aggregate experiment limits, using current prices and actual authorized account. Provider readiness requires server-side credentials and tracing disabled. Never commit them or put keys into a grant. Configuration readiness is not billing/connectivity readiness.
3. For local UI writer-only live mode, create reviewed `LocalLiveBundle` JSON at trusted runtime `ui-live-approval.json` using documented typed schema (`schema_version=1`, task_id, BudgetLimits, RolePlan, PriceBook, LiveApproval), confirm exact one-shot approval in UI and use memory OFF. The gateway enforces limits; the grant is consumed before dispatch, even on failure. [Batch 07 operator contract](BATCH-07-HANDOFF.md).
4. Live evaluator and memory use separately reviewed operator APIs, exact plan/run/phase grants and aggregate admission in [evaluation operator guide](project/docs/batch06-evaluation.md); do not use offline fixture scores to approve or estimate live performance. Require preflight and dated reviewed pricing, named model versions and frozen lesson digests. Record actual units, uncertain billed failures, timings and raw score provenance; missing measures remain null. Baseline notebook runs require their own approval and compatibility review.
5. A real independent human (not model-generated labels) scores the ten blinded worksheet drafts by five equal-weight integer criteria with exact quote notes, pseudonymous reviewer and timestamp. Use [worksheet](project/results/batch05-human-worksheet.md) and [blank schema/template](project/results/batch05-human-labels-template.json). Freeze judge config and compare against genuine independently attested live judge records; keep source mapping private to operator. Calibrate through `uv run --locked python tools/calibrate_batch05.py --worksheet ... --labels ... --ratings ...`. Report valid pairs, criterion MAE/exact/within-one and overall MAE, rank correlation only when justified. Current human labels 0, genuine paired scores 0, metrics null. Do not treat the scripted ten-case worksheet as human evidence.
6. Rerun measured held-out ablation and normal/forced experiment only after admission; identify actual failures and denominators. No efficacy or monetary claims until verified.

See [provider policy](project/docs/provider-policy.md), [rubric](project/rubric.md), [release acceptance handoff](BATCH-09-HANDOFF.md) and [audit evidence](release-evidence/).
