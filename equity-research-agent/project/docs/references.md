# Verified upstream and official references

Review date: 2026-12-17. URLs identify source/documentation reviewed, not approval to execute providers. Machine-readable [reference inventory](reference-inventory.json) includes Git blob identities. No historical notebook outputs or third-party data copied into the project.

## Original stock research baseline

- Source: [500-AI-Agents-Projects, 11-stock-research-agent at e48f78ccf182746d4f01e2093fe2ccd884269656](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/11-stock-research-agent).
- [Repo license at the same revision](https://github.com/ashishpatel26/500-AI-Agents-Projects/blob/e48f78ccf182746d4f01e2093fe2ccd884269656/LICENSE): MIT, copyright notice retained with five tracked files in baseline/. Verified using full Git clone, path inventory, exact blob bytes, SHA-1 Git object IDs and SHA-256, also retrieved through GitHub's contents connector.
- History reviewed: path-filtered log through the pin (two entries), [initial addition](https://github.com/ashishpatel26/500-AI-Agents-Projects/commit/14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36) on June 6, 2026, [review blocker fix](https://github.com/ashishpatel26/500-AI-Agents-Projects/commit/7de56703e59528ae076a0d2ce73a4beb9d654792), and actual source at the selected revision. The fix removes unsupported comparison CLI usage and adjusts requirements/format handling. No claim to review all unrelated upstream diffs.
- Observed implementation uses LangChain's ChatOpenAI, not Agno despite the original module docstring. It fetches ticker.info and formats fields, invokes gpt-4o-mini with temperature 0, and requests investment verdict/target/forward metrics. Some missing fields fall back to zero. No sequential planner, provenance ledger or evidence-checked report. Those are reasons to preserve it as a historical reference, not reuse it as the enhanced implementation. Its recommendation behavior is out of scope for the new project.

## Archived LangGraph notebooks

On main, the original three examples paths return small Markdown-only notebooks redirecting to historical files. The docs/docs/tutorials paths return 404 on main. The [archive-link update](https://github.com/langchain-ai/langgraph/commit/fbcb8a911b626b4373fd4aff9624124e9532987f) of 2026-01-26 (#6720) was fetched at the exact revision and all three pointers match the current main blobs. Following their embedded links successfully retrieved full notebook JSON. These are reference-only, not runnable instructions for current dependencies.

| Pattern | Verified archive pointer (pinned) | Verified full source (pinned) |
| --- | --- | --- |
| Plan-and-Execute | [pointer](https://github.com/langchain-ai/langgraph/blob/fbcb8a911b626b4373fd4aff9624124e9532987f/examples/plan-and-execute/plan-and-execute.ipynb) | [26-cell notebook](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials/plan-and-execute/plan-and-execute.ipynb) |
| ReWOO | [pointer](https://github.com/langchain-ai/langgraph/blob/fbcb8a911b626b4373fd4aff9624124e9532987f/examples/rewoo/rewoo.ipynb) | [26-cell notebook](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials/rewoo/rewoo.ipynb) |
| LLMCompiler | [pointer](https://github.com/langchain-ai/langgraph/blob/fbcb8a911b626b4373fd4aff9624124e9532987f/examples/llm-compiler/LLMCompiler.ipynb) | [40-cell notebook](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials/llm-compiler/LLMCompiler.ipynb) |

All three original example paths also retrieved at [32ac2fdacb10e3a8c9f85303e819101039010f59](https://github.com/langchain-ai/langgraph/commit/32ac2fdacb10e3a8c9f85303e819101039010f59) (April 29, 2024 example fix). Meaningful code cells inspected: typed state/planner/executor and conditional edge in Plan-and-Execute; variable-substitution, tool loop and solver in ReWOO; streamed task scheduling, dependency observations, thread pool, join and route in LLMCompiler. History metadata inspected through targeted commit searches: addition/fix milestones and the archive transition in reference-inventory.json; not exhaustive notebook history. [MIT license](https://github.com/langchain-ai/langgraph/blob/23961cff61a42b52525f3b20b4094d8d2fba1744/LICENSE) verified at historical notebook revision. Notebook contents and saved outputs are intentionally referenced, not redistributed or executed.

## Current Agno reference

- [Reasoning Finance Agent docs](https://docs.agno.com/examples/reasoning/agents/finance-agent), [verified source at 913d32f069ad1f7762e12e010662a1cb4a6b2aa8](https://github.com/agno-agi/agno/blob/913d32f069ad1f7762e12e010662a1cb4a6b2aa8/cookbook/10_reasoning/agents/finance_agent.py) and [Apache 2.0 license](https://github.com/agno-agi/agno/blob/913d32f069ad1f7762e12e010662a1cb4a6b2aa8/LICENSE). GitHub metadata dated December 17, 2026. Older cookbook/reasoning/agents/finance_agent.py lookup returned 404 at the current pin. The official example documents a source model alias that requires migration and both OpenAI and DeepSeek credentials; do not run the original or treat migration instructions as proof of availability.
- Actual inspected code imports Agent, DeepSeek, OpenAIResponses, YFinanceTools and calls print_response; no implementation or model/network run here. Agno remains optional, and was not installed. Targeted history search found v3 release and cookbook repairs; no exact path-complete history verified for this reference. See NOTES.md for factual comparison.

## Current API documentation checked before installing

Documentation accessed on review date; the precise installed versions/signatures are recorded in docs/environment.md and installed-metadata inventories, verified without credentials. Later batches must re-check signatures and test provider behavior; no live interfaces were invoked.

| Library | Official source | Intended use and verified local boundary |
| --- | --- | --- |
| LangChain v1 | [Agents](https://docs.langchain.com/oss/python/langchain/agents), [structured output](https://docs.langchain.com/oss/python/langchain/structured-output) | create_agent supports tools, middleware and response_format; actual orchestration later. |
| LangGraph | [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) | StateGraph, START, END, graph compile/invoke smoke with a local echo node only. |
| LangChain OpenAI | [ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai) | with_structured_output accepts schema/method; no client instantiated or invoked. |
| Pydantic v2 | [Models](https://docs.pydantic.dev/latest/concepts/models/) | Import only; domain contracts in Batch 2. |
| yfinance | [Overview](https://ranaroussi.github.io/yfinance/index.html), [Ticker.history](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.history.html), [get_income_stmt](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.get_income_stmt.html) | Installed callable history, get_info, annual get_income_stmt; no ticker/query created. |
| Tavily | [Python SDK](https://docs.tavily.com/sdk/python/reference) | TavilyClient.search supports topic, date/time and result limits, timeout; no client instantiated. |
| pandas | [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html) | Table/time-series normalization later. |
| matplotlib | [subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html) | Future chart generation, offline backend planned. |
| Jinja2 | [API](https://jinja.palletsprojects.com/en/stable/api/) | Static trusted templates with escaped input and strict missing-value checks planned. |
| python-dotenv | [Documentation](https://saurabh-kumar.com/python-dotenv/) | Future explicit local config; empty .env.example. |
| Streamlit | [API reference](https://docs.streamlit.io/develop/api-reference) | UI later; import only. |
| ReportLab | [PDF generation](https://docs.reportlab.com/reportlab/userguide/ch2_graphics/) | Local PDF generation, no remote HTML renderer. One in-memory non-report smoke document. |
| pypdf | [Documentation](https://pypdf.readthedocs.io/) | Development validation of generated PDF; in-memory smoke extraction. |
| pytest | [Invocation](https://docs.pytest.org/en/stable/how-to/usage.html) | Actual test suite run. |
| uv | [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/) | Actual lock/sync, separate historical requirements resolution. |

No notebook, Agno, joblib, browser driver or live provider added as an application dependency. For caching choose narrowly scoped JSON files in Batch 3 rather than joblib/pickle deserialization; implement atomic/bounded writes and explicit retention policy later.
