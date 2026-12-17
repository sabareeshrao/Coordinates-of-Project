# Batch 4 — Local analytics application

The application uses the same Batch 3 guarded LangGraph, verified Chinook database, scope validation, read-only SQLite authorization and bounded correction. It does not accept or execute external raw SQL. The original baseline and draft-only probe stay separate.

## Run locally

From `text-to-sql-agent/project/` with Python 3.12 and uv:

```sh
uv sync --locked --group dev
uv run --locked python download.py
uv run --locked python run_gold.py --check
uv run --locked pytest -q
```

Copy `.env.example` to the ignored `.env` privately. Generate a random API key with `uv run --locked python -c "import secrets; print(secrets.token_urlsafe(32))"` and save the generated value in ANALYTICS_API_KEY in your local .env. Never commit it or any OpenAI key. Set OPENAI_API_KEY privately for real provider use. The configured model defaults to gpt-4o-mini; use only a model supporting structured output. No provider call is needed for deterministic tests or the known ambiguity checks. Keep the services bound to loopback:

```sh
uv run --locked uvicorn api:app --host 127.0.0.1 --port 8000
```

In a second terminal:
```sh
uv run --locked streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501
```

Open http://127.0.0.1:8501. Enter the configured analytics API key in the password field and submit the question. The UI uses the configured API URL, normally http://127.0.0.1:8000. For a separately deployed, explicitly configured API, the UI accepts HTTPS; HTTP is restricted to loopback, no implicit proxies or redirects carrying the key. Neither the UI nor its HTTP client can execute SQL directly. The operator does not supply a shared secret to the UI on behalf of anonymous users; each UI user enters the API credential.

## HTTP contract and limits

- Public GET /health: status, database_ready (pinned byte verification), api_key_configured, provider_configured. Degraded means one or more prerequisites unavailable. There is no live provider health call.
- Protected POST /query, X-API-Key header: JSON { "question": "..." } only. Extra fields (including sql), nonstring or empty questions and questions >4,000 characters are rejected. Bounded 64 KiB decoded request body, including chunked bodies. Auth missing/invalid: identical 401; auth not configured or service busy: 503; oversized: 413; invalid request: 422 without echoing the submitted input. Two simultaneous graph invocations per process, no queued execution.
- Typed successful response: status=completed, sql (actual canonical validated SQL), columns (ordered actual SQLite labels), column_metadata (position, observed kind, null presence), rows (ordered JSON scalar arrays), answer, attempts, latency_ms, truncated, row_cap, optional chart, and assumptions (metric/date definitions provided to the model, not proof SQL obeyed them).
- Other successful HTTP responses represent domain outcomes: status=clarification_required + clarification; status=refused + refusal; status=error + error. These return no SQL, columns, rows or chart. Error/refusal have fixed safe code/message. Provider exception text, sample context, internal graph state and failed SQL are not returned.
- Fixed-size SHA-256 digests compared with hmac.compare_digest. Key comes only from ANALYTICS_API_KEY; fail closed if blank. API responses contain no cacheable data (Cache-Control: no-store on query response). Use strong random ASCII keys; rotate/restart as needed. Local-only design, not production multi-tenant auth. Do not expose via public unencrypted HTTP; real deployment needs TLS, user/session authentication, request/rate limits, monitoring, and deployment review.
- Existing SQL constraints: at most 3 generation attempts, 200 rows, 32 columns, bounded SQLite result size and 5-second cooperative execution limit. Serialized JSON response additionally limited to 8 MiB. A reached 200-row cap conservatively warns that more rows may exist. Latency_ms measures in-process graph and presentation time, not network or UI time. UI HTTP timeout 220s; provider calls may take longer than SQLite. No end-to-end hard cancellation claim. Server concurrency cap is per process.

Example using a private environment variable (do not paste real keys into source, documentation or shared terminal history):

```sh
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/query \
  -H "X-API-Key: $ANALYTICS_API_KEY" \
  -H "Content-Type: application/json" \
  --data '{"question":"How many tracks are in the catalog?"}'
```

Interactive OpenAPI documentation: http://127.0.0.1:8000/docs.

## Clarification and grounded presentation

