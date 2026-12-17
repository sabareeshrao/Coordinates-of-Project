# Day 06 — Batch 07: Local Streamlit workspace

**Gate: completed and locally verified in actual Chromium, with offline provider fixtures.** Tasks 49–56 are implemented; prior Batch 01–06 pinned sources/artifacts are unchanged. This is a local Python application, not the public static Code Coordinate IDE (Batch 08) or release (Batch 09). Real provider evaluation and independent human calibration remain Pending.

## Task-by-task acceptance

| Task | Implemented behavior | Evidence |
|---|---|---|
| 49 | Select any of the 20 reviewed registry tasks, edit/restore exact reviewed audience and requirements, choose offline/live, namespace, memory OFF/read/learn/frozen and controlled run limits. Held-out tasks cannot learn or read mutable memory. Offline is default. | `app.py`, `ui/runtime.py`, scope rejection and widget tests, desktop input |
| 50 | Worker invokes the real compiled LangGraph via the pinned gateway; actual callback events show running/completed stages, attempts, available drafts and critiques. Completed history is immutable; text is escaped, candidate source links use the original domain/path/query validator. | Real graph node and attempt equality in probe/test, desktop result and source link acceptance |
| 51 | Five validated criterion scores, distinct independent judge, exact grounded issue quotes, explanation, missing requirement, proposed fix, targeted query and search/evidence trace, issue-linked revision changelog. | Draft round tabs, actual critic/judge records, browser comparison |
| 52 | Original/revised adjacent drafts, unified difflib additions/deletions, observed critic and judge scores only, selected best eligible draft, typed termination reason including failure/budget. | Browser comparison; actual selection and export tests |
| 53 | Real retrieved lessons and similarity, extraction candidate sources and statuses, active store, explicit rationale/review/scope, digest-bound review/reset, content-addressed freeze/inspect/download, frozen read-only held-out run. | AppTest learn/review/freeze/T11/reset, deterministic memory probe, memory screenshot |
| 54 | Writer versus independent-judge ledgers; per-round attempts/tokens/cost basis, memory overhead and unknown/Pending actual billed cost; offline/live provenance; report view of committed Batch 06 artifacts including both charts; downloadable JSON and safe selected Markdown, snapshots and experiment results. | Actual graph exports, local browser downloads and independent digest reconciliation |
| 55 | Immutable configuration fingerprint discards stale results; controls disabled in flight; cooperative cancellation before new operations and memory writes; no eligible selection on failure/unscored run; real labels, keyboard-focusable native controls, responsive layout. | AppTest stale/cancel/budget/failed-search/corrupt-store tests; 390px viewport no overflow and keyboard focus |
| 56 | Actual Streamlit AppTest, real local Chromium browser acceptance at desktop/narrow widths, verified export hashes/contents, blocked external browser requests and Python socket egress, mocked exact live grant with one-shot admission. | 19 new tests, 510 full tests, six real browser captures, independent audit, CI workflow |

## Run locally

From the repository root:

```bash
cd self-critiquing-writer/project
uv sync --locked
uv run --locked streamlit run app.py
```

