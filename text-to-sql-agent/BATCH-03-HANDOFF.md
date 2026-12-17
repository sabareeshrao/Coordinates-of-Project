# Day 04 — Batch 3 handoff (Guardrails and Self-Correction)

**Status:** nine implementation tasks complete and tested, with real provider correction blocked by absent OPENAI_API_KEY. Batch 3 only. No Batch 4 API/UI, scoring, IDE or publication.

## Prior state verified

Previous main: `8b62f652045fb23670de362a98dad5e82b1799b8`; root tree `93380b50baba33c03c80c219540c5ec290db0c19`. All 41 tracked project-subtree blobs matched local bytes before edits. All 73 prior tests passed, all 27 gold queries reproduced saved results, and all six original baseline blobs verified. Original dataset SHA-256 `bdf635be69850bd3be09c9a2dbeef7ddfb80036bd3ef3381383cd03b61e4a61a`. The prior handoffs, baseline, glossary, schema-discovery implementation, reference benchmark and lockfile are preserved.

## Tasks and results

| Task | Result |
|---|---|
| 17. Deterministic SQLGlot validator | Complete: strict SQLite parse, allowlisted full AST, scope analysis and canonical revalidation. |
| 18. Malformed/stacked SQL | Complete: multiple executable token segments hard-block even with malformed second statement; parse/SQLite compiler checks; quotes/comments/empty statements tests. |
| 19. Single SELECT and nested SQL | Complete: read-only SELECT root, ordinary CTEs/subqueries, supported nested UNION; complete nested AST inspected, unsafe operations/functions rejected. |
| 20. Table/column resolution | Complete: actual physical schema + approved selected scope; aliases, qualified/unqualified, derived scopes, CTEs and correlated subqueries; uncertain references fail closed. SQLite compiles under independently enforced authorization. |
| 21. Sensitive access | Complete: employee, restricted customer/billing fields, system/hidden identifiers, wildcard projection, nested and alias bypasses blocked; COUNT(*) preserved; authorizer defense in depth. |
| 22. Row/result bounds | Complete: root LIMIT literal 0–200 preserved, otherwise rewritten to 200, rewritten AST validated; cursor cap, column/byte/type checks. |
| 23. Read-only execution and deadline | Complete: mode=ro/query_only, denied attachments and actions, trusted_schema OFF, fixed SQLite progress handler and five-second default deadline tested; connection closes/sanitized errors. |
| 24. Correction | Complete: previous SQL + sanitized error for retryable errors, 3 total attempts, policy and resource blocks terminal, clarification terminal, redacted exhaustion attempt. Scripted correction succeeded on actual DB; real provider blocked. |
| 25. LangGraph workflow | Complete: explicit routes from preparation to selection/context/generation to validation/execution, correction or terminal; independent executor validation prevents trust in caller state. |

## Files changed

New: project/sql_policy.py, safe_executor.py, agent_graph.py, agent_run.py, correction_probe.py, tests/test_guardrails.py, docs/guardrails.md; this handoff.

Updated: project/contracts.py, draft_graph.py, model_client.py (state defaults and correction context, preserving draft-only functionality), README.md, results.md, docs/schema-policy.md.

No credentials, databases, generated output, local environments or provider traces committed. No dependency additions.

## Actual tests

From project/:

```text
uv run --locked pytest -q
199 passed in 7.92s
uv run --locked python run_gold.py --check
27/27 gold queries executed; 3/3 cases expect clarification
uv run --locked python verify_baseline.py
six preserved source/license Git blobs match
uv lock --check --offline
Resolved 86 packages in 1ms; exit 0
uv run --locked python correction_probe.py --run
{"status":"blocked","provider_attempts":0,"reason":"OPENAI_API_KEY absent; no provider call made."}
```

All 27 authored gold cases separately passed the guarded execution path and matched the exact saved column names and rows (ordered/unordered as specified); not LLM accuracy. Suite: 73 prior + 126 new tests. Both actual five-second and shortened deadline tests interrupted a large SQLite cross-join. Read-only connection mode rejected DDL/DML independently of authorizer. Verify baseline and gold scripts remain separate.

Scripted service demonstration: attempt 1 typo SELECT TrackkId FROM Track → validate retry (unknown_column) → attempt 2 SELECT COUNT(*) AS count FROM Track → validate approved → execute completed, actual result 3503. No real model was called. An actual SQLite compiler failure was also corrected with a scripted model; execution failure route was exercised using a deterministic injected service failure. Test timeout, policy block and correction exhaustion terminate.

## Known limitations / next batch prerequisites

Read project/docs/guardrails.md for exact policy and compatibility limitations. Narrow SELECT grammar rejects unsupported features (e.g. root UNION, recursive CTEs, NATURAL/USING, table-valued functions, window expressions). Selected scope enforced at both AST and SQLite authorizer; semantic correctness not guaranteed. Dynamic LIMIT is replaced by 200; truncated true at cap is conservative. Deadline is cooperative SQLite VM interruption, not a hard process wall-time bound; output bytes are textual accounting not serialized size. Verified synthetic Chinook only, not arbitrary production SQL safety. No raw model error or failed SQL in public summary; final_attempt is a redacted non-executable diagnostic. A completed internal state has actual validated SQL and bounded results.

For Batch 4 use `build_agent_graph`, not `build_draft_graph`, and do not expose the internal graph state (which contains model candidates and approved prompt samples) through a public endpoint. Build presentation from completed validated state and safe summary; preserve status, error codes, clarification, attempts, result and truncation. Never execute a chart/query from raw user input outside guarded execution. Real baseline 0/5, generation probe 0/10 and real seeded correction 0 provider attempts remain blocked. With private credentials, explicit correction_probe.py --run sends the seeded typo plus sanitized error and approved context to the real provider; it is a correction-specific probe, not end-to-end AI accuracy. No invented metrics. Evaluation, API/UI and Code Coordinate IDE/release remain in their designated later batches.
