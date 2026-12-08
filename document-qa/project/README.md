# Production-Grade Document Q&A — Project 2 / 20

Persistent LlamaIndex/Qdrant document search, BM25 fusion, local embeddings, cross-encoder reranking, grounded page references, refusal and reproducible RAG evaluation. The original single-PDF baseline is preserved unchanged in baseline/.

```mermaid
flowchart TD
  P[PDF corpus] --> L[Page extraction and metadata]
  L --> C[Repeated edge cleanup and token chunks]
  C --> Q[Local embeddings / Qdrant]
  C --> B[BM25]
  U[Question] --> Q
  U --> B
  Q --> F[Reciprocal rank fusion]
  B --> F
  F --> R[Cross-encoder top five]
  R --> T{Calibrated threshold}
  T -->|Pass| A[Structured claims / page citations]
  T -->|Fail| N[Refuse without LLM]
  A --> API[FastAPI /ask]
  N --> API
  API --> UI[Streamlit]
```

## Local run (Python 3.12, UV, Docker)
```sh
cp .env.example .env
uv sync --group eval --group dev
docker compose up -d qdrant
uv run python download.py
uv run python experiments.py build
uv run python experiments.py compare
# Review results/retrieval.json; set CHUNK_SIZE and RERANK_THRESHOLD in .env.
# Set OPENAI_API_KEY locally.
uv run uvicorn api:app --port 8000
# In another terminal:
uv run streamlit run ui.py
uv run pytest
```

Docker uses the same Qdrant service and volumes. After indexing/calibration, `docker compose up --build` starts API/UI. The services bind localhost; this is not an authenticated multi-tenant service. Model downloads require network and disk space. Do not expose it publicly without authentication, quotas and resource limits.

## Evaluation
The three official NIST PDFs total 723 physical pages; see data/SOURCES.md. Download hashes are recorded locally. The prewritten 30 questions comprise 20 direct, 5 multi-page and 5 unanswerable; page references are physical PDF pages (1-based). Reference answers are source-derived but need independent review. Chunking 256/512/1024 with 12.5% overlap is compared on direct questions. Reranking threshold is chosen from scores; development evaluation reuses those questions, so metrics are in-sample, not held-out generalization. The vector-only configuration uses 1024-token chunks; enhanced configurations use the measured winner, so changes are combined rather than perfectly isolated.

```sh
uv run python evaluate.py --out results/eval
uv run python summarize.py --out results/eval
```
RAGAS 0.3 API, four metrics, two runs per configuration. Set judge and embedding model in .env; temperature zero is not a guarantee of determinism. Review failure_review.json manually (retrieval miss, chunk boundary, table/figure, context ignored, wrong refusal); suggested tags are not adjudicated root causes. Costs use supplied prices and provider usage; judge costs separate/unmeasured. Local embeddings have no provider token charge but consume hardware resources. See results.md for pending measurements.

## Baseline
Create a separate virtual environment in baseline/ and install its original requirements. If the legacy pins fail, record that blocker and use a separately documented compatibility environment, not altered baseline source. Set its API key locally. Run `uv run python baseline_run.py --python baseline/.venv/bin/python` (Windows: Scripts/python.exe). This captures five baseline answers from the AI RMF PDF.

## Limitations
Scans need OCR; tables and figures may lose structure. Repeated headers/footers use a heuristic. Citation IDs are validated and rendered from retrieved context, not free-form model URLs; this does not independently prove every claim is supported. Refusal calibration is development-only. Qdrant collection identity includes corpus hashes, embedding model name and chunk settings; model revisions under the same name are not pinned. A local manifest records embedding name and dimension; no unrelated collection is deleted. Index builds are single-process operations; do not build while serving. No measured live results or public deployment claimed.

Offline CI uses generated test PDFs, deterministic mock embeddings and a local Qdrant instance; it does not establish real retrieval quality. The optional live-model and corpus evaluation must be run separately.

Hybrid retrieval uses a thread bridge for the synchronous Qdrant and BM25 clients, so the fusion fan-out does not require an asynchronous Qdrant client bound to an event loop. The local Qdrant test explicitly permits access from the retrieval worker thread; production uses the HTTP Qdrant service.
