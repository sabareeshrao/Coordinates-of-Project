# Self-Correcting RAG — Project 3 / 20

Adaptive routing, corrective retrieval and answer verification through LangGraph. Reuses Project 2 corpus manifest and exact 30 development questions. Local mode defaults to Ollama, no web or cloud tracing. API mode is opt-in and sends evidence to the provider.

## Setup (online once)
```sh
cp .env.example .env
uv sync --group dev
ollama pull llama3.1:8b
ollama pull nomic-embed-text
uv run python download.py
uv run python run.py --build
uv run python run.py "What are the AI RMF core functions?"
uv run streamlit run app.py
uv run python run.py --diagram
```
Windows PowerShell: Copy-Item .env.example .env; same uv and ollama commands. Start Ollama separately with cloud features disabled (OLLAMA_NO_CLOUD=1 on the server process); disconnect/block external egress after setup. A loopback address and allowlisted model names alone do not prove the server never contacts a remote host. The real network-blocked test is required for that claim. No cloud fallback. Local embeddings have no API charge, not zero hardware cost. The optional web flag additionally requires per-query consent; a narrow sensitive-pattern blocker is not comprehensive DLP. Web sends only the original question, not rewritten queries or document text.

## Architecture
```mermaid
flowchart TD
  Q[Question] --> R[Router]
  R --> D[Retrieve top six]
  R --> W[Permitted web]
  R --> X[Non-factual direct response]
  D --> G[Batch relevance grader]
  W --> G
  G -->|Weak| RW[Bounded query rewrite]
  RW --> D
  G -->|Weak after rewrite| W
  G -->|Enough evidence| A[Generate claims]
  A --> H[Grounding grader]
  H -->|Reject within budget| A
  H -->|Pass| U[Usefulness grader]
  U -->|Reject within budget| RW
  U -->|Pass| E[Final answer]
  X --> E
  G --> F[Refusal]
  H --> F
  U --> F
```
Model nodes: router, batch relevance, rewrite, generation, grounding, usefulness. Code nodes: retrieval, guarded search, direct, refusal and routing. One retrieval rewrite, one answer rewrite, two grounding regenerations, one web search, 30 model invocation attempts and recursion limit 50. A rejected draft is never returned. Citation IDs are checked deterministically; model graders can still be wrong.

Index identity includes document hashes, model digest, dimensions and chunk settings. Chunk lengths use an offline regex token estimate (not an exact model tokenizer); overlap 12.5%. Nomic requires new embeddings rather than reusing BGE vectors. PDFs, indexes, credentials and results remain local. Model availability and cold-start cost depend on actual hardware; 8B models may need substantial RAM. Source metadata uses physical PDF pages.

## Evaluation
See results.md. Comparisons use the same 30 development questions, web disabled. Reference answers still need human review. Local/API comparison shares local embeddings. Project 2 uses a different retriever/embedding model; results are system-level comparisons, not a controlled single-variable experiment. No fabricated results. Grader relevance labels must be reviewed by a human. See docs/references.md.

### Evaluation commands
```sh
uv run python evaluation.py compare --baseline-python ../../document-qa/project/.venv/bin/python --out results/comparison
uv run python evaluation.py summary --out results/comparison
uv run python evaluation.py pairs --out results/calibration
# Review and fill all 40 human_relevant labels in grader_pairs.json.
uv run python evaluation.py graders --pairs-file results/calibration/grader_pairs.json --out results/calibration
uv run python evaluation.py router --out results/router
uv run pytest -q
```
Use the Day 02 isolated Python executable (Windows: .venv/Scripts/python.exe). Day 02 must have its measured threshold and running Qdrant. The comparison uses a fixed local judge; human review of ten cases is explicitly pending. API comparison sends retrieved public corpus text to the configured provider. Use a separate API-mode .env for grader comparison. The 40 pairs are sampled candidates, not pre-labeled or balanced evidence. Review quality and label balance before measurement.

For a true offline acceptance test, install models/dependencies and index while online, then block external egress for both Ollama and the Python process (not loopback) and run the CLI with local backend, web off. Verify network logs independently. Mock tests check application policy but cannot prove the Ollama daemon's network behavior.

The UI requires explicit API consent before sending the query and retrieved excerpts. The actual graph diagram uses only permitted node transitions. Grader pairs are sampled across direct, multi-passage and unanswerable questions; relevance class balance still needs human review.

## Re-audit changes
Runtime exceptions and unresolved structured-output failures are marked separately from evidence refusals and excluded from successful-answer/refusal denominators; failed and judged counts are reported. Human-labeled grader pairs must be generated again after this revision: the candidate file now retains the original full retrieval batch and scores it using the production batch prompt. UI index cache identity includes corpus hashes and the installed embedding digest. CLI timing includes setup/index loading; UI and benchmark paths can supply a preloaded index, so report those as warm-index latency rather than comparing directly to cold-start CLI times. No actual model results have been generated.
