# Deep Research Agent with Verified Citations (Day 01)

A bounded LangGraph research workflow with grounded quotations and citation checks. Original one-search agent is preserved in baseline/ and [its coordinate IDE](../../web-research-agent/). This is an upgraded implementation, not an upstream commit-history reconstruction.

## Run locally (Python 3.12)
```bash
uv sync
cp .env.example .env
# Set OPENAI_API_KEY, TAVILY_API_KEY, and suitable model names locally.
uv run python react_scratch.py "What are current challenges in AI agent evaluation?"
uv run python run.py "How are mid-size banks using AI agents in fraud operations?"
uv run streamlit run app.py
uv run pytest
```

Configure distinct fast/writer models and optional actual price rates in .env. Defaults use the same economical model to avoid assuming account access; set LLM_MODEL to your chosen stronger model. Optional LangSmith tracing: set LANGSMITH_TRACING and LANGSMITH_API_KEY. Tracing can send research content to a third party, so enable only when appropriate.

```mermaid
flowchart TD
 Q[Question] --> P[Planner]
 P --> R[Parallel Send researchers]
 R --> M[Reducer / findings]
 M --> F[Reflector]
 F -->|Gaps, max 2 extra rounds| R
 F --> W[Writer]
 W --> V[Citation verifier]
 V -->|Failure, max 1 rewrite| W
 V -->|Pass| O[Report and sources]
 V -->|Final failure| X[Withhold report]
```

## Checkpointing
Default CLI SQLite file is local; use --thread-id ID --resume to resume interrupted execution or --thread-id ID --inspect to read a checkpoint. InMemorySaver is used for ephemeral development and benchmarks. Do not share a checkpoint database with untrusted users. SQLite is for local/lightweight deployment, not a multi-tenant production service.

## Evaluate
Set up the baseline separately (its dependencies are legacy and may need compatibility repair; preserve the source). From project/:
```bash
python -m venv baseline/.venv
baseline/.venv/bin/pip install -r baseline/requirements.txt
cp baseline/.env.example baseline/.env
# Set baseline API keys locally.
uv run python evaluate.py --baseline-python baseline/.venv/bin/python
```
On Windows use baseline/.venv/Scripts/python.exe and pip.exe. The runner saves all 15 paired questions to results/runs.json and anonymized output sheets to results/blind_review.json; keep blind_key.json separate until ratings are done. The probe runs the preserved baseline source in its isolated environment, capturing the search snippets actually available to synthesis and token usage when returned by the provider. If legacy pins cannot resolve, install `baseline-compatible.txt` into that same isolated environment and record the installed versions; never mix environments or silently change baseline code. Run `--limit 3 --out results/initial` for the initial three questions, then a fresh output directory for all 15. Set baseline pricing variables separately; missing prices remain N/A. Use `uv run python summarize_results.py --out results` to aggregate actual outputs after human ratings/calibration. Judge costs are kept separate. For baseline numbered citations only explicit URL mappings count; unresolved citations are scored as broken.

## Before/after (implementation, not measured results)
| Capability | Original | Enhanced |
|---|---|---|
| Planning | Single query | 3–5 questions, counter-evidence |
| Search | One Tavily call | Parallel, bounded reflection |
| Evidence | Search snippets | Fetched raw page text, exact excerpt check |
| Verification | None | Numbered URLs, factual citation checks, five sampled support checks, one rewrite |
| Persistence | None | Memory / SQLite checkpoint |
| UI | CLI | CLI and Streamlit streaming + Markdown download |
| Evaluation | None | 15 paired questions + blind ratings |

## Design and limitations
Read-only search, JSON-delimited, source-tagged untrusted page text, exact excerpt validation, deterministic URL numbering, source cap per hostname, bounded retry and concurrency. Prompt delimiters mitigate but do not eliminate injection. The factual classifier and sampled support judge can be wrong; sample success is not proof that all claims are true. Paywalls, extraction gaps, search bias, domain aliases, model behavior and provider limits remain. The draft is rejected unless its heuristic word count is 600–1000 and the required sections are present. Sentence splitting and word counting are approximate. Model pricing must be supplied by the operator; search retries count attempted calls. Resume metrics reflect the resumed segment, not cumulative historical token cost. Run live benchmarks, calibrate 20 support pairs, record manual times and blind quality ratings before claiming improvements. See results.md and NOTES.md. No measured numbers, public deployment, demo recording, profile pinning or social post are claimed.
