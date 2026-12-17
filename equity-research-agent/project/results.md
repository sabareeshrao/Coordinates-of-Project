# Batch 1 setup verification — measured results only

Date: 2026-12-17. Environment CPython 3.12.16 / uv 0.13.15, Linux x86_64. No downloaded market observations, news or model requests. No benchmark, accuracy, token, cost or latency measurement.

| Check | Actual outcome |
| --- | --- |
| Original file inventory | 5 tracked agent files plus upstream root MIT license; 6 exact blobs and SHA-256 verified |
| Enhanced lock | Resolved 96 packages in 13.67s; 93 installed distributions with dev group |
| Original isolated requirements | 59 packages resolved/installed using generated hash-pinned baseline-resolved.txt |
| Both dependency checks | All installed packages compatible |
| Enhanced lock check | Resolved 96 packages in 1ms, exit 0 |
| Tests | 19 passed in 2.48s (installation/library smoke only) |
| Original CLI help | exit 0; required --ticker option |
| Original import and local format_number helper | actual import plus local numeric and missing-text formatting passed; yfinance available |
| Original live ticker trials | Pending, 0/2 |
| Enhanced live calls / provider usage | 0; enhanced application not built |

Commands executed from project/:
    uv lock --native-tls
    uv sync --native-tls --locked --group dev
    uv venv --python 3.12 baseline/.venv
    uv pip compile --native-tls --python baseline/.venv/bin/python --generate-hashes baseline/requirements.txt -o baseline-resolved.txt
    uv pip sync --native-tls --python baseline/.venv/bin/python --require-hashes baseline-resolved.txt
    uv lock --check --offline
    uv pip check --python .venv/bin/python
    uv pip check --python baseline/.venv/bin/python
    (cd baseline && .venv/bin/python agent.py --help)
    .venv/bin/python verify_baseline.py
    uv run --locked --offline pytest -q

Observed key output:
    Resolved 96 packages in 13.67s
    Resolved 59 packages in 10ms
    enhanced exit=0 baseline exit=0
    Checked 93 packages in 2ms
    All installed packages are compatible
    Checked 59 packages in 1ms
    All installed packages are compatible
    usage: agent.py [-h] --ticker TICKER
    Verified 6 unchanged original source/license blobs
    ...................                                                      [100%]
    19 passed in 2.48s

Original local helper smoke (using baseline/.venv interpreter with credentials unset): import agent, assert HAS_YFINANCE, assert format_number(1500000) == "$1.50M" and format_number("N/A") == "N/A"; it printed "Original import, yfinance availability and local format_number smoke passed; no stock retrieval or LLM invocation". These synthetic scalar examples are formatter tests only, not real market figures.

## Original baseline trial prerequisites

Original source's documented model/settings: ChatOpenAI gpt-4o-mini, temperature=0. It calls yfinance Ticker.info and LLM.invoke and requests a Buy/Hold/Sell verdict. The two requested live trials are Pending; the original AAPL and NVDA CLI examples were selected as candidate reproducibility cases but not executed. OPENAI_API_KEY and TAVILY_API_KEY are absent in process environment (name-only check), no permission to make paid live model calls was supplied, and actual Yahoo data use/retention/onward model transmission rights plus applicable exchange conditions are not confirmed. The original does not need Tavily; Tavily is only for later enhanced execution. No need to request secrets in chat. Given the out-of-scope historical verdict behavior, any separately approved baseline measurement must keep outputs local, not integrate them into the app or publish recommendations. No performance/depth/numeric-accuracy claim is inferred from the local smoke.

No benchmark fixtures, schemas, financial tools, agent logic, reports or IDE are implemented in Batch 1.

Final staged-candidate recheck (same environment): uv lock --check --offline and verify_baseline.py passed; uv run --locked --offline pytest -q --junitxml=/tmp/equity-batch1-pytest.xml reported **19 passed in 3.04s**, zero failures/errors/skips. Sanitized machine-readable aggregate and individual case records: [batch1-test-summary.json](evals/batch1-test-summary.json). Original README's two Markdown hard-line-break spaces are preserved deliberately; whitespace check of new authored files passed.
