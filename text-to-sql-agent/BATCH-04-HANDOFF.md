# Day 04 — Batch 4 handoff (Presentation, API and UI)

**Status:** seven implementation tasks complete and deterministic acceptance verified. Real OpenAI verification and actual browser visual review blocked; no Batch 5 scoring, IDE or publication.

## Prior state

Main at start: `a5a0798dcdfb708b260764d72e96a961816aebee`; root tree `a8dce033e38d22fe9de5c666d047541bb9802950`. All 49 tracked project-subtree blobs matched local bytes; all 199 prior tests passed; all 27 authored gold queries reproduced saved results; six baseline blobs verified. The original DB snapshot, schema, glossary, gold cases and lockfile are unchanged.

## Tasks

| Task | Result |
|---|---|
| 26. End-to-end ambiguity | Complete; guarded preparation checks Q28–Q30 before model calls, returns focused clarification/no SQL. Explicit reformulated question proceeds; other ambiguous cases rely on model clarification. |
| 27. DataFrames | Complete; positional metadata, object dtype preserves exact scalar values and nullable integer precision, no inferred zero or NaN; separate safe Arrow-compatible display view, cap metadata. |
| 28. Grounded presenter | Complete; deterministic scalar, empty, capped, row preview and paired-genre answer. No model prose or invented numeric values; glossary/date context notes explicitly labeled. |
| 29. Matplotlib suggestions/render | Complete; categorical bars, time series, paired year bars only on compatible results; original cell values and source indices checked in contract, no chart for unsuitable/truncated result, figures closed. |
| 30. FastAPI | Complete; typed POST /query and GET /health, authenticated guarded graph only, fixed errors, body/response/concurrency bounds, no raw SQL endpoint. |
| 31. API key | Complete; sourced from environment, fail-closed blank configuration, constant-time digest comparison, no hardcoded key, auth tests. |
| 32. Streamlit | Complete; question/key, grounded answer, actual table, chart image, SQL expander, metrics, refusal/clarification/error/cap states. Real loopback HTTP + AppTest verified. Browser visual QA unavailable. |

## Changed files

New: project/ambiguity.py, api_models.py, result_frame.py, presenter.py, charts.py, query_service.py, api.py, ui_client.py, streamlit_app.py, tests/test_presentation_api.py, docs/application.md; this handoff.
Updated: project/agent_graph.py (pre-generation ambiguity check), .env.example, README.md, results.md. No new dependencies, no changes to baseline/benchmark/security executor/lockfile.

## Actual verification

From project/:
```text
uv run --locked pytest -q
240 passed in 11.37s (199 prior + 41 new)
uv run --locked python run_gold.py --check
27/27 gold queries executed; 3/3 cases expect clarification
uv lock --check --offline
Resolved 86 packages in 1ms; exit 0
uv run --locked python verify_baseline.py
six preserved source/license Git blobs match
```

The requested Q23 question returned HTTP 200 and five actual rows matching saved gold data; answer: Among the 5 returned genres, Rock has the highest returned 2013 revenue (174.24), compared with 162.36 in 2012. The table contains the recorded values for every returned genre. Grouped chart series and actual PNG validated. Other returned genres: Latin, Metal, Alternative & Punk, Jazz; exact rows documented in docs/application.md. Scripted model returned authored Q23 SQL, not a provider-generated SQL candidate; executed via real guardrails and verified SQLite. The dataset ends December 22, 2013.

Q28–Q30 deterministic clarifications tested through graph and authenticated endpoint, 0 provider calls or SQL executions. Corrected user question Q28 was resubmitted and returned actual lifetime spend rows. Missing/invalid/valid key, fail-closed blank secret, health, malformed/oversized request, forbidden SQL refusal, correction exhaustion, exception sanitization, empty/capped results, chart consistency and UI HTTP round trip verified. AppTest checks table values, chart element, SQL and changed clarification/invalid-key states. Actual Chromium visual browser test was attempted but launcher reported `/usr/lib/chromium/chromium: not found`; no visual screenshots or responsiveness verification claimed.

## Remaining limitations and next batch

Real provider 0 Batch 4 calls (no configured key); baseline five trials, easy-generation ten trials, correction provider probe and real performance metrics remain pending. Batch 5 should evaluate the actual guarded graph, compare returned row sets/ordering with benchmark truth, and separate real-model results from fakes. Reuse authenticated application only if API-roundtrip testing is needed. Do not treat scripted Q23 or deterministic clarification behavior as live AI execution accuracy. No public API/Streamlit deployment or GitHub Pages simulation; IDE remains Batch 6.

Ambiguity checks target known patterns and are not universal semantic parsing; generator may incorrectly interpret other natural-language questions even if SQL is policy-compliant. Context notes disclose definitions supplied rather than prove their application. Presenter does not guarantee SQL answers the question, only that prose and chart use actual returned values. Charts deliberately omitted for unsuitable, truncated, null, single-value or complex outputs. UI runtime functional test only, no browser visual QA. Local API key is shared-secret auth, not production identity/access management; require TLS/rate limits/tenant isolation/deployment review before public access. Latency is server graph and presentation time; SQLite deadline is cooperative and no process-wide hard timeout. No real credentials, generated chart images, database, local environment or raw provider logs committed.

Run commands and user-facing API contract: project/README.md and project/docs/application.md. Stop after Batch 4.