The guarded graph's preparation node detects known ambiguous benchmark patterns: best/top customers needs metric and period, genre performance needs metric and period, churn needs a defined inactivity duration and reporting window. A focused clarification terminates before model selection or generation (0 attempts) and no SQL is exposed. Users rewrite the full question with the requested details and submit again; the UI does not silently guess or merge old messages. This is a conservative pattern-based check, not comprehensive natural-language understanding; other ambiguity is handled by structured model clarification. The glossary and data-relative dates are supplied as explicit visible definitions when matched, not unproven claims about executed SQL.

The result DataFrame uses object dtype deliberately, preserving nullable integers, original SQLite strings, numbers and nulls rather than coercing integers to float. Metadata is positional, including duplicate column labels, and reflects observed values, not inferred SQL declarations. The UI uses Arrow-compatible nullable integer/real columns when safe, and exact textual display for mixed values or integers unsafe for JavaScript. The API keeps original JSON scalar values. Empty results retain column labels and a clear no-rows answer; literal null is distinct from empty results. The deterministic presenter constructs one or two sentences from returned rows/count only (a scalar, returned row preview or the recognized genre/year comparison); no LLM creates numerical prose. For capped rows it states the cap without making global ranking claims. Arbitrary SQL semantics and model-generated aliases are not independently proven correct.

Charts use actual result cells only. The paired genre revenue/year shape yields a grouped bar chart with zero baseline, recorded revenue units and year legend from returned years. Clear two-column categorical metric comparisons yield a bar chart; unique integer years or exact ISO dates with numeric measures yield a time series sorted for rendering while preserving the API table order. Charts include series values and source row/column indices; response contract checks them against actual rows. Scalar, truncated, null, overly large, mixed/unsuitable, long-label or duplicate-category results receive no chart instead of fabricated/interpolated data. A matplotlib rendering failure is nonfatal and suppresses the chart; figures close in all paths and rendering is locked for thread safety.

## Demonstration — actual rows, scripted SQL selection

Question: Which 5 genres made the most revenue in the most recent year in the data, and how does that compare with the year before?

| Genre | Latest year | Latest revenue | Previous year | Previous revenue | Revenue change |
|---|---:|---:|---:|---:|---:|
| Rock | 2013 | 174.24 | 2012 | 162.36 | 11.88 |
| Latin | 2013 | 79.20 | 2012 | 63.36 | 15.84 |
| Metal | 2013 | 55.44 | 2012 | 65.34 | -9.90 |
| Alternative & Punk | 2013 | 55.44 | 2012 | 38.61 | 16.83 |
| Jazz | 2013 | 21.78 | 2012 | 5.94 | 15.84 |

Actual guarded API answer: Among the 5 returned genres, Rock has the highest returned 2013 revenue (174.24), compared with 162.36 in 2012. The table contains the recorded values for every returned genre.

Data ends December 22, 2013; this is not a complete current calendar year or annualized estimate. The scripted model returns Q23's authored gold SQL; actual read-only SQLite execution and renderer return these values. Tests verify the source rows and chart series against saved gold results. This is not a provider-generated answer accuracy measurement.

Reproduce via:
```sh
uv run --locked pytest -q tests/test_presentation_api.py::test_demo_endpoint_exact_gold_rows_chart_and_date_context
uv run --locked pytest -q tests/test_presentation_api.py::test_streamlit_app_round_trip_actual_http_and_guarded_db
```

The second test starts an actual loopback Uvicorn HTTP server, exercises the Streamlit AppTest runtime with its real HTTP client, checks the actual table, image element, validated SQL, clarification and invalid-key states. It is a functional framework test, not visual browser QA. The attempted local Chromium check failed because the installed launcher points to a missing browser executable (/usr/lib/chromium/chromium). No visual screenshots are claimed. No provider key was available for live-model verification; the production service has no scripted fallback. These statements describe the historical Batch 4 run. The final release includes a separate static IDE and a CI real-browser demonstration using the same test fixture; see [release audit](../../implementation-audit.md) and the [workflow](https://github.com/sabareeshrao/Coordinates-of-Project/actions/workflows/text-to-sql-agent-ide.yml).

## API references

- [FastAPI TestClient](https://fastapi.tiangolo.com/reference/testclient/) and [API-key security helpers](https://fastapi.tiangolo.com/reference/security/).
- [Streamlit AppTest](https://docs.streamlit.io/develop/api-reference/app-testing/st.testing.v1.apptest).
- [pandas DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html).
- [Matplotlib saving figures](https://matplotlib.org/stable/users/explain/figure/figure_intro.html).
