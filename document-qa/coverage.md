# Production-Grade Document Q&A — Project 2 / 20 · v3 dependency audit

[Pinned application](https://github.com/sabareeshrao/Coordinates-of-Project/tree/c609a780a881d2872f75b73ec8458dd09fffd097/document-qa/project) · [History audit](history-audit.md) · [Original baseline](../pdf-qa-agent/)

- 32 tracked application files; 24 indexed; eight exclusions: documentation and preserved baseline files. Repository-level CI is outside application scope. Source bytes and all 103 coordinate IDs unchanged.
- 17 educational domains, 127 replay steps, 863/863 nonblank lines covered.
- Expanded directed references: 136 → 147; hard learning prerequisites: 155 → 175. Old V2 sequence under expanded audit: 0 static and 3 procedural violations. Revised: zero mapped violations, 35 file switches. Qdrant local bootstrap and baseline setup introduced before enhanced indexing; artifact consumers, typed references, callbacks and HTTP contracts checked.
- Previous versions: 252 saved prefixes mapped across V1 and V2. Maximum additional revealed events: 46. V2 IDs unchanged.
- V2 [CI](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/47979604978): 12 Python tests passed and real Chrome smoke passed; [Pages deployment](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/47979603944) successful. V3 modifies only replay and audit; new smoke verification tracked in CI.
- Corpus download/indexing, actual embedding and cross-encoder quality, threshold measurements, live RAGAS and full Docker stack remain unverified. Development questions are not independently reviewed. External internals, nested callbacks and dynamic dispatch not exhaustive. Package versions have ranges, not a committed lockfile. Reconstructed learning order is not actual authoring or runtime order.

## Corrected V2 ordering violations

- docker-compose.yml#L1-L7 before store.py#L37-L70: Documented local Docker workflow: start the Qdrant service before index creation/reload; external Qdrant is an alternative.
- docker-compose.yml#L1-L7 before experiments.py#L30-L67: Documented local bootstrap: running the index-build experiment needs an available Qdrant service.
- baseline_run.py#L28-L29 before ingest.py#L20-L34: Day 02 establishes the unchanged baseline before building enhanced ingestion; pedagogical prerequisite.

## Domains

| Domain | Blocks | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 9 | 4 | 4 | Declares libraries, environment and model settings. |
| Evaluation questions | 9 | 3 | 4 | Defines evaluation questions, reference answers and gold pages. |
| Page extraction | 9 | 3 | 4 | Downloads and extracts PDF pages, preserving file and page metadata. |
| Token chunking | 1 | 0 | 1 | Creates overlapping token chunks with stable IDs. |
| Vector storage | 8 | 1 | 3 | Persists compatible Qdrant vectors and node metadata. |
| Hybrid retrieval | 7 | 1 | 1 | Combines dense and keyword search using reciprocal rank fusion. |
| Reranking | 2 | 0 | 2 | Reranks fused candidates with a cross-encoder. |
| Grounded answers | 12 | 1 | 4 | Generates context-only claims and validates page citations. |
| Refusal control | 8 | 0 | 5 | Calibrates and applies a refusal threshold before generation. |
| Retrieval experiments | 5 | 1 | 2 | Measures chunk sizes, page hits and retrieval timing. |
| API service | 5 | 1 | 3 | Exposes typed HTTP endpoints and index health checks. |
| User interface | 3 | 1 | 1 | Displays API answers and source passages. |
| Baseline comparison | 3 | 1 | 1 | Runs the unchanged original agent in isolation. |
| RAG evaluation | 4 | 1 | 1 | Runs comparative retrieval configurations and RAGAS metrics. |
| Metrics & error analysis | 9 | 1 | 4 | Aggregates latency, quality, refusal and cost measurements. |
| Automated tests | 2 | 2 | 2 | Checks component behavior without live credentials. |
| Container deployment | 7 | 3 | 3 | Packages persistent Qdrant, API and UI services. |

## Exact source ranges

| File | Lines | Block | Domain |
|---|---|---|---|
| .gitignore | 1–9 | exclusions | Project setup |
| pyproject.toml | 1–20 | project | Project setup |
| pyproject.toml | 21–23 | dependency-groups | Project setup |
| pyproject.toml | 24–25 | tool.uv | Project setup |
| pyproject.toml | 26–28 | tool.pytest.ini_options | Project setup |
| .env.example | 1–6 | provider settings | Project setup |
| .env.example | 7–10 | storage settings | Vector storage |
| .env.example | 11–12 | threshold settings | Refusal control |
| .env.example | 13–15 | price settings | Metrics & error analysis |
| data/sources.json | 1–17 | corpus manifest | Page extraction |
| evals/qa.jsonl | 1–20 | 20 direct questions | Evaluation questions |
| evals/qa.jsonl | 21–25 | 5 multi-passage questions | Evaluation questions |
| evals/qa.jsonl | 26–30 | 5 unanswerable questions | Evaluation questions |
| config.py | 1–5 | imports | Project setup |
| config.py | 8–17 | Config | Project setup |
| config.py | 19–30 | Config.load | Project setup |
| schemas.py | 1–3 | imports | Evaluation questions |
| schemas.py | 5–5 | REFUSAL | Refusal control |
| schemas.py | 8–9 | Ask | API service |
| schemas.py | 12–15 | Citation | Grounded answers |
| schemas.py | 18–23 | Answer | Grounded answers |
| schemas.py | 26–28 | Gold | Evaluation questions |
| schemas.py | 31–38 | Question | Evaluation questions |
| schemas.py | 41–43 | Claim | Grounded answers |
| schemas.py | 46–48 | Draft | Grounded answers |
| dataset.py | 1–5 | imports | Evaluation questions |
| dataset.py | 8–19 | load_questions | Evaluation questions |
| download.py | 1–7 | imports | Page extraction |
| download.py | 10–30 | download | Page extraction |
| download.py | 33–34 | execution guard | Page extraction |
| ingest.py | 1–8 | imports | Page extraction |
| ingest.py | 11–17 | strip_repeated_edges | Page extraction |
| ingest.py | 20–34 | load_pages | Page extraction |
| ingest.py | 37–45 | chunk_pages | Token chunking |
| store.py | 1–12 | imports | Vector storage |
| store.py | 15–21 | identity | Vector storage |
| store.py | 24–27 | write_json | Vector storage |
| store.py | 30–30 | Store | Vector storage |
| store.py | 31–35 | Store.__init__ | Vector storage |
| store.py | 37–70 | Store.open | Vector storage |
| retrieve.py | 1–9 | imports | Hybrid retrieval |
| retrieve.py | 12–13 | ThreadedRetriever | Hybrid retrieval |
| retrieve.py | 14–16 | ThreadedRetriever.__init__ | Hybrid retrieval |
| retrieve.py | 18–19 | ThreadedRetriever._retrieve | Hybrid retrieval |
| retrieve.py | 21–22 | ThreadedRetriever._aretrieve | Hybrid retrieval |
| retrieve.py | 25–25 | Retriever | Hybrid retrieval |
| retrieve.py | 26–32 | Retriever.__init__ | Hybrid retrieval |
| retrieve.py | 34–51 | Retriever.search | Reranking |
| experiments.py | 1–9 | imports | Retrieval experiments |
| experiments.py | 12–15 | hit_rate | Retrieval experiments |
| experiments.py | 18–27 | calibrate | Refusal control |
| experiments.py | 30–67 | main | Retrieval experiments |
| experiments.py | 70–71 | execution guard | Retrieval experiments |
| answer.py | 1–7 | imports | Grounded answers |
| answer.py | 10–11 | contexts | Grounded answers |
| answer.py | 14–18 | estimated_cost | Metrics & error analysis |
| answer.py | 21–39 | render | Grounded answers |
| answer.py | 42–42 | Generator | Grounded answers |
| answer.py | 43–45 | Generator.__init__ | Grounded answers |
| answer.py | 47–56 | Generator.generate | Grounded answers |
| answer.py | 59–59 | QA | Refusal control |
| answer.py | 60–61 | QA.__init__ | Refusal control |
| answer.py | 63–83 | QA.ask | Refusal control |
| api.py | 1–9 | imports | API service |
| api.py | 12–51 | create_app | API service |
| api.py | 54–54 | app | API service |
| ui.py | 1–4 | imports | User interface |
| ui.py | 7–24 | main | User interface |
| ui.py | 27–28 | execution guard | User interface |
| baseline_run.py | 1–7 | imports | Baseline comparison |
| baseline_run.py | 10–25 | main | Baseline comparison |
| baseline_run.py | 28–29 | execution guard | Baseline comparison |
| evaluate.py | 1–10 | imports | RAG evaluation |
| evaluate.py | 13–23 | ragas_scores | RAG evaluation |
| evaluate.py | 26–64 | main | RAG evaluation |
| evaluate.py | 67–68 | execution guard | RAG evaluation |
| summarize.py | 1–7 | imports | Metrics & error analysis |
| summarize.py | 10–12 | avg | Metrics & error analysis |
| summarize.py | 15–17 | percentile | Metrics & error analysis |
| summarize.py | 20–36 | summarize | Metrics & error analysis |
| summarize.py | 39–51 | main | Metrics & error analysis |
| summarize.py | 54–55 | execution guard | Metrics & error analysis |
| tests/test_core.py | 1–13 | imports | Automated tests |
| tests/test_core.py | 16–18 | test_dataset | Evaluation questions |
| tests/test_core.py | 21–35 | test_ingestion | Page extraction |
| tests/test_core.py | 38–40 | test_header_cleanup | Page extraction |
| tests/test_core.py | 43–49 | test_citations | Grounded answers |
| tests/test_core.py | 52–59 | test_refusal_before_generation | Refusal control |
| tests/test_core.py | 62–64 | test_calibration | Refusal control |
| tests/test_core.py | 67–74 | test_api | API service |
| tests/test_core.py | 77–80 | test_statistics | Metrics & error analysis |
| tests/test_core.py | 83–86 | test_hit_rate | Retrieval experiments |
| tests/test_core.py | 88–110 | test_local_qdrant_and_bm25 | Vector storage |
| tests/test_rerank.py | 1–6 | imports | Automated tests |
| tests/test_rerank.py | 9–20 | test_rerank_top_five | Reranking |
| tests/test_rerank.py | 23–30 | test_grounded_answer | Grounded answers |
| .dockerignore | 1–9 | exclusions | Container deployment |
| Dockerfile | 1–6 | base and dependencies | Container deployment |
| Dockerfile | 7–9 | application and launch | Container deployment |
| docker-compose.yml | 1–7 | Qdrant service | Container deployment |
| docker-compose.yml | 8–27 | api service | Container deployment |
| docker-compose.yml | 28–37 | ui service | Container deployment |
| docker-compose.yml | 38–40 | persistent volumes | Container deployment |

## Source inventory

| File | Primary domain | Layer | Blob |
|---|---|---|---|
| .gitignore | Project setup | Configuration | 71a581c61443cdb4e2e2fa183f971d88e4296a74 |
| pyproject.toml | Project setup | Configuration | b57bc1089abaf3e174ff9ba02597a7b8dca7f864 |
| .env.example | Project setup | Configuration | a28d265344c07a0312e17648de46599d569b7bbe |
| data/sources.json | Page extraction | Dataset | 0b3629c19014779f4aa2aa4d0a0c6984e8f4fff8 |
| evals/qa.jsonl | Evaluation questions | Dataset | f6f7c150a5d220821bb0028ad379ae614de03965 |
| config.py | Project setup | Configuration | 0582cf668b354ea3232a65dd9db97b54a008edd2 |
| schemas.py | Evaluation questions | Contracts | 58bc64961eea733348022d8d1c24ed29e7965646 |
| dataset.py | Evaluation questions | Dataset | b1d51ddd373e3cdf75c83ab0c2dc245522a09746 |
| download.py | Page extraction | Ingestion | 245a7f5b6f7a76fe81dc63e73c5549d9f8487ae1 |
| ingest.py | Page extraction | Ingestion | be294181b5e4296ad7fd790bbeec1e6950c08e86 |
| store.py | Vector storage | Storage | 19dc27f5d6e7d37d7ffe3b26e755815b5e5e09a6 |
| retrieve.py | Hybrid retrieval | Retrieval | 6f1b9afddf8acbcd70803cb1d8abeac4ee7d3ea1 |
| experiments.py | Retrieval experiments | Evaluation | 3d832ac92e80d70e62640d482ba07bc2f28ae042 |
| answer.py | Grounded answers | Generation | 1c3727b017bdf01c22a4e59c9b8c968c30637338 |
| api.py | API service | API | 4f865554b4f6cbffa900743ef2533e5dd4bceb4f |
| ui.py | User interface | Interface | 072f480b1951a14b5665ec4b1596a78e34c04735 |
| baseline_run.py | Baseline comparison | Evaluation | 3cbb41b0ff36022102687e1c58a2300bf5da5e9a |
| evaluate.py | RAG evaluation | Evaluation | 6d0019aeef7f51187ed45a2bacf890c88688f9cd |
| summarize.py | Metrics & error analysis | Evaluation | b7dda566c146b80161907bf64da5cd39dae01151 |
| tests/test_core.py | Automated tests | Testing | 9c1ddfd2e84cd18d1fe00c3a1e34b6d0c8f67f7a |
| tests/test_rerank.py | Automated tests | Testing | 7e71d9faefcc0988df976aae7efabda5babe63f8 |
| .dockerignore | Container deployment | Deployment | 5e8246fb43ba515b11e4f3604bb6890d1c1452d0 |
| Dockerfile | Container deployment | Deployment | a2d7f3aa49059971d5892c25438f893e9b92eda2 |
| docker-compose.yml | Container deployment | Deployment | 10dd00ebc04c136a35779588ef225b0d9d444bb9 |

## Replay phases

- Foundations: 9 coordinates
- Corpus and evaluation: 4 coordinates
- Contracts: 14 coordinates
- Corpus acquisition: 3 coordinates
- Ingestion and chunking: 2 coordinates
- Hybrid retrieval: 6 coordinates
- Grounded answers: 9 coordinates
- UI: 1 coordinates
- Original baseline setup: 3 coordinates
- Ingestion and chunking: 2 coordinates
- Persistent vectors: 5 coordinates
- Experiments and calibration: 3 coordinates
- API: 1 coordinates
- RAGAS evaluation: 2 coordinates
- Metrics and review: 4 coordinates
- Tests: 1 coordinates
- Container deployment: 2 coordinates
- Local database bootstrap: 2 coordinates
- Persistent vectors: 1 coordinates
- Hybrid retrieval: 2 coordinates
- Experiments and calibration: 2 coordinates
- Grounded answers: 1 coordinates
- API: 2 coordinates
- UI: 2 coordinates
- RAGAS evaluation: 2 coordinates
- Metrics and review: 2 coordinates
- Tests: 13 coordinates
- Container deployment: 3 coordinates

## Replay

| Step | Event |
|---:|---|
| 1 | file:.gitignore |
| 2 | .gitignore#L1-L9 |
| 3 | file:pyproject.toml |
| 4 | pyproject.toml#L1-L20 |
| 5 | pyproject.toml#L21-L23 |
| 6 | pyproject.toml#L24-L25 |
| 7 | pyproject.toml#L26-L28 |
| 8 | file:.env.example |
| 9 | .env.example#L1-L6 |
| 10 | .env.example#L7-L10 |
| 11 | .env.example#L11-L12 |
| 12 | .env.example#L13-L15 |
| 13 | file:data/sources.json |
| 14 | data/sources.json#L1-L17 |
| 15 | file:evals/qa.jsonl |
| 16 | evals/qa.jsonl#L1-L20 |
| 17 | evals/qa.jsonl#L21-L25 |
| 18 | evals/qa.jsonl#L26-L30 |
| 19 | file:config.py |
| 20 | config.py#L1-L5 |
| 21 | config.py#L8-L17 |
| 22 | config.py#L19-L30 |
| 23 | file:schemas.py |
| 24 | schemas.py#L1-L3 |
| 25 | schemas.py#L5-L5 |
| 26 | schemas.py#L8-L9 |
| 27 | schemas.py#L12-L15 |
| 28 | schemas.py#L18-L23 |
| 29 | schemas.py#L26-L28 |
| 30 | schemas.py#L31-L38 |
| 31 | schemas.py#L41-L43 |
| 32 | schemas.py#L46-L48 |
| 33 | file:dataset.py |
| 34 | dataset.py#L1-L5 |
| 35 | dataset.py#L8-L19 |
| 36 | file:download.py |
| 37 | download.py#L1-L7 |
| 38 | download.py#L10-L30 |
| 39 | download.py#L33-L34 |
| 40 | file:ingest.py |
| 41 | ingest.py#L1-L8 |
| 42 | ingest.py#L11-L17 |
| 43 | file:retrieve.py |
| 44 | retrieve.py#L1-L9 |
| 45 | retrieve.py#L12-L13 |
| 46 | retrieve.py#L14-L16 |
| 47 | retrieve.py#L18-L19 |
| 48 | retrieve.py#L21-L22 |
| 49 | retrieve.py#L25-L25 |
| 50 | file:answer.py |
| 51 | answer.py#L1-L7 |
| 52 | answer.py#L10-L11 |
| 53 | answer.py#L14-L18 |
| 54 | answer.py#L21-L39 |
| 55 | answer.py#L42-L42 |
| 56 | answer.py#L43-L45 |
| 57 | answer.py#L47-L56 |
| 58 | answer.py#L59-L59 |
| 59 | answer.py#L60-L61 |
| 60 | file:ui.py |
| 61 | ui.py#L1-L4 |
| 62 | file:baseline_run.py |
| 63 | baseline_run.py#L1-L7 |
| 64 | baseline_run.py#L10-L25 |
| 65 | baseline_run.py#L28-L29 |
| 66 | ingest.py#L20-L34 |
| 67 | ingest.py#L37-L45 |
| 68 | file:store.py |
| 69 | store.py#L1-L12 |
| 70 | store.py#L15-L21 |
| 71 | store.py#L24-L27 |
| 72 | store.py#L30-L30 |
| 73 | store.py#L31-L35 |
| 74 | file:experiments.py |
| 75 | experiments.py#L1-L9 |
| 76 | experiments.py#L12-L15 |
| 77 | experiments.py#L18-L27 |
| 78 | file:api.py |
| 79 | api.py#L1-L9 |
| 80 | file:evaluate.py |
| 81 | evaluate.py#L1-L10 |
| 82 | evaluate.py#L13-L23 |
| 83 | file:summarize.py |
| 84 | summarize.py#L1-L7 |
| 85 | summarize.py#L10-L12 |
| 86 | summarize.py#L15-L17 |
| 87 | summarize.py#L20-L36 |
| 88 | file:tests/test_rerank.py |
| 89 | tests/test_rerank.py#L1-L6 |
| 90 | file:.dockerignore |
| 91 | .dockerignore#L1-L9 |
| 92 | file:Dockerfile |
| 93 | Dockerfile#L1-L6 |
| 94 | file:docker-compose.yml |
| 95 | docker-compose.yml#L38-L40 |
| 96 | docker-compose.yml#L1-L7 |
| 97 | store.py#L37-L70 |
| 98 | retrieve.py#L26-L32 |
| 99 | retrieve.py#L34-L51 |
| 100 | experiments.py#L30-L67 |
| 101 | experiments.py#L70-L71 |
| 102 | answer.py#L63-L83 |
| 103 | api.py#L12-L51 |
| 104 | api.py#L54-L54 |
| 105 | ui.py#L7-L24 |
| 106 | ui.py#L27-L28 |
| 107 | evaluate.py#L26-L64 |
| 108 | evaluate.py#L67-L68 |
| 109 | summarize.py#L39-L51 |
| 110 | summarize.py#L54-L55 |
| 111 | file:tests/test_core.py |
| 112 | tests/test_core.py#L1-L13 |
| 113 | tests/test_core.py#L16-L18 |
| 114 | tests/test_core.py#L21-L35 |
| 115 | tests/test_core.py#L38-L40 |
| 116 | tests/test_core.py#L43-L49 |
| 117 | tests/test_core.py#L52-L59 |
| 118 | tests/test_core.py#L62-L64 |
| 119 | tests/test_core.py#L67-L74 |
| 120 | tests/test_core.py#L77-L80 |
| 121 | tests/test_core.py#L83-L86 |
| 122 | tests/test_core.py#L88-L110 |
| 123 | tests/test_rerank.py#L9-L20 |
| 124 | tests/test_rerank.py#L23-L30 |
| 125 | Dockerfile#L7-L9 |
| 126 | docker-compose.yml#L8-L27 |
| 127 | docker-compose.yml#L28-L37 |

## Directed evidence

- dataset.py#L1-L5 → schemas.py#L31-L38: dataset.py:5 imports schemas.Question (import)
- download.py#L1-L7 → config.py#L8-L17: download.py:7 imports config.Config (import)
- store.py#L1-L12 → config.py#L8-L17: store.py:11 imports config.Config (import)
- store.py#L1-L12 → ingest.py#L20-L34: store.py:12 imports ingest.load_pages (import)
- store.py#L1-L12 → ingest.py#L37-L45: store.py:12 imports ingest.chunk_pages (import)
- experiments.py#L1-L9 → config.py#L8-L17: experiments.py:6 imports config.Config (import)
- experiments.py#L1-L9 → store.py#L30-L30: experiments.py:7 imports store.Store (import)
- experiments.py#L1-L9 → store.py#L24-L27: experiments.py:7 imports store.write_json (import)
- experiments.py#L1-L9 → retrieve.py#L25-L25: experiments.py:8 imports retrieve.Retriever (import)
- experiments.py#L1-L9 → dataset.py#L8-L19: experiments.py:9 imports dataset.load_questions (import)
- answer.py#L1-L7 → schemas.py#L18-L23: answer.py:7 imports schemas.Answer (import)
- answer.py#L1-L7 → schemas.py#L12-L15: answer.py:7 imports schemas.Citation (import)
- answer.py#L1-L7 → schemas.py#L46-L48: answer.py:7 imports schemas.Draft (import)
- answer.py#L1-L7 → schemas.py#L5-L5: answer.py:7 imports schemas.REFUSAL (import)
- api.py#L1-L9 → config.py#L8-L17: api.py:5 imports config.Config (import)
- api.py#L1-L9 → store.py#L30-L30: api.py:6 imports store.Store (import)
- api.py#L1-L9 → retrieve.py#L25-L25: api.py:7 imports retrieve.Retriever (import)
- api.py#L1-L9 → answer.py#L42-L42: api.py:8 imports answer.Generator (import)
- api.py#L1-L9 → answer.py#L59-L59: api.py:8 imports answer.QA (import)
- api.py#L1-L9 → schemas.py#L8-L9: api.py:9 imports schemas.Ask (import)
- api.py#L1-L9 → schemas.py#L18-L23: api.py:9 imports schemas.Answer (import)
- baseline_run.py#L1-L7 → dataset.py#L8-L19: baseline_run.py:7 imports dataset.load_questions (import)
- evaluate.py#L1-L10 → config.py#L8-L17: evaluate.py:6 imports config.Config (import)
- evaluate.py#L1-L10 → store.py#L30-L30: evaluate.py:7 imports store.Store (import)
- evaluate.py#L1-L10 → store.py#L24-L27: evaluate.py:7 imports store.write_json (import)
- evaluate.py#L1-L10 → retrieve.py#L25-L25: evaluate.py:8 imports retrieve.Retriever (import)
- evaluate.py#L1-L10 → answer.py#L59-L59: evaluate.py:9 imports answer.QA (import)
- evaluate.py#L1-L10 → answer.py#L42-L42: evaluate.py:9 imports answer.Generator (import)
- evaluate.py#L1-L10 → dataset.py#L8-L19: evaluate.py:10 imports dataset.load_questions (import)
- summarize.py#L1-L7 → store.py#L24-L27: summarize.py:7 imports store.write_json (import)
- tests/test_core.py#L1-L13 → schemas.py#L46-L48: tests/test_core.py:7 imports schemas.Draft (import)
- tests/test_core.py#L1-L13 → schemas.py#L41-L43: tests/test_core.py:7 imports schemas.Claim (import)
- tests/test_core.py#L1-L13 → schemas.py#L5-L5: tests/test_core.py:7 imports schemas.REFUSAL (import)
- tests/test_core.py#L1-L13 → schemas.py#L18-L23: tests/test_core.py:7 imports schemas.Answer (import)
- tests/test_core.py#L1-L13 → ingest.py#L11-L17: tests/test_core.py:8 imports ingest.strip_repeated_edges (import)
- tests/test_core.py#L1-L13 → ingest.py#L20-L34: tests/test_core.py:8 imports ingest.load_pages (import)
- tests/test_core.py#L1-L13 → ingest.py#L37-L45: tests/test_core.py:8 imports ingest.chunk_pages (import)
- tests/test_core.py#L1-L13 → dataset.py#L8-L19: tests/test_core.py:9 imports dataset.load_questions (import)
- tests/test_core.py#L1-L13 → answer.py#L59-L59: tests/test_core.py:10 imports answer.QA (import)
- tests/test_core.py#L1-L13 → answer.py#L21-L39: tests/test_core.py:10 imports answer.render (import)
- tests/test_core.py#L1-L13 → experiments.py#L18-L27: tests/test_core.py:11 imports experiments.calibrate (import)
- tests/test_core.py#L1-L13 → experiments.py#L12-L15: tests/test_core.py:11 imports experiments.hit_rate (import)
- tests/test_core.py#L1-L13 → api.py#L12-L51: tests/test_core.py:12 imports api.create_app (import)
- tests/test_core.py#L1-L13 → summarize.py#L10-L12: tests/test_core.py:13 imports summarize.avg (import)
- tests/test_core.py#L1-L13 → summarize.py#L15-L17: tests/test_core.py:13 imports summarize.percentile (import)
- tests/test_core.py#L88-L110 → config.py#L8-L17: tests/test_core.py:91 imports config.Config (import)
- tests/test_core.py#L88-L110 → store.py#L30-L30: tests/test_core.py:92 imports store.Store (import)
- tests/test_core.py#L88-L110 → retrieve.py#L25-L25: tests/test_core.py:93 imports retrieve.Retriever (import)
- tests/test_rerank.py#L1-L6 → retrieve.py#L25-L25: tests/test_rerank.py:4 imports retrieve.Retriever (import)
- tests/test_rerank.py#L1-L6 → answer.py#L59-L59: tests/test_rerank.py:5 imports answer.QA (import)
- tests/test_rerank.py#L1-L6 → schemas.py#L46-L48: tests/test_rerank.py:6 imports schemas.Draft (import)
- tests/test_rerank.py#L1-L6 → schemas.py#L41-L43: tests/test_rerank.py:6 imports schemas.Claim (import)
- download.py#L33-L34 → download.py#L10-L30: download.py:34 print(json.dumps(download(Config.load().data), indent=2)) → download.py (download) (explicit call)
- ingest.py#L20-L34 → ingest.py#L11-L17: ingest.py:25 cleaned = strip_repeated_edges(raw) → ingest.py (strip_repeated_edges) (explicit call)
- store.py#L37-L70 → ingest.py#L20-L34: store.py:61 pages, skipped = load_pages(self.config.data) → ingest.py (load_pages) (explicit call)
- store.py#L37-L70 → ingest.py#L37-L45: store.py:62 nodes = chunk_pages(pages, size) → ingest.py (chunk_pages) (explicit call)
- store.py#L37-L70 → store.py#L15-L21: store.py:39 spec, name = identity(self.config, size) → store.py (identity) (explicit call)
- store.py#L37-L70 → store.py#L24-L27: store.py:68 write_json(nodes_path, [n.to_dict() for n in nodes]) → store.py (write_json) (explicit call)
- retrieve.py#L26-L32 → retrieve.py#L14-L16: retrieve.py:29 self.hybrid = QueryFusionRetriever([ThreadedRetriever(self.dense), ThreadedRetriever(self.sparse)], llm=MockLLM(), → retrieve.py (ThreadedRetriever.__init__) (explicit call)
- experiments.py#L30-L67 → store.py#L31-L35: experiments.py:36 store = Store(config) → store.py (Store.__init__) (explicit call)
- experiments.py#L30-L67 → store.py#L24-L27: experiments.py:66 write_json(out/"retrieval.json",{"chunking":chunk_results,"winner":winner,"collection":meta["collection"],"threshold":threshold,"calibration":"in-sample develop → store.py (write_json) (explicit call)
- experiments.py#L30-L67 → retrieve.py#L26-L32: experiments.py:49 retrieval = Retriever(index,nodes,config.rerank) → retrieve.py (Retriever.__init__) (explicit call)
- experiments.py#L30-L67 → dataset.py#L8-L19: experiments.py:37 questions = load_questions(Path("evals/qa.jsonl"), config.data) → dataset.py (load_questions) (explicit call)
- experiments.py#L30-L67 → experiments.py#L12-L15: experiments.py:50 hits=[hit_rate(retrieval.search(q.question,"vector")[0],q) for q in questions if q.type=="answerable"] → experiments.py (hit_rate) (explicit call)
- experiments.py#L30-L67 → experiments.py#L18-L27: experiments.py:65 threshold=calibrate(scores) → experiments.py (calibrate) (explicit call)
- experiments.py#L70-L71 → experiments.py#L30-L67: experiments.py:71 main() → experiments.py (main) (explicit call)
- answer.py#L21-L39 → schemas.py#L12-L15: answer.py:37 citations[i] = Citation(file=e["file"], page=e["page"], snippet=e["snippet"]) → schemas.py (Citation) (explicit call)
- answer.py#L63-L83 → schemas.py#L18-L23: answer.py:82 result = Answer(answer=text, citations=cites, refused=text == REFUSAL, latency_ms=(perf_counter()-start)*1000, metrics=metrics) → schemas.py (Answer) (explicit call)
- answer.py#L63-L83 → answer.py#L10-L11: answer.py:66 evidence = contexts(nodes) → answer.py (contexts) (explicit call)
- answer.py#L63-L83 → answer.py#L14-L18: answer.py:80 metrics["cost_usd"] = estimated_cost(usage["input_tokens"], usage["output_tokens"]) → answer.py (estimated_cost) (explicit call)
- answer.py#L63-L83 → answer.py#L21-L39: answer.py:78 text, cites = render(draft, evidence) if draft is not None else (REFUSAL, []) → answer.py (render) (explicit call)
- api.py#L12-L51 → store.py#L31-L35: api.py:22 store=Store(cfg) → store.py (Store.__init__) (explicit call)
- api.py#L12-L51 → retrieve.py#L26-L32: api.py:25 app.state.engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → retrieve.py (Retriever.__init__) (explicit call)
- api.py#L12-L51 → answer.py#L43-L45: api.py:25 app.state.engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → answer.py (Generator.__init__) (explicit call)
- api.py#L12-L51 → answer.py#L60-L61: api.py:25 app.state.engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → answer.py (QA.__init__) (explicit call)
- api.py#L54-L54 → api.py#L12-L51: api.py:54 app=create_app() → api.py (create_app) (explicit call)
- ui.py#L27-L28 → ui.py#L7-L24: ui.py:28 main() → ui.py (main) (explicit call)
- baseline_run.py#L10-L25 → dataset.py#L8-L19: baseline_run.py:16 rows=load_questions(root/"evals/qa.jsonl") → dataset.py (load_questions) (explicit call)
- baseline_run.py#L28-L29 → baseline_run.py#L10-L25: baseline_run.py:29 main() → baseline_run.py (main) (explicit call)
- evaluate.py#L26-L64 → store.py#L31-L35: evaluate.py:38 store=Store(cfg) → store.py (Store.__init__) (explicit call)
- evaluate.py#L26-L64 → store.py#L24-L27: evaluate.py:56 write_json(out/"runs.json",all_rows) → store.py (write_json) (explicit call)
- evaluate.py#L26-L64 → retrieve.py#L26-L32: evaluate.py:43 engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → retrieve.py (Retriever.__init__) (explicit call)
- evaluate.py#L26-L64 → answer.py#L60-L61: evaluate.py:43 engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → answer.py (QA.__init__) (explicit call)
- evaluate.py#L26-L64 → answer.py#L43-L45: evaluate.py:43 engine=QA(Retriever(index,nodes,cfg.rerank),Generator(cfg.answer_model),cfg.threshold) → answer.py (Generator.__init__) (explicit call)
- evaluate.py#L26-L64 → dataset.py#L8-L19: evaluate.py:37 questions=load_questions(Path("evals/qa.jsonl"),cfg.data) → dataset.py (load_questions) (explicit call)
- evaluate.py#L26-L64 → evaluate.py#L13-L23: evaluate.py:59 scores=ragas_scores(valid) → evaluate.py (ragas_scores) (explicit call)
- evaluate.py#L67-L68 → evaluate.py#L26-L64: evaluate.py:68 main() → evaluate.py (main) (explicit call)
- summarize.py#L20-L36 → summarize.py#L10-L12: summarize.py:27 costs=avg([r["metrics"].get("cost_usd") for r in valid]) → summarize.py (avg) (explicit call)
- summarize.py#L20-L36 → summarize.py#L15-L17: summarize.py:32 output.append({"mode":mode,"runs":len(group),"successful":len(valid),"hit_rate_at_5":avg(direct),"multi_page_coverage_at_5":avg(multi),"correct_negative_refusal → summarize.py (percentile) (explicit call)
- summarize.py#L39-L51 → store.py#L24-L27: summarize.py:44 write_json(out/"summary.json",summary) → store.py (write_json) (explicit call)
- summarize.py#L39-L51 → summarize.py#L20-L36: summarize.py:43 summary,failures=summarize(json.loads((out/"runs.json").read_text())) → summarize.py (summarize) (explicit call)
- summarize.py#L54-L55 → summarize.py#L39-L51: summarize.py:55 main() → summarize.py (main) (explicit call)
- tests/test_core.py#L16-L18 → dataset.py#L8-L19: tests/test_core.py:17 rows=load_questions(Path("evals/qa.jsonl")) → dataset.py (load_questions) (explicit call)
- tests/test_core.py#L21-L35 → ingest.py#L20-L34: tests/test_core.py:30 pages,skipped=load_pages(tmp_path) → ingest.py (load_pages) (explicit call)
- tests/test_core.py#L21-L35 → ingest.py#L37-L45: tests/test_core.py:33 nodes=chunk_pages(pages,256) → ingest.py (chunk_pages) (explicit call)
- tests/test_core.py#L38-L40 → ingest.py#L11-L17: tests/test_core.py:40 assert strip_repeated_edges(pages)==["Body "+str(i) for i in range(5)] → ingest.py (strip_repeated_edges) (explicit call)
- tests/test_core.py#L43-L49 → schemas.py#L46-L48: tests/test_core.py:45 good=Draft(refused=False,claims=[Claim(text="A fact.",evidence_ids=[1])]) → schemas.py (Draft) (explicit call)
- tests/test_core.py#L43-L49 → schemas.py#L41-L43: tests/test_core.py:45 good=Draft(refused=False,claims=[Claim(text="A fact.",evidence_ids=[1])]) → schemas.py (Claim) (explicit call)
- tests/test_core.py#L43-L49 → answer.py#L21-L39: tests/test_core.py:46 text,cites=render(good,evidence) → answer.py (render) (explicit call)
- tests/test_core.py#L52-L59 → answer.py#L60-L61: tests/test_core.py:58 result,_=QA(retrieval,NoGenerate(),0).ask("Question") → answer.py (QA.__init__) (explicit call)
- tests/test_core.py#L62-L64 → experiments.py#L18-L27: tests/test_core.py:63 threshold=calibrate([(2,True),(3,True),(-2,False),(-1,False)]) → experiments.py (calibrate) (explicit call)
- tests/test_core.py#L67-L74 → schemas.py#L18-L23: tests/test_core.py:70 return Answer(answer=REFUSAL,citations=[],latency_ms=1,refused=True),[] → schemas.py (Answer) (explicit call)
- tests/test_core.py#L67-L74 → api.py#L12-L51: tests/test_core.py:71 with TestClient(create_app(Engine())) as client: → api.py (create_app) (explicit call)
- tests/test_core.py#L77-L80 → summarize.py#L10-L12: tests/test_core.py:78 assert avg([None,2,4])==3 → summarize.py (avg) (explicit call)
- tests/test_core.py#L77-L80 → summarize.py#L15-L17: tests/test_core.py:80 assert percentile([1,2,3,4],.95)==4 → summarize.py (percentile) (explicit call)
- tests/test_core.py#L83-L86 → dataset.py#L8-L19: tests/test_core.py:84 q=load_questions(Path("evals/qa.jsonl"))[0] → dataset.py (load_questions) (explicit call)
- tests/test_core.py#L83-L86 → experiments.py#L12-L15: tests/test_core.py:86 assert hit_rate([n],q)==1 → experiments.py (hit_rate) (explicit call)
- tests/test_core.py#L88-L110 → store.py#L31-L35: tests/test_core.py:103 store=Store(cfg,embedding=MockEmbedding(embed_dim=8),client=client) → store.py (Store.__init__) (explicit call)
- tests/test_core.py#L88-L110 → retrieve.py#L26-L32: tests/test_core.py:107 retrieved,_=Retriever(index,nodes,"unused").search("A123","hybrid") → retrieve.py (Retriever.__init__) (explicit call)
- tests/test_rerank.py#L23-L30 → answer.py#L60-L61: tests/test_rerank.py:27 result,contexts=QA(retriever,generator,0).ask("What is the limit?") → answer.py (QA.__init__) (explicit call)
- tests/test_rerank.py#L23-L30 → schemas.py#L46-L48: tests/test_rerank.py:26 generator=SimpleNamespace(generate=lambda *args:(Draft(refused=False,claims=[Claim(text="The limit is 20.",evidence_ids=[1])]),{"input_tokens":10,"output_tokens → schemas.py (Draft) (explicit call)
- tests/test_rerank.py#L23-L30 → schemas.py#L41-L43: tests/test_rerank.py:26 generator=SimpleNamespace(generate=lambda *args:(Draft(refused=False,claims=[Claim(text="The limit is 20.",evidence_ids=[1])]),{"input_tokens":10,"output_tokens → schemas.py (Claim) (explicit call)
- config.py#L19-L30 → config.py#L8-L17: config.py:26 return cls(Path(os.getenv("DATA_DIR", "data")), Path(os.getenv("INDEX_DIR", "indexes")), → config.py:8-17 (Config) (qualified reference)
- schemas.py#L18-L23 → schemas.py#L12-L15: schemas.py:20 citations: list[Citation] → schemas.py:12-15 (Citation) (qualified reference)
- schemas.py#L31-L38 → schemas.py#L26-L28: schemas.py:38 gold: list[Gold] → schemas.py:26-28 (Gold) (qualified reference)
- schemas.py#L46-L48 → schemas.py#L41-L43: schemas.py:48 claims: list[Claim] → schemas.py:41-43 (Claim) (qualified reference)
- answer.py#L47-L56 → schemas.py#L46-L48: answer.py:53 response_format=Draft) → schemas.py:46-48 (Draft) (qualified reference)
- answer.py#L63-L83 → retrieve.py#L34-L51: answer.py:65 nodes, metrics = self.retriever.search(question, mode) → retrieve.py:34-51 (Retriever.search) (qualified reference)
- answer.py#L63-L83 → answer.py#L47-L56: answer.py:77 draft, usage = self.generator.generate(question, evidence) → answer.py:47-56 (Generator.generate) (qualified reference)
- experiments.py#L30-L67 → store.py#L37-L70: experiments.py:42 _,_,meta = store.open(size,build=True) → store.py:37-70 (Store.open) (qualified reference)
- experiments.py#L30-L67 → retrieve.py#L34-L51: experiments.py:50 hits=[hit_rate(retrieval.search(q.question,"vector")[0],q) for q in questions if q.type=="answerable"] → retrieve.py:34-51 (Retriever.search) (qualified reference)
- api.py#L12-L51 → store.py#L37-L70: api.py:23 index,nodes,_=store.open(cfg.size) → store.py:37-70 (Store.open) (qualified reference)
- api.py#L12-L51 → answer.py#L63-L83: api.py:46 result,_=app.state.engine.ask(body.question.strip()) → answer.py:63-83 (QA.ask) (qualified reference)
- evaluate.py#L26-L64 → store.py#L37-L70: evaluate.py:42 index,nodes,meta=store.open(1024 if mode=="vector" else cfg.size) → store.py:37-70 (Store.open) (qualified reference)
- evaluate.py#L26-L64 → answer.py#L63-L83: evaluate.py:48 answer,evidence=engine.ask(q.question,mode) → answer.py:63-83 (QA.ask) (qualified reference)
- tests/test_core.py#L88-L110 → store.py#L37-L70: tests/test_core.py:104 index,nodes,meta=store.open(256,build=True) → store.py:37-70 (Store.open) (qualified reference)
- tests/test_core.py#L88-L110 → retrieve.py#L34-L51: tests/test_core.py:107 retrieved,_=Retriever(index,nodes,"unused").search("A123","hybrid") → retrieve.py:34-51 (Retriever.search) (qualified reference)
- tests/test_rerank.py#L9-L20 → retrieve.py#L34-L51: tests/test_rerank.py:18 ranked,timing=r.search("query","hybrid_rerank") → retrieve.py:34-51 (Retriever.search) (qualified reference)
- tests/test_rerank.py#L23-L30 → answer.py#L63-L83: tests/test_rerank.py:27 result,contexts=QA(retriever,generator,0).ask("What is the limit?") → answer.py:63-83 (QA.ask) (qualified reference)
- tests/test_core.py#L52-L59 → answer.py#L63-L83: tests/test_core.py:58 result,_=QA(retrieval,NoGenerate(),0).ask("Question") → answer.py:63-83 (QA.ask) (qualified reference)
- download.py#L33-L34 → config.py#L19-L30: download.py:34 print(json.dumps(download(Config.load().data), indent=2)) → config.py:19-30 (Config.load) (qualified reference)
- experiments.py#L30-L67 → config.py#L19-L30: experiments.py:35 config = Config.load() → config.py:19-30 (Config.load) (qualified reference)
- api.py#L12-L51 → config.py#L19-L30: api.py:19 cfg=Config.load() → config.py:19-30 (Config.load) (qualified reference)
- evaluate.py#L26-L64 → config.py#L19-L30: evaluate.py:34 cfg=Config.load() → config.py:19-30 (Config.load) (qualified reference)
- Dockerfile#L7-L9 → api.py#L54-L54: Dockerfile:9 CMD ["uvicorn","api:app","--host","0.0.0.0","--port","8000"] → api.py:54-54 (app) (command entrypoint)
- docker-compose.yml#L28-L37 → ui.py#L27-L28: docker-compose.yml:30 command: ["streamlit","run","ui.py","--server.address=0.0.0.0"] → ui.py:27-28 (execution guard) (command entrypoint)
- answer.py#L21-L39 → schemas.py#L5-L5: answer.py:23 return REFUSAL, [] → schemas.py:5-5 (REFUSAL) (constant reference)
- answer.py#L63-L83 → schemas.py#L5-L5: answer.py:74 text, cites = REFUSAL, [] → schemas.py:5-5 (REFUSAL) (constant reference)
- dataset.py#L8-L19 → schemas.py#L31-L38: dataset.py:9 rows = [Question.model_validate_json(line) for line in path.read_text().splitlines() if line.strip()] → schemas.py:31-38 (Question) (typed schema method)
- store.py#L31-L35 → config.py#L8-L17: store.py:31 def __init__(self, config: Config, embedding=None, client=None): → config.py:8-17 (Config) (type reference)
- api.py#L12-L51 → schemas.py#L8-L9: api.py:41 def ask(body: Ask): → schemas.py:8-9 (Ask) (route request type)
- api.py#L12-L51 → schemas.py#L18-L23: api.py:40 @app.post("/ask",response_model=Answer) → schemas.py:18-23 (Answer) (route response type)
- ui.py#L7-L24 → api.py#L12-L51: ui.py:15 response=httpx.post(os.getenv("API_URL","http://localhost:8000")+"/ask",json={"question":question},timeout=120) → api.py:12-51 (create_app) (HTTP endpoint contract)
- docker-compose.yml#L8-L27 → api.py#L12-L51: docker-compose.yml:23 test: ["CMD","python","-c","import urllib.request; urllib.request.urlopen('http://localhost:8000/health',timeout=5)"] → api.py:12-51 (create_app) (HTTP health endpoint contract)
- tests/test_core.py#L43-L49 → schemas.py#L5-L5: tests/test_core.py:49 assert render(bad,evidence)==(REFUSAL,[]) → schemas.py:5-5 (REFUSAL) (constant reference)
- tests/test_rerank.py#L9-L20 → retrieve.py#L25-L25: tests/test_rerank.py:11 r=Retriever.__new__(Retriever) → retrieve.py:25-25 (Retriever) (test class reference)
- retrieve.py#L26-L32 → retrieve.py#L12-L13: retrieve.py:29 self.hybrid = QueryFusionRetriever([ThreadedRetriever(self.dense), ThreadedRetriever(self.sparse)], llm=MockLLM(), → retrieve.py:12-13 (ThreadedRetriever) (constructor type reference)

## Structural/procedural prerequisites

- pyproject.toml#L1-L20 before config.py#L1-L5: Declare dependencies before imports.
- config.py#L1-L5 before config.py#L8-L17: Introduce imports before module definitions.
- config.py#L1-L5 before config.py#L19-L30: Introduce imports before module definitions.
- config.py#L8-L17 before config.py#L19-L30: Enclosing class precedes its methods.
- pyproject.toml#L1-L20 before schemas.py#L1-L3: Declare dependencies before imports.
- schemas.py#L1-L3 before schemas.py#L5-L5: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L8-L9: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L12-L15: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L18-L23: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L26-L28: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L31-L38: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L41-L43: Introduce imports before module definitions.
- schemas.py#L1-L3 before schemas.py#L46-L48: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before dataset.py#L1-L5: Declare dependencies before imports.
- dataset.py#L1-L5 before dataset.py#L8-L19: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before download.py#L1-L7: Declare dependencies before imports.
- download.py#L1-L7 before download.py#L10-L30: Introduce imports before module definitions.
- download.py#L1-L7 before download.py#L33-L34: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before ingest.py#L1-L8: Declare dependencies before imports.
- ingest.py#L1-L8 before ingest.py#L11-L17: Introduce imports before module definitions.
- ingest.py#L1-L8 before ingest.py#L20-L34: Introduce imports before module definitions.
- ingest.py#L1-L8 before ingest.py#L37-L45: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before store.py#L1-L12: Declare dependencies before imports.
- store.py#L1-L12 before store.py#L15-L21: Introduce imports before module definitions.
- store.py#L1-L12 before store.py#L24-L27: Introduce imports before module definitions.
- store.py#L1-L12 before store.py#L30-L30: Introduce imports before module definitions.
- store.py#L1-L12 before store.py#L31-L35: Introduce imports before module definitions.
- store.py#L30-L30 before store.py#L31-L35: Enclosing class precedes its methods.
- store.py#L1-L12 before store.py#L37-L70: Introduce imports before module definitions.
- store.py#L30-L30 before store.py#L37-L70: Enclosing class precedes its methods.
- store.py#L31-L35 before store.py#L37-L70: Introduce initialization before instance consumers.
- pyproject.toml#L1-L20 before retrieve.py#L1-L9: Declare dependencies before imports.
- retrieve.py#L1-L9 before retrieve.py#L12-L13: Introduce imports before module definitions.
- retrieve.py#L1-L9 before retrieve.py#L14-L16: Introduce imports before module definitions.
- retrieve.py#L12-L13 before retrieve.py#L14-L16: Enclosing class precedes its methods.
- retrieve.py#L1-L9 before retrieve.py#L18-L19: Introduce imports before module definitions.
- retrieve.py#L12-L13 before retrieve.py#L18-L19: Enclosing class precedes its methods.
- retrieve.py#L14-L16 before retrieve.py#L18-L19: Introduce initialization before instance consumers.
- retrieve.py#L1-L9 before retrieve.py#L21-L22: Introduce imports before module definitions.
- retrieve.py#L12-L13 before retrieve.py#L21-L22: Enclosing class precedes its methods.
- retrieve.py#L14-L16 before retrieve.py#L21-L22: Introduce initialization before instance consumers.
- retrieve.py#L1-L9 before retrieve.py#L25-L25: Introduce imports before module definitions.
- retrieve.py#L1-L9 before retrieve.py#L26-L32: Introduce imports before module definitions.
- retrieve.py#L25-L25 before retrieve.py#L26-L32: Enclosing class precedes its methods.
- retrieve.py#L1-L9 before retrieve.py#L34-L51: Introduce imports before module definitions.
- retrieve.py#L25-L25 before retrieve.py#L34-L51: Enclosing class precedes its methods.
- retrieve.py#L26-L32 before retrieve.py#L34-L51: Introduce initialization before instance consumers.
- pyproject.toml#L1-L20 before experiments.py#L1-L9: Declare dependencies before imports.
- experiments.py#L1-L9 before experiments.py#L12-L15: Introduce imports before module definitions.
- experiments.py#L1-L9 before experiments.py#L18-L27: Introduce imports before module definitions.
- experiments.py#L1-L9 before experiments.py#L30-L67: Introduce imports before module definitions.
- experiments.py#L1-L9 before experiments.py#L70-L71: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before answer.py#L1-L7: Declare dependencies before imports.
- answer.py#L1-L7 before answer.py#L10-L11: Introduce imports before module definitions.
- answer.py#L1-L7 before answer.py#L14-L18: Introduce imports before module definitions.
- answer.py#L1-L7 before answer.py#L21-L39: Introduce imports before module definitions.
- answer.py#L1-L7 before answer.py#L42-L42: Introduce imports before module definitions.
- answer.py#L1-L7 before answer.py#L43-L45: Introduce imports before module definitions.
- answer.py#L42-L42 before answer.py#L43-L45: Enclosing class precedes its methods.
- answer.py#L1-L7 before answer.py#L47-L56: Introduce imports before module definitions.
- answer.py#L42-L42 before answer.py#L47-L56: Enclosing class precedes its methods.
- answer.py#L43-L45 before answer.py#L47-L56: Introduce initialization before instance consumers.
- answer.py#L1-L7 before answer.py#L59-L59: Introduce imports before module definitions.
- answer.py#L1-L7 before answer.py#L60-L61: Introduce imports before module definitions.
- answer.py#L59-L59 before answer.py#L60-L61: Enclosing class precedes its methods.
- answer.py#L1-L7 before answer.py#L63-L83: Introduce imports before module definitions.
- answer.py#L59-L59 before answer.py#L63-L83: Enclosing class precedes its methods.
- answer.py#L60-L61 before answer.py#L63-L83: Introduce initialization before instance consumers.
- pyproject.toml#L1-L20 before api.py#L1-L9: Declare dependencies before imports.
- api.py#L1-L9 before api.py#L12-L51: Introduce imports before module definitions.
- api.py#L1-L9 before api.py#L54-L54: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before ui.py#L1-L4: Declare dependencies before imports.
- ui.py#L1-L4 before ui.py#L7-L24: Introduce imports before module definitions.
- ui.py#L1-L4 before ui.py#L27-L28: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before baseline_run.py#L1-L7: Declare dependencies before imports.
- baseline_run.py#L1-L7 before baseline_run.py#L10-L25: Introduce imports before module definitions.
- baseline_run.py#L1-L7 before baseline_run.py#L28-L29: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before evaluate.py#L1-L10: Declare dependencies before imports.
- evaluate.py#L1-L10 before evaluate.py#L13-L23: Introduce imports before module definitions.
- evaluate.py#L1-L10 before evaluate.py#L26-L64: Introduce imports before module definitions.
- evaluate.py#L1-L10 before evaluate.py#L67-L68: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before summarize.py#L1-L7: Declare dependencies before imports.
- summarize.py#L1-L7 before summarize.py#L10-L12: Introduce imports before module definitions.
- summarize.py#L1-L7 before summarize.py#L15-L17: Introduce imports before module definitions.
- summarize.py#L1-L7 before summarize.py#L20-L36: Introduce imports before module definitions.
- summarize.py#L1-L7 before summarize.py#L39-L51: Introduce imports before module definitions.
- summarize.py#L1-L7 before summarize.py#L54-L55: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before tests/test_core.py#L1-L13: Declare dependencies before imports.
- tests/test_core.py#L1-L13 before tests/test_core.py#L16-L18: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L21-L35: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L38-L40: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L43-L49: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L52-L59: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L62-L64: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L67-L74: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L77-L80: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L83-L86: Introduce imports before module definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L88-L110: Introduce imports before module definitions.
- pyproject.toml#L1-L20 before tests/test_rerank.py#L1-L6: Declare dependencies before imports.
- tests/test_rerank.py#L1-L6 before tests/test_rerank.py#L9-L20: Introduce imports before module definitions.
- tests/test_rerank.py#L1-L6 before tests/test_rerank.py#L23-L30: Introduce imports before module definitions.
- data/sources.json#L1-L17 before download.py#L10-L30: Downloader consumes the source manifest.
- evals/qa.jsonl#L1-L20 before dataset.py#L8-L19: Author benchmark records before validating them.
- evals/qa.jsonl#L21-L25 before dataset.py#L8-L19: Author benchmark records before validating them.
- evals/qa.jsonl#L26-L30 before dataset.py#L8-L19: Author benchmark records before validating them.
- download.py#L33-L34 before ingest.py#L20-L34: Downloaded PDFs precede extraction.
- ingest.py#L20-L34 before ingest.py#L37-L45: Page extraction precedes chunking.
- ingest.py#L37-L45 before store.py#L37-L70: Chunk creation precedes index construction.
- store.py#L37-L70 before retrieve.py#L26-L32: Index and shared nodes precede retriever setup.
- retrieve.py#L34-L51 before experiments.py#L30-L67: Implement retrieval before measuring it.
- experiments.py#L18-L27 before answer.py#L63-L83: Threshold calibration precedes applying it.
- experiments.py#L30-L67 before api.py#L12-L51: Build and calibrate before serving.
- answer.py#L63-L83 before api.py#L12-L51: Answer engine precedes HTTP adapter.
- api.py#L12-L51 before ui.py#L7-L24: API precedes HTTP consumer.
- baseline_run.py#L10-L25 before evaluate.py#L26-L64: Teach baseline execution before comparative evaluation.
- evaluate.py#L26-L64 before summarize.py#L39-L51: Measured artifacts precede aggregation.
- .env.example#L1-L6 before config.py#L19-L30: Document configuration before the consumer.
- .env.example#L7-L10 before store.py#L31-L35: Document configuration before the consumer.
- .env.example#L11-L12 before answer.py#L63-L83: Document configuration before the consumer.
- .env.example#L13-L15 before answer.py#L14-L18: Document configuration before the consumer.
- pyproject.toml#L21-L23 before tests/test_core.py#L1-L13: Declare test dependencies before test code.
- tests/test_core.py#L1-L13 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L16-L18: Declare test dependencies before test code.
- tests/test_core.py#L16-L18 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L21-L35: Declare test dependencies before test code.
- tests/test_core.py#L21-L35 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L38-L40: Declare test dependencies before test code.
- tests/test_core.py#L38-L40 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L43-L49: Declare test dependencies before test code.
- tests/test_core.py#L43-L49 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L52-L59: Declare test dependencies before test code.
- tests/test_core.py#L52-L59 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L62-L64: Declare test dependencies before test code.
- tests/test_core.py#L62-L64 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L67-L74: Declare test dependencies before test code.
- tests/test_core.py#L67-L74 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L77-L80: Declare test dependencies before test code.
- tests/test_core.py#L77-L80 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L83-L86: Declare test dependencies before test code.
- tests/test_core.py#L83-L86 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_core.py#L88-L110: Declare test dependencies before test code.
- tests/test_core.py#L88-L110 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_rerank.py#L1-L6: Declare test dependencies before test code.
- tests/test_rerank.py#L1-L6 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_rerank.py#L9-L20: Declare test dependencies before test code.
- tests/test_rerank.py#L9-L20 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- pyproject.toml#L21-L23 before tests/test_rerank.py#L23-L30: Declare test dependencies before test code.
- tests/test_rerank.py#L23-L30 before Dockerfile#L7-L9: Teach tests before packaging for deployment.
- .dockerignore#L1-L9 before Dockerfile#L1-L6: Exclude local secrets before image build.
- pyproject.toml#L1-L20 before Dockerfile#L1-L6: Image consumes dependency configuration.
- Dockerfile#L7-L9 before docker-compose.yml#L8-L27: Compose builds the API image.
- docker-compose.yml#L1-L7 before docker-compose.yml#L8-L27: API depends on Qdrant.
- docker-compose.yml#L8-L27 before docker-compose.yml#L28-L37: UI depends on API health.
- docker-compose.yml#L38-L40 before docker-compose.yml#L1-L7: Define the data volume before its consumer.
- docker-compose.yml#L38-L40 before docker-compose.yml#L8-L27: Define model cache before its consumer.
- retrieve.py#L21-L22 before retrieve.py#L26-L32: The fusion async path calls the implemented adapter; introduce the callback before its registration.
- retrieve.py#L18-L19 before retrieve.py#L26-L32: Teach the synchronous adapter contract before registering the adapter in fusion.
- docker-compose.yml#L1-L7 before store.py#L37-L70: Documented local Docker workflow: start the Qdrant service before index creation/reload; external Qdrant is an alternative.
- docker-compose.yml#L1-L7 before experiments.py#L30-L67: Documented local bootstrap: running the index-build experiment needs an available Qdrant service.
- download.py#L33-L34 before baseline_run.py#L10-L25: The five-question original baseline reads the downloaded AI RMF PDF.
- baseline_run.py#L28-L29 before ingest.py#L20-L34: Day 02 establishes the unchanged baseline before building enhanced ingestion; pedagogical prerequisite.
- experiments.py#L70-L71 before answer.py#L63-L83: The compare command produces the threshold and winning size used for calibrated refusal.
- experiments.py#L70-L71 before evaluate.py#L26-L64: Run the build and compare commands before evaluation consumes selected indexes and threshold.
- download.py#L33-L34 before experiments.py#L30-L67: The experiment validates gold pages and builds indexes from downloaded PDFs.
- download.py#L33-L34 before evaluate.py#L26-L64: Evaluation validates the gold pages against the local corpus.
- evaluate.py#L67-L68 before summarize.py#L39-L51: The evaluation command produces runs.json consumed by summary command.
- pyproject.toml#L21-L23 before evaluate.py#L13-L23: Install evaluation dependencies before using RAGAS and its judge integration.
- pyproject.toml#L24-L25 before Dockerfile#L1-L6: UV sync consumes the project-level uv configuration.
- .env.example#L7-L10 before config.py#L19-L30: Configuration loader consumes Qdrant URL, index and chunk settings.
- .env.example#L11-L12 before config.py#L19-L30: Configuration loader reads the threshold.
- .env.example#L1-L6 before evaluate.py#L13-L23: Judge and judge-embedding settings are consumed in RAGAS setup.
- .env.example#L13-L15 before ui.py#L7-L24: UI reads the API_URL environment configuration.
- .env.example#L11-L12 before api.py#L12-L51: The API refuses startup unless a calibrated threshold is configured.
- api.py#L54-L54 before ui.py#L27-L28: A running ASGI endpoint is needed before the Streamlit client calls it.
- baseline_run.py#L28-L29 before evaluate.py#L26-L64: Complete original baseline run instructions before comparison with enhanced configurations.