Open the printed local address (default **http://127.0.0.1:8501**). No credentials are required for the default offline mode. All runtime state is ignored by Git under `runtime/workspace` unless a trusted local operator specifies `DAY06_UI_RUNTIME`. Local single-user loopback application only: don't expose it on a public network without a separate authentication, authorization, sandbox and resource-isolation review.

### Workflow

1. Pick a reviewed technical task and check its audience/requirements. Changes outside the pinned registry are deliberately not admitted. Restore the pinned inputs if changed.
2. Select memory OFF, read, learn or frozen as permitted by the acquisition/held-out split. Adjust the bounded writer limits. Optional independent judge is a separate offline ledger and never controls selection.
3. Click **Run writer**. The allocated worker reports actual graph events; inspect the final stop reason, best evaluated round, optional score trend and all available drafts. Select a revision, inspect criterion scores and issue quotes, source candidates, queries/search and changelog, then compare adjacent versions.
4. Download the complete typed JSON envelope (with SHA-256 over canonical workspace data) or selected Markdown. The Markdown intentionally escapes untrusted formatting and only links canonical approved candidate evidence. Evidence quote matching does not establish factual correctness.
5. For acquisition learning, review the pending lesson candidates in **Lesson memory**. Approve/reject with rationale, optionally change scope, freeze and download a snapshot. Select a frozen snapshot for held-out memory ON. Reset requires typing the exact namespace plus explicit confirmation; frozen files remain.
6. In **Experiments**, inspect the existing 70-run Batch 06 evaluation and charts. The displayed report is scripted regression data, not measured model quality. Human calibration and actual billing remain Pending.

### Live authorization boundary

Live mode is not enabled merely by clicking the radio or by setting API keys. A local operator must independently review the exact task, request fingerprints, role plan, current pricing and budget, create a `LocalLiveBundle` JSON at `runtime/workspace/ui-live-approval.json` (or the configured trusted runtime root), and explicitly confirm the precise grant in the UI. This contract contains `schema_version=1`, `task_id`, the existing `BudgetLimits`, `RolePlan`, `PriceBook` and `LiveApproval`. Do not put credentials in the grant. The gateway rechecks exact each-operation request authorization, budget, current price and environment before dispatch. The local grant is consumed atomically before dispatch, cannot be reused after completion/failure, and does not replace the existing gateway checks or constitute a distributed billing lock. The UI admits **writer-only live** requests with memory OFF and no independent judge. Live embedding/learning/evaluation remain available through the existing separately reviewed experiment operator API (Batch 06), not silently dispatched by the UI. The tests execute mocked live transports to verify this admission; no real paid request was made.

Cancellation is cooperative: requests already dispatched can finish within the existing timeout. New writer reservations and memory writes are guarded; previously completed writes are not rolled back. The selected draft/stop is the graph's actual result, not fabricated after a cancellation. No running job is persisted across a server restart.

## Reproduce verification

```bash
uv run --locked pytest -q --junitxml=/tmp/day06-b07/batch07-pytest.xml
uv run --locked python tools/probe_batch07.py --results-dir /tmp/day06-b07
python tools/audit_batch07.py --results-dir /tmp/day06-b07
# Browser: install separately (does not alter the Python lock).
npm install --prefix /tmp/day06-browser-deps --no-save --no-package-lock playwright-core@1.62.1
/tmp/day06-browser-deps/node_modules/.bin/playwright-core install --with-deps chromium
NODE_PATH=/tmp/day06-browser-deps/node_modules node tools/browser_batch07.cjs /tmp/day06-b07/browser
python tools/audit_batch07.py --browser-only --browser-dir /tmp/day06-b07/browser
```

Local browser evidence used an actual Chromium 158.0.8127.0 executable from `@sparticuz/chromium@158.0.1` because the executor's system Chromium launcher lacked its binary. The browser acceptance script also supports standard Playwright Chromium (used by GitHub Actions), and an optional `CHROMIUM_EXECUTABLE` override. Browser dependencies remain outside the app's committed dependency lock. Six actual screenshots and five actual browser downloads are committed in [results/batch07-browser/](project/results/batch07-browser/). The app was started on a local loopback port with no provider credentials, a disposable store, browser network interception and telemetry disabled. Browser evidence shows no external origins, page errors, failed requests or actual provider attempts. The desktop and narrow layouts were visually inspected; the narrow screenshot documents the actual selected draft and metrics.

## Actual results (scripted)

The T01 graph completed seven graph stages with 2 drafts, critic scores 6/10 and 6/10, independent judge scores 6.4/10 and 7/10. The graph selected round 0 on the critic tie and stopped for diminishing returns; judge preferences did not control it. 4 writer model attempts, 4 search attempts, no embedding attempts in OFF mode, 0 provider attempts. Acquisition generated two pending rules, one explicitly reviewed and frozen; held-out T11 retrieved one rule with zero writes; namespace reset left the frozen snapshot intact. CPU timing is recorded in run exports and not treated as deterministic. Model scores/tokens are authored scripted fixtures, not real provider measurements.

Evidence: [probe](project/results/batch07-probe.json), [full typed export](project/results/batch07-offline-export.json), [selected Markdown](project/results/batch07-selected.md), [full JUnit](project/results/batch07-pytest.xml), [independent audit](project/results/batch07-audit.json), [browser audit](project/results/batch07-browser/browser-audit.json). The workflow reproduces earlier gates and re-runs the browser in a separate job; no application source or dependency from the previous experiment's pinned manifest was modified.

Batch 08 remains the exact-source Coordinate IDE; Batch 09 remains final release acceptance and publication. Catalog completion is intentionally unchanged.
