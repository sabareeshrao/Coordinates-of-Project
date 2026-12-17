# Day 04 — Batch 2 handoff (Schema Linking and SQL Generation)

**Status:** all eight implementation tasks complete; deterministic acceptance verified. Provider-backed probe blocked by absent OPENAI_API_KEY. Batch 2 only; no Batch 3 validation, execution, correction, API/UI, IDE or catalog release.

## Foundation verification before changes

GitHub main was `2f90e9554fa2eaafecd5ef1b9a019b1a676d88ff` (root tree `694b27f31fc3f71390d73324fbee4975f9740c50`). All 29 committed Batch 1 files matched local Git blob hashes. The six preserved baseline blobs and official Chinook database were verified. The dataset SHA-256 remains `bdf635be69850bd3be09c9a2dbeef7ddfb80036bd3ef3381383cd03b61e4a61a`. All 14 foundation tests passed and all 27 executable gold cases reproduced saved results. The original upstream and dataset revision records in BATCH-01-HANDOFF.md are unchanged. No dependency changes or new dependencies were necessary.

## Completed tasks

| Batch 2 task | Result |
|---|---|
| 9. Typed state and output contracts | AgentState, DraftRequest, metadata/schema/date/glossary/result contracts, strict TableSelection and SQLDraft; generation and clarification mutually exclusive; future validation/database fields reserved. |
| 10. Glossary | 15 verified definitions including revenue, customer country and active customer; explicit line-level price, time window and calendar assumptions. |
| 11. Glossary retrieval | Casefolded token-phrase matching; synonyms, longest overlaps, deduplication, no-match behavior and real column-reference validation tested. Only matches reach the model. |
| 12. Trusted discovery | Pinned DB read-only metadata; explicit allowlist of 10 analytics tables, excluding Employee/system tables and private fields. |
| 13. Structured table selection | Strict schema, canonical names, unknown/disallowed rejection, glossary-required tables, deterministic FK bridging; empty scope allows clarification only. |
| 14. Actual selected schema and sample rows | Actual CREATE statements fetched; exact DDL when fully scoped, labeled metadata-derived projection otherwise. Verified columns and up to three approved sample rows; selected table names logged. |
| 15. Data-relative dates | Actual MAX(InvoiceDate); as-of 2013-12-22, latest year 2013, prior 2012, active window after 2012-12-22 through 2013-12-22. |
| 16. Structured SQL drafting | LangGraph prepare/select/context/generate/END; strict OpenAI JSON Schema adapter, prompt constrains SQL and clarification; fake-model tests across ten easy and three ambiguity cases. Real model probe blocked, 0/10 live attempts. |

## Changed files

- Contracts and model/graph: project/contracts.py, model_client.py, draft_graph.py.
- Schema and glossary: project/schema_context.py, glossary.py, glossary.yaml.
- Explicit provider draft CLI and ten-question probe: project/draft_run.py, evaluate_drafts.py.
- Tests: project/tests/test_schema_linking.py (59 new tests).
- Documentation/config: project/docs/schema-policy.md, README.md, results.md, .env.example, this handoff.

Batch 1 source, preserved original baseline, dataset provenance, benchmark inventory, gold results and dependency lock are unchanged. No raw prompts, live credentials, DB binary, local virtual environments or local probe report are tracked.

## Actual verification

From project/:

```text
uv run --locked pytest -q: 73 passed (14 foundation + 59 new)
uv run --locked python run_gold.py --check: 27/27 gold queries executed; 3/3 cases expect clarification
uv lock --check --offline: Resolved 86 packages; exit 0
uv run --locked python evaluate_drafts.py --run:
  Draft probe blocked: 0/10, 0 unvalidated drafts; no SQL executed.
  OPENAI_API_KEY absent; no provider call made.
```

Provider tests use deterministic fake outputs, including deliberately unsafe SQL that is shown never reaching SQLite. No real model was used. The 0/10 count is a credential blocker, not an accuracy score. The original five baseline live trials are still blocked (0/5). A real-key provider run needs explicit opt-in, only the pinned public sample, and a supported configured model. Refer to project/docs/schema-policy.md for API references and design constraints.

## Review notes and Batch 3 handoff

- A strict structured response is only well-formed data, not trusted SQL. Never treat `draft_unvalidated` or a successful parse diagnostic as validated or executable.
- Reuse `ANALYTICS_COLUMNS` and actual metadata in the independent SQLGlot validator; resolve aliases/CTEs and qualified/unqualified columns carefully. Enforce the full execution policy even if the provider ignores its prompt. Execution must be read-only, bounded and impossible without successful deterministic validation.
- Preserve `sql_validated=False`, `result=None` until a genuine validation/execution step. Only the question is accepted in DraftRequest; never accept caller-injected status or validation channels. `attempts` counts generation calls (without retries in Batch 2); wire bounded correction in Batch 3.
- Current deterministic FK paths do not certify semantically correct joins; lexical glossary retrieval does not cover every possible paraphrase. DDL is projected where necessary to prevent exposure of disallowed metadata. The pinned synthetic database, not arbitrary production/customer data, is the supported scope.
- Keep original baseline isolated. Resume the ten live generation probes and five baseline probes with private credentials if available; actual execution accuracy awaits the secured executor. No generated SQL execution, SQL safety benchmark, publication, or completed-project catalog change in this batch.
