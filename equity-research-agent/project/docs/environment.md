# Environment and dependency inventory

Observed on 2026-12-17: CPython 3.12.16, uv 0.13.15, Linux x86_64. Enhanced project restricts Python to the 3.12 series, with uv.lock mirroring exact dependency resolutions and package artifact hashes. The baseline's requirements.txt is upstream unchanged; baseline-resolved.txt is this project's separate hash-pinned transitive resolution for the observed Linux/Python 3.12 environment. It is not an upstream lockfile; re-resolve in an isolated environment only if platform compatibility requires it and record the precise changed resolution, never overwrite the original requirements.

| Package | Enhanced installed | Original installed where directly required |
| --- | --- | --- |
| langgraph | 1.3.4 | Not required |
| langchain | 1.7.0 | 0.3.0 |
| langchain-core | locked transitively | 0.3.0 |
| langchain-openai | 1.8.10 | 0.2.0 |
| openai | 2.54.0 | 1.109.1 (transitive) |
| pydantic | 2.14.4 | 2.14.4 (transitive) |
| yfinance | 1.8.0 | 0.2.44 |
| pandas | 3.1.2 | 3.0.6 (transitive) |
| matplotlib | 3.11.2 | Not required |
| tavily-python | 0.8.5 | Not required |
| Jinja2 | 3.1.6 | Not required |
| python-dotenv | 1.2.4 | 1.0.1 |
| streamlit | 1.68.0 | Not required |
| reportlab | 4.5.1 | Not required |
| pypdf (dev) | 7.4.1 | Not required |
| pytest (dev) | 9.2.0 | Not required |

96 packages resolved by the cross-platform enhanced lock (93 distributions installed on the tested platform with dev group); 59 packages resolved/installed in original isolation. [Enhanced inventory](enhanced-installed.json) and [baseline inventory](baseline-installed.json) record every installed distribution/version, declared license fields/classifiers and checksummed installed notice-file paths wherever available. Generated from actual installations with tools/environment_inventory.py. Metadata is not a legal compatibility or vulnerability audit; some licenses are generic classifiers or notices rather than SPDX identifiers. All installed distributions had at least some license-related evidence, but exact terms and obligations require review before distributing bundled software. Do not vendor packages or redistribute their binaries; package downloads come from the lockfile, not this repository. No external data license follows from package licensing.

Major direct dependency metadata: LangChain, LangGraph, LangChain OpenAI, Pydantic and pytest declare MIT; OpenAI, enhanced yfinance and Streamlit declare Apache-2.0; pandas and pypdf declare BSD-3-Clause; python-dotenv declares BSD-3-Clause; Jinja2 declares BSD classifier, Tavily SDK MIT classifier, matplotlib Python Software Foundation license classifier; ReportLab declares BSD-style license. Use linked installed inventories for exact record/notice fingerprints. Original baseline's MIT license is included byte-for-byte. Historical notebook MIT and Agno Apache-2.0 source references are not vendored and are not dependencies. No software-package license conveys financial/news data reuse permission.

## Reproduction (from project/)

Recommended:
    uv sync --locked --group dev
    uv lock --check --offline
    uv pip check --python .venv/bin/python
    uv run --locked --offline pytest -q
    uv run --locked --offline python verify_baseline.py

The original must have a different virtual environment; commands for Linux/macOS:
    uv venv --python 3.12 baseline/.venv
    uv pip sync --python baseline/.venv/bin/python --require-hashes baseline-resolved.txt
    uv pip check --python baseline/.venv/bin/python
    (cd baseline && .venv/bin/python agent.py --help)

Use corresponding Scripts/python.exe on Windows; baseline transitive snapshot was validated only on Linux x86_64. Never run the archived baseline with actual ticker without reviewing docs/data-policy.md and obtaining explicit authorization. Its original documented command is python agent.py --ticker AAPL (or NVDA) from baseline/ with the isolated interpreter. This would fetch Yahoo data and prompt an investment verdict: documented for reproduction only, not part of the educational pipeline or advised to run. Actual ticker invocation not tested.

If rebuilding dependencies after review:
    uv lock
    uv pip compile --python baseline/.venv/bin/python --generate-hashes baseline/requirements.txt -o baseline-resolved.txt

On this network, the two install/lock operations used uv --native-tls (deprecated; use --system-certs in current uv) so the configured trust store is honored; TLS verification remains enabled. No private package index or credentials in locked sources. Versions are pinned as actual resolved, not claims about latest on every system.

To regenerate package/license metadata, using the two separate interpreters:
    .venv/bin/python tools/environment_inventory.py --environment enhanced > docs/enhanced-installed.json
    baseline/.venv/bin/python tools/environment_inventory.py --environment baseline > docs/baseline-installed.json

Installed metadata may differ across OS/architecture. Review diffs and any missing/ambiguous license information if changing the lock. Do not treat a package classifier as legal permission to publish its contents.

## Actual API inspection (no API calls)

Installed signatures inspected using inspect.signature: create_agent has tools, middleware, response_format and state_schema; StateGraph accepts state_schema, context_schema and optional input/output schemas; ChatOpenAI.with_structured_output accepts schema, method (function_calling/json_mode/json_schema), include_raw and strict. yfinance.Ticker.get_income_stmt has yearly default freq, as_dict and pretty; history uses *args/**kwargs, so specific parameters must be checked in actual provider adapter tests; get_info is callable. TavilyClient.search has query, topic, start_date/end_date, max_results, include_raw_content, timeout, and include_usage. No stock, price, news or model request was made. Model selection, auth enablement, provider semantics and usage accounting are future work.

ReportLab is chosen because it creates PDF in local Python without HTML browser fetching or system PDF converter. pypdf is a test dependency for extraction/validation. The offline smoke generated one in-memory page with test text and checked that text; no actual report yet. A simple JSON cache rather than joblib/pickle avoids unsafe object deserialization; the actual cache is Batch 3 work.
