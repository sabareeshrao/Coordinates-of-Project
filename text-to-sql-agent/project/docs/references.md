# Upstream and current reference audit — Batch 1

The enhanced application is newly authored in this repository; neither upstream project is modified.

## Original executable baseline

- Canonical upstream: [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects).
- Exact directory: [agents/04-sql-query-agent at 7de56703e59528ae076a0d2ce73a4beb9d654792](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/7de56703e59528ae076a0d2ce73a4beb9d654792/agents/04-sql-query-agent).
- License: [MIT, upstream root LICENSE at the same commit](https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/7de56703e59528ae076a0d2ce73a4beb9d654792/LICENSE). The complete original notice is retained in baseline/LICENSE.
- Path history reviewed: the path was added in [14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36](https://github.com/ashishpatel26/500-AI-Agents-Projects/commit/14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36) (2026-06-06 09:15:45 UTC); the five original files were added. [7de56703e59528ae076a0d2ce73a4beb9d654792](https://github.com/ashishpatel26/500-AI-Agents-Projects/commit/7de56703e59528ae076a0d2ce73a4beb9d654792) (2026-06-06 10:31:48 UTC) added a read-only URI by default, explicit opt-in to writes and corresponding README changes. Those are the two path commits returned by the history query.
- Main was observed at e48f78ccf182746d4f01e2093fe2ccd884269656; its five file blob IDs match the pinned latest path-changing revision. No all-repository history audit is claimed.
- Exact inventory and Git blob SHA-1s: [../data/baseline-provenance.json](../data/baseline-provenance.json). Use verify_baseline.py to verify each file, including the root license. The upstream .env.example is its public example, never a real key.
- The original agent uses LangChain 0.3, a SQLDatabase toolkit, GPT-4o-mini and an optional *different* built-in e-commerce demo. For comparison always pass the official Chinook snapshot with --db and never pass --allow-write. Its tool-level query checking is not a deterministic AST allowlist. The original baseline remains unchanged.

## Archived LangGraph example (design reference, not the experimental baseline)

- [Archived notebook pointer](https://github.com/langchain-ai/langgraph/blob/fbcb8a911b626b4373fd4aff9624124e9532987f/examples/tutorials/sql-agent.ipynb) at fbcb8a911b626b4373fd4aff9624124e9532987f (2026-01-26, 06:00:16 UTC), blob b8ce442f7b2c23b464581ae1d4a3c0131fef393a. It is an archival notice, not an executable tutorial.
- [Restored archival pointer](https://github.com/langchain-ai/langgraph/blob/fb0091fd5753dcbed650b3005678ffd864d7bfbf/examples/tutorials/sql-agent.ipynb) at fb0091fd5753dcbed650b3005678ffd864d7bfbf (2026-01-13), pointed to the former docs notebook.
- Reviewed the actual historical [SQL agent notebook](https://github.com/langchain-ai/langgraph/blob/8118e905432748f0cfd85d2d3df0aa3dfcb74a17/docs/docs/tutorials/sql-agent.ipynb) at 8118e905432748f0cfd85d2d3df0aa3dfcb74a17 (2025-07-07 22:02:02 UTC), blob a06626f406cf99053adf0ad194144d2833029eb5, containing 11 code cells. The notebook was moved/cleaned up in 4de1bd6e666ba9305d259f8f043608c4f9c6aac9 (2025-07-08). The archive links onward to the [pinned Markdown tutorial](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials/sql/sql-agent.md), blob 84782d371cd754ca99943c1e077f495960d99c18.
- License at the historical notebook revision: [MIT, LangChain Inc.](https://github.com/langchain-ai/langgraph/blob/8118e905432748f0cfd85d2d3df0aa3dfcb74a17/LICENSE), blob fc0602feecdd6748623c852ab534e1ca612673c7. The notebook and article are referenced, not copied into this application or executed.
- Reviewed design: discover tables, obtain relevant schemas, generate and check a query, execute through tool nodes, and respond or retry on errors. The new application adds deterministic SQL and access policies in later batches rather than making LLM query checking a security boundary. The notebook uses a different Chinook download URL; for this project use the official upstream pinned snapshot in data/source.json consistently for gold, baseline and enhanced runs.

## Current implementation references

Official documentation checked for the setup and planned integrations:

- [LangGraph custom SQL agent](https://docs.langchain.com/oss/python/langgraph/sql-agent) and [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) — StateGraph, START, END and conditional routes.
- [LangChain v1 overview](https://docs.langchain.com/oss/python/langchain/overview) and [ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) — separate langchain-openai integration and structured outputs.
- [SQLGlot](https://sqlglot.com/sqlglot.html) — parsing with explicit SQLite dialect.
- [Python 3.12 sqlite3](https://docs.python.org/3.12/library/sqlite3.html#how-to-work-with-sqlite-uris) — URI connections and context management.
- [uv dependency locking](https://docs.astral.sh/uv/concepts/projects/sync/) — generated lock and locked synchronization.
- Additional package API references for future batches: [pandas](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html), [matplotlib](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html), [FastAPI](https://fastapi.tiangolo.com/tutorial/first-steps/), [Uvicorn](https://www.uvicorn.org/settings/), [Streamlit](https://docs.streamlit.io/develop/api-reference), [python-dotenv](https://saurabh-kumar.com/python-dotenv/), [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation), [pytest](https://docs.pytest.org/en/stable/how-to/usage.html).

The locked enhanced packages were installed on Python 3.12.16. Imports of StateGraph, START, END, ChatOpenAI, SQLGlot, DataFrame, matplotlib, FastAPI, Uvicorn, Streamlit, dotenv, PyYAML and pytest succeeded; structured-output method availability, SQLite parse, DataFrame, chart creation/close and safe YAML parsing were smoke checked. No model instance invoked, graph compiled or API/UI started in Batch 1. Batch-specific integrations require their own tests.

## Repository convention review

Read AGENTS.md in full, catalog.md, the three existing enhanced README files and coverage/implementation audits, relevant baseline runner/probe code and Day 03 configuration. Reuse the established separated baseline, exact source provenance, development-only evaluation evidence, safe environment configuration and later source audit conventions. No changes to any prior project or catalog.
