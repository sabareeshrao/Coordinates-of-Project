# Batch 2 — Schema and prompt policy

The database identity is the pinned Chinook v1.4.5 described in [SOURCES.md](../data/SOURCES.md). Database access is read-only. The static analytics policy is declared in `schema_context.ANALYTICS_COLUMNS`, reconciled with SQLite metadata at discovery and context construction.

| Approved table | Approved columns |
|---|---|
| Album | AlbumId, Title, ArtistId |
| Artist | ArtistId, Name |
| Customer | CustomerId, Country |
| Genre | GenreId, Name |
| Invoice | InvoiceId, CustomerId, InvoiceDate, BillingCountry, Total |
| InvoiceLine | InvoiceLineId, InvoiceId, TrackId, UnitPrice, Quantity |
| MediaType | MediaTypeId, Name |
| Playlist | PlaylistId, Name |
| PlaylistTrack | PlaylistId, TrackId |
| Track | TrackId, Name, AlbumId, MediaTypeId, GenreId, Composer, Milliseconds, Bytes, UnitPrice |

Employee, SQLite system tables, customer names, email, phone numbers, company and address fields, customer support assignments, and detailed billing addresses are excluded. CustomerId is a pseudonymous key, not a guarantee of real-world anonymization. This project is scoped to the verified public synthetic dataset; it is not a generic privacy system for arbitrary customer databases.

## Two model calls and trust boundaries

1. Local discovery reads `sqlite_master`, `PRAGMA table_info` and `PRAGMA foreign_key_list` for approved names only, plus the latest invoice timestamp. It verifies declared glossary column references. The selection call receives the approved catalog with columns and links but no raw DDL or sample rows.
2. The returned names are canonicalized case-insensitively and deduplicated. Unknown or forbidden names reject the whole selection. A nonempty valid selection is enriched with tables needed by the retrieved definitions and linked through deterministic shortest foreign-key paths. Empty selection permits clarification only. The path heuristic supplies candidate joins; it cannot certify that a particular SQL join is analytically correct.
3. Local context fetches each selected table's actual CREATE statement from SQLite. Exact source DDL is sent only if every column and foreign-key endpoint is within scope. Otherwise the prompt receives a clearly labeled `approved_projection` reconstructed from actual declared types, keys and scoped foreign keys. Up to three sample rows per table are selected with explicit approved columns and deterministic primary-key ordering. Logs name selected tables and additions, never sample rows or full prompts.
4. The generation call receives the question, selected context, matching glossary definitions and dataset dates. Pydantic enforces strict output shapes with no extra fields and exclusive SQL/clarification. Both calls use OpenAI JSON Schema structured outputs when explicitly enabled; deterministic fakes test the graph independently.

Glossary retrieval uses case-folded word phrases, longest overlap first, deduplication and stable order. This is lexical matching, not semantic retrieval; unmatched paraphrases and ambiguous wording may need clarification. The timestamp is 2013-12-22 00:00:00, latest calendar year 2013 and prior calendar year 2012. The default active-customer window is after 2012-12-22 through 2013-12-22 inclusive by date; observed year totals are not extrapolated.

## Boundary for Batch 3

Prompt restrictions and strict JSON are not SQL security validation. Even a malicious SQL string can be returned as a **draft_unvalidated** candidate; it cannot reach SQLite via the graph. Only fixed, internally constructed metadata and sample reads reach SQLite. `sql_validated` is always false, `result` is null, and no execution or correction nodes exist. The input schema accepts only the question, not caller-supplied validation flags. Batch 3 must independently enforce table/column/operation scope against the SQL AST and implement bounded read-only execution and correction. The standalone preserved baseline remains separate.

## API references checked in Batch 2

- [LangGraph Graph API — StateGraph and state](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [LangChain OpenAI chat model — structured output](https://docs.langchain.com/oss/python/integrations/chat/openai)
- [OpenAI structured outputs](https://platform.openai.com/docs/guides/structured-outputs)

The locked SDK is also smoke-checked locally. Provider support for the configured model and real response quality still require a real-key run.
