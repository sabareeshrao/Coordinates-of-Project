# Self-Correcting RAG — Project 3 / 20 · V3 independent audit

[Pinned source](https://github.com/sabareeshrao/Coordinates-of-Project/tree/affb2222de179b43e995ec37c8db7eae344217c6/self-correcting-rag/project) · [History audit](history-audit.md) · [Implementation audit](implementation-audit.md)

- 27 application files; 23 indexed; four documentation exclusions. Repository-level CI outside the application directory. No keys, PDF binaries, generated indexes or model weights.
- 21 educational domains, 143 coordinates, 166 events, 1125/1125 nonblank lines covered. Conservative lexical top-level/class-method extraction; nested callbacks remain inside enclosing blocks. Exact blob verifier included.
- V2 259 source relationships and 287 procedural/structural constraints; V3 277 and 319. Among old coordinates, 263 references and 299 constraints comparable: 0 static and 0 procedural violations in old replay; V3 zero mapped violations. 22 file switches; 22 is the theoretical minimum. Runtime corrective cycles are not construction constraints. No exhaustive dynamic or library dependency resolution claimed.
- All 140 old coordinate IDs mapped by qualified name and file; 328 saved V1/V2 prefixes checked. Maximum additional revealed events 3. Actual application revision changed; not exact authoring chronology.
- V2 CI: 16 tests, Chrome smoke and Pages deployment passed. V3 adds three regression tests for failure accounting and production-style batch evaluation; verify latest CI separately.
- Live Ollama/API, network-blocked execution, corpus indexing, lockfile and benchmarks remain pending. No fabricated measured results. Human labels not provided.

## Functional domains

| Domain | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 10 | 4 | 4 | Declare the environment, package settings and application defaults. |
| Privacy controls | 12 | 2 | 5 | Keep local endpoints, tracing and web consent under explicit control. |
| Model integration | 6 | 1 | 1 | Select a local or API model, validate structured responses and count calls. |
| Evaluation data | 6 | 3 | 4 | Define corpus sources and evaluation question records. |
| Data contracts | 4 | 1 | 1 | Define evidence, state and structured response types. |
| Document ingestion | 7 | 2 | 3 | Download public PDFs and extract page-preserving chunks. |
| Local vector storage | 9 | 1 | 6 | Cache embeddings by corpus and model identity; retrieve ranked chunks. |
| Adaptive routing | 6 | 0 | 4 | Choose documents, permitted web search or a limited direct response. |
| Relevance grading | 5 | 0 | 4 | Judge all retrieved chunks in one structured response. |
| Query correction | 4 | 0 | 3 | Rewrite insufficient retrieval or unhelpful answers within explicit limits. |
| Web fallback | 4 | 1 | 3 | Permit only consented, filtered external search and tag evidence. |
| Grounded answers | 6 | 1 | 4 | Generate structured claims and render known citations. |
| Grounding verification | 3 | 0 | 3 | Check claims against cited evidence and reject unsupported drafts. |
| Answer verification | 3 | 0 | 3 | Check completeness and usefulness against the original question. |
| Loop safeguards | 13 | 0 | 5 | Enforce bounded correction and safe refusal. |
| Graph orchestration | 5 | 1 | 1 | Register model and code nodes and their conditional transitions. |
| Execution tracing | 6 | 1 | 3 | Stream node progress and return terminal results and measured usage. |
| User interface | 3 | 1 | 1 | Display results, evidence, consent and execution traces. |
| Baseline comparison | 4 | 1 | 2 | Run the unchanged Day 02 application in its isolated environment. |
| Evaluation and metrics | 16 | 1 | 5 | Compare systems, review grader labels and aggregate real measurements. |
| Automated tests | 11 | 2 | 2 | Provide credential-free fixtures and verify combined behavior. |

## Exact ranges

| File | Lines | Block | Domain |
|---|---|---|---|
| .gitignore | 1–9 | exclusions | Project setup |
| pyproject.toml | 1–17 | project | Project setup |
| pyproject.toml | 18–19 | dependency-groups | Project setup |
| pyproject.toml | 20–21 | tool.uv | Project setup |
| pyproject.toml | 22–24 | tool.pytest.ini_options | Project setup |
| .env.example | 1–5 | local model and backend | Project setup |
| .env.example | 6–9 | consent and provider settings | Privacy controls |
| .env.example | 10–12 | corpus settings | Project setup |
| .env.example | 13–15 | pricing settings | Evaluation and metrics |
| .streamlit/config.toml | 1–2 | browser | Privacy controls |
| .streamlit/config.toml | 3–4 | server | Privacy controls |
| data/sources.json | 1–17 | corpus manifest | Evaluation data |
| evals/qa.jsonl | 1–20 | direct questions | Evaluation data |
| evals/qa.jsonl | 21–25 | multi-passage questions | Evaluation data |
| evals/qa.jsonl | 26–30 | unanswerable questions | Evaluation data |
| evals/router_cases.jsonl | 1–10 | router cases | Evaluation data |
| config.py | 1–6 | imports | Project setup |
| config.py | 8–8 | TOP_K | Local vector storage |
| config.py | 9–9 | MIN_RELEVANT | Relevance grading |
| config.py | 10–10 | MAX_RETRIEVAL_REWRITES | Loop safeguards |
| config.py | 11–11 | MAX_ANSWER_REWRITES | Loop safeguards |
| config.py | 12–12 | MAX_REGENERATIONS | Loop safeguards |
| config.py | 13–13 | MAX_WEB_SEARCHES | Loop safeguards |
| config.py | 14–14 | MAX_MODEL_CALLS | Loop safeguards |
| config.py | 15–15 | RECURSION_LIMIT | Loop safeguards |
| config.py | 18–24 | local_endpoint | Privacy controls |
| config.py | 27–37 | Config | Project setup |
| config.py | 39–46 | Config.__post_init__ | Privacy controls |
| config.py | 48–50 | Config.private | Privacy controls |
| config.py | 52–62 | Config.load | Project setup |
| privacy.py | 1–5 | imports | Privacy controls |
| privacy.py | 8–13 | disable_tracing | Privacy controls |
| privacy.py | 16–20 | redact_query | Privacy controls |
| privacy.py | 23–30 | approved_query | Privacy controls |
| schemas.py | 1–3 | imports | Data contracts |
| schemas.py | 5–5 | REFUSAL | Loop safeguards |
| schemas.py | 8–9 | RouteQuery | Adaptive routing |
| schemas.py | 12–14 | GradeDoc | Relevance grading |
| schemas.py | 17–18 | GradeBatch | Relevance grading |
| schemas.py | 21–22 | RewriteQuery | Query correction |
| schemas.py | 25–27 | Claim | Grounded answers |
| schemas.py | 30–32 | Draft | Grounded answers |
| schemas.py | 35–37 | GradeHallucination | Grounding verification |
| schemas.py | 40–42 | GradeAnswer | Answer verification |
| schemas.py | 45–47 | Accuracy | Evaluation and metrics |
| schemas.py | 50–57 | Evidence | Data contracts |
| schemas.py | 60–84 | State | Data contracts |
| schemas.py | 87–96 | Result | Data contracts |
| models.py | 1–8 | imports | Model integration |
| models.py | 11–12 | BudgetExceeded | Loop safeguards |
| models.py | 15–20 | get_llm | Model integration |
| models.py | 23–26 | get_embeddings | Model integration |
| models.py | 29–29 | Models | Model integration |
| models.py | 30–39 | Models.__init__ | Model integration |
| models.py | 41–66 | Models.structured | Model integration |
| models.py | 68–77 | Models.metrics | Evaluation and metrics |
| download.py | 1–7 | imports | Document ingestion |
| download.py | 10–30 | download | Document ingestion |
| download.py | 33–34 | execution guard | Document ingestion |
| ingest.py | 1–7 | imports | Document ingestion |
| ingest.py | 10–16 | strip_repeated_edges | Document ingestion |
| ingest.py | 19–23 | corpus_identity | Local vector storage |
| ingest.py | 26–42 | load_chunks | Document ingestion |
| vectorstore.py | 1–7 | imports | Local vector storage |
| vectorstore.py | 10–23 | model_digest | Local vector storage |
| vectorstore.py | 26–50 | open_index | Local vector storage |
| vectorstore.py | 53–63 | retrieve | Local vector storage |
| web_search.py | 1–4 | imports | Web fallback |
| web_search.py | 7–21 | search_web | Web fallback |
| citations.py | 1–3 | imports | Grounded answers |
| citations.py | 6–20 | render | Grounded answers |
| graph.py | 1–5 | imports | Graph orchestration |
| graph.py | 7–7 | DIRECT | Adaptive routing |
| graph.py | 10–11 | event | Execution tracing |
| graph.py | 14–15 | next_node | Graph orchestration |
| graph.py | 18–18 | Nodes | Graph orchestration |
| graph.py | 19–20 | Nodes.__init__ | Graph orchestration |
| graph.py | 22–29 | Nodes.router | Adaptive routing |
| graph.py | 31–33 | Nodes.retrieval | Local vector storage |
| graph.py | 35–54 | Nodes.grade | Relevance grading |
| graph.py | 56–69 | Nodes.rewrite | Query correction |
| graph.py | 71–79 | Nodes.web_search | Web fallback |
| graph.py | 81–89 | Nodes.generate | Grounded answers |
| graph.py | 91–95 | Nodes.reject | Loop safeguards |
| graph.py | 97–102 | Nodes.ground | Grounding verification |
| graph.py | 104–111 | Nodes.useful | Answer verification |
| graph.py | 113–114 | Nodes.direct | Adaptive routing |
| graph.py | 116–117 | Nodes.refuse | Loop safeguards |
| graph.py | 120–136 | build_graph | Graph orchestration |
| run.py | 1–11 | imports | Execution tracing |
| run.py | 14–57 | execute | Execution tracing |
| run.py | 60–75 | main | Execution tracing |
| run.py | 78–79 | execution guard | Execution tracing |
| app.py | 1–7 | imports | User interface |
| app.py | 10–12 | cached_index | Local vector storage |
| app.py | 15–45 | main | User interface |
| app.py | 48–49 | execution guard | User interface |
| evals/baseline_adapter.py | 1–4 | imports | Baseline comparison |
| evals/baseline_adapter.py | 7–34 | main | Baseline comparison |
| evals/baseline_adapter.py | 37–38 | execution guard | Baseline comparison |
| evaluation.py | 1–14 | imports | Evaluation and metrics |
| evaluation.py | 17–21 | read_questions | Evaluation data |
| evaluation.py | 24–27 | save | Evaluation and metrics |
| evaluation.py | 30–42 | baseline | Baseline comparison |
| evaluation.py | 45–47 | mean_known | Evaluation and metrics |
| evaluation.py | 50–52 | percentile | Evaluation and metrics |
| evaluation.py | 55–73 | summarize | Evaluation and metrics |
| evaluation.py | 76–86 | grader_metrics | Evaluation and metrics |
| evaluation.py | 89–99 | prepare_pairs | Evaluation and metrics |
| evaluation.py | 102–120 | evaluate_pairs | Evaluation and metrics |
| evaluation.py | 123–130 | evaluate_router | Adaptive routing |
| evaluation.py | 133–204 | main | Evaluation and metrics |
| evaluation.py | 207–208 | execution guard | Evaluation and metrics |
| tests/test_core.py | 1–13 | imports | Automated tests |
| tests/test_core.py | 16–17 | evidence | Automated tests |
| tests/test_core.py | 20–20 | FakeModels | Automated tests |
| tests/test_core.py | 21–26 | FakeModels.__init__ | Automated tests |
| tests/test_core.py | 28–44 | FakeModels.structured | Automated tests |
| tests/test_core.py | 46–47 | FakeModels.metrics | Automated tests |
| tests/test_core.py | 50–51 | ask | Automated tests |
| tests/test_core.py | 54–57 | test_success_and_trace | Execution tracing |
| tests/test_core.py | 60–63 | test_corrective_retrieval | Query correction |
| tests/test_core.py | 66–68 | test_weak_retrieval_refusal | Loop safeguards |
| tests/test_core.py | 71–74 | test_grounding_cap | Grounding verification |
| tests/test_core.py | 77–79 | test_usefulness_cap | Answer verification |
| tests/test_core.py | 82–86 | test_route_fallback_and_direct_guard | Adaptive routing |
| tests/test_core.py | 89–94 | test_web_permission_and_fallback | Web fallback |
| tests/test_core.py | 97–106 | test_privacy_policy | Privacy controls |
| tests/test_core.py | 109–111 | test_bad_citation | Grounded answers |
| tests/test_core.py | 114–125 | test_model_budget_and_parse_retry | Loop safeguards |
| tests/test_core.py | 128–140 | test_ingestion | Document ingestion |
| tests/test_core.py | 143–148 | test_evaluation | Evaluation and metrics |
| tests/test_core.py | 151–157 | test_invalid_grade_ids_fail_closed | Relevance grading |
| tests/test_core.py | 160–167 | test_unchanged_query_ends | Query correction |
| tests/test_core.py | 170–173 | test_web_consent_required_even_when_enabled | Privacy controls |
| tests/test_core.py | 176–184 | test_runtime_failure_not_scored_as_correct_refusal | Evaluation and metrics |
| tests/test_core.py | 187–196 | test_failed_structured_output_not_scored_as_refusal | Loop safeguards |
| tests/test_core.py | 199–213 | test_grader_evaluation_uses_full_batch | Evaluation and metrics |
| tests/test_index.py | 1–5 | imports | Automated tests |
| tests/test_index.py | 8–8 | FakeEmbedding | Automated tests |
| tests/test_index.py | 9–10 | FakeEmbedding.embed_documents | Automated tests |
| tests/test_index.py | 11–12 | FakeEmbedding.embed_query | Automated tests |
| tests/test_index.py | 15–26 | test_cache | Local vector storage |

## Pinned source inventory

| File | Primary domain | Layer | Blob |
|---|---|---|---|
| .gitignore | Project setup | Configuration | 71a581c61443cdb4e2e2fa183f971d88e4296a74 |
| pyproject.toml | Project setup | Configuration | 6ad5a10076caaba25452f2ca4621cb69d98614ed |
| .env.example | Project setup | Configuration | f91e5fb7b9f229f1d39dde7d68dc413203541902 |
| .streamlit/config.toml | Privacy controls | Configuration | 4b2731ab8195b2185ca18eb08c3cac0c9c1e421b |
| data/sources.json | Evaluation data | Data | 0b3629c19014779f4aa2aa4d0a0c6984e8f4fff8 |
| evals/qa.jsonl | Evaluation data | Data | f6f7c150a5d220821bb0028ad379ae614de03965 |
| evals/router_cases.jsonl | Evaluation data | Data | 546627ff2ae8543eeae06d9453814dd1e2534939 |
| config.py | Project setup | Configuration | c0c8f5663906c0d16aeaa31dbd5b1f6c067fe563 |
| privacy.py | Privacy controls | Research logic | 87bd76fca7ec51d5581287b3a25115f48e7524cd |
| schemas.py | Data contracts | Contracts | d7389005f8b02c97e132a41bf23ce3a2368fad5f |
| models.py | Model integration | Providers | 2857c9784e0c3562b0b1e330c58c90f27800d29c |
| download.py | Document ingestion | Ingestion | 245a7f5b6f7a76fe81dc63e73c5549d9f8487ae1 |
| ingest.py | Document ingestion | Ingestion | 5af636a826d865564ef5e2bdedab662497855d01 |
| vectorstore.py | Local vector storage | Storage | 874d4540bf010c64e1ef28ea735334453adba1e8 |
| web_search.py | Web fallback | Providers | a8ae3ade5003e7741dd9ca6a64e7e207e37aae02 |
| citations.py | Grounded answers | Research logic | 4661504e149eaabcf90352f29767f2c0fc2de79c |
| graph.py | Graph orchestration | Workflow | 934cea61388e589d5f7ccd6bded91f72eb77ba4c |
| run.py | Execution tracing | Runtime | 254b0d0c69dfe91c4a19a6af4fc0c2a504e95af2 |
| app.py | User interface | Interface | cdec198c8025b126c7b9a8a454e183c232acf8a6 |
| evals/baseline_adapter.py | Baseline comparison | Evaluation | fc5dd887c42c652f3f69185ff487ef16e39b993f |
| evaluation.py | Evaluation and metrics | Evaluation | 3219de5493c2ae64f5bf124769aa5d84d80fe7b4 |
| tests/test_core.py | Automated tests | Testing | 861309faa5c3c151098ae98f72f959d4baffc295 |
| tests/test_index.py | Automated tests | Testing | 2d53e6817ed8b0509ffdea9ab9ceee07da171a0d |

## Replay phases

- 01 · Project foundations: 11 coordinates
- 02 · Corpus and evaluation data: 5 coordinates
- 03 · Runtime policy and settings: 18 coordinates
- 04 · Typed contracts: 14 coordinates
- 05 · Model adapters and usage: 8 coordinates
- 06 · Corpus acquisition and ingestion: 7 coordinates
- 07 · Local vector cache and retrieval: 4 coordinates
- 08 · Web policy and citations: 4 coordinates
- 09 · Corrective agent workflow: 18 coordinates
- 10 · Runtime and tracing: 4 coordinates
- 11 · Streamlit interface: 4 coordinates
- 12 · Baseline comparison: 3 coordinates
- 13 · Evaluation and metrics: 13 coordinates
- 14 · Offline verification: 30 coordinates

## Replay events

| Step | Event |
|---:|---|
| 1 | file:.gitignore |
| 2 | .gitignore#L1-L9 |
| 3 | file:pyproject.toml |
| 4 | pyproject.toml#L1-L17 |
| 5 | pyproject.toml#L18-L19 |
| 6 | pyproject.toml#L20-L21 |
| 7 | pyproject.toml#L22-L24 |
| 8 | file:.env.example |
| 9 | .env.example#L1-L5 |
| 10 | .env.example#L6-L9 |
| 11 | .env.example#L10-L12 |
| 12 | .env.example#L13-L15 |
| 13 | file:.streamlit/config.toml |
| 14 | .streamlit/config.toml#L1-L2 |
| 15 | .streamlit/config.toml#L3-L4 |
| 16 | file:data/sources.json |
| 17 | data/sources.json#L1-L17 |
| 18 | file:evals/qa.jsonl |
| 19 | evals/qa.jsonl#L1-L20 |
| 20 | evals/qa.jsonl#L21-L25 |
| 21 | evals/qa.jsonl#L26-L30 |
| 22 | file:evals/router_cases.jsonl |
| 23 | evals/router_cases.jsonl#L1-L10 |
| 24 | file:config.py |
| 25 | config.py#L1-L6 |
| 26 | config.py#L8-L8 |
| 27 | config.py#L9-L9 |
| 28 | config.py#L10-L10 |
| 29 | config.py#L11-L11 |
| 30 | config.py#L12-L12 |
| 31 | config.py#L13-L13 |
| 32 | config.py#L14-L14 |
| 33 | config.py#L15-L15 |
| 34 | config.py#L18-L24 |
| 35 | config.py#L27-L37 |
| 36 | config.py#L39-L46 |
| 37 | config.py#L48-L50 |
| 38 | config.py#L52-L62 |
| 39 | file:privacy.py |
| 40 | privacy.py#L1-L5 |
| 41 | privacy.py#L8-L13 |
| 42 | privacy.py#L16-L20 |
| 43 | privacy.py#L23-L30 |
| 44 | file:schemas.py |
| 45 | schemas.py#L1-L3 |
| 46 | schemas.py#L5-L5 |
| 47 | schemas.py#L8-L9 |
| 48 | schemas.py#L12-L14 |
| 49 | schemas.py#L17-L18 |
| 50 | schemas.py#L21-L22 |
| 51 | schemas.py#L25-L27 |
| 52 | schemas.py#L30-L32 |
| 53 | schemas.py#L35-L37 |
| 54 | schemas.py#L40-L42 |
| 55 | schemas.py#L45-L47 |
| 56 | schemas.py#L50-L57 |
| 57 | schemas.py#L60-L84 |
| 58 | schemas.py#L87-L96 |
| 59 | file:models.py |
| 60 | models.py#L1-L8 |
| 61 | models.py#L11-L12 |
| 62 | models.py#L15-L20 |
| 63 | models.py#L23-L26 |
| 64 | models.py#L29-L29 |
| 65 | models.py#L30-L39 |
| 66 | models.py#L41-L66 |
| 67 | models.py#L68-L77 |
| 68 | file:download.py |
| 69 | download.py#L1-L7 |
| 70 | download.py#L10-L30 |
| 71 | download.py#L33-L34 |
| 72 | file:ingest.py |
| 73 | ingest.py#L1-L7 |
| 74 | ingest.py#L10-L16 |
| 75 | ingest.py#L19-L23 |
| 76 | ingest.py#L26-L42 |
| 77 | file:vectorstore.py |
| 78 | vectorstore.py#L1-L7 |
| 79 | vectorstore.py#L10-L23 |
| 80 | vectorstore.py#L26-L50 |
| 81 | vectorstore.py#L53-L63 |
| 82 | file:web_search.py |
| 83 | web_search.py#L1-L4 |
| 84 | web_search.py#L7-L21 |
| 85 | file:citations.py |
| 86 | citations.py#L1-L3 |
| 87 | citations.py#L6-L20 |
| 88 | file:graph.py |
| 89 | graph.py#L1-L5 |
| 90 | graph.py#L7-L7 |
| 91 | graph.py#L10-L11 |
| 92 | graph.py#L14-L15 |
| 93 | graph.py#L18-L18 |
| 94 | graph.py#L19-L20 |
| 95 | graph.py#L22-L29 |
| 96 | graph.py#L31-L33 |
| 97 | graph.py#L35-L54 |
| 98 | graph.py#L56-L69 |
| 99 | graph.py#L71-L79 |
| 100 | graph.py#L91-L95 |
| 101 | graph.py#L81-L89 |
| 102 | graph.py#L97-L102 |
| 103 | graph.py#L104-L111 |
| 104 | graph.py#L113-L114 |
| 105 | graph.py#L116-L117 |
| 106 | graph.py#L120-L136 |
| 107 | file:run.py |
| 108 | run.py#L1-L11 |
| 109 | run.py#L14-L57 |
| 110 | run.py#L60-L75 |
| 111 | run.py#L78-L79 |
| 112 | file:app.py |
| 113 | app.py#L1-L7 |
| 114 | app.py#L10-L12 |
| 115 | app.py#L15-L45 |
| 116 | app.py#L48-L49 |
| 117 | file:evals/baseline_adapter.py |
| 118 | evals/baseline_adapter.py#L1-L4 |
| 119 | evals/baseline_adapter.py#L7-L34 |
| 120 | evals/baseline_adapter.py#L37-L38 |
| 121 | file:evaluation.py |
| 122 | evaluation.py#L1-L14 |
| 123 | evaluation.py#L17-L21 |
| 124 | evaluation.py#L24-L27 |
| 125 | evaluation.py#L30-L42 |
| 126 | evaluation.py#L45-L47 |
| 127 | evaluation.py#L50-L52 |
| 128 | evaluation.py#L55-L73 |
| 129 | evaluation.py#L76-L86 |
| 130 | evaluation.py#L89-L99 |
| 131 | evaluation.py#L102-L120 |
| 132 | evaluation.py#L123-L130 |
| 133 | evaluation.py#L133-L204 |
| 134 | evaluation.py#L207-L208 |
| 135 | file:tests/test_core.py |
| 136 | tests/test_core.py#L1-L13 |
| 137 | tests/test_core.py#L16-L17 |
| 138 | tests/test_core.py#L20-L20 |
| 139 | tests/test_core.py#L21-L26 |
| 140 | tests/test_core.py#L28-L44 |
| 141 | tests/test_core.py#L46-L47 |
| 142 | tests/test_core.py#L50-L51 |
| 143 | tests/test_core.py#L54-L57 |
| 144 | tests/test_core.py#L60-L63 |
| 145 | tests/test_core.py#L66-L68 |
| 146 | tests/test_core.py#L71-L74 |
| 147 | tests/test_core.py#L77-L79 |
| 148 | tests/test_core.py#L82-L86 |
| 149 | tests/test_core.py#L89-L94 |
| 150 | tests/test_core.py#L97-L106 |
| 151 | tests/test_core.py#L109-L111 |
| 152 | tests/test_core.py#L114-L125 |
| 153 | tests/test_core.py#L128-L140 |
| 154 | tests/test_core.py#L143-L148 |
| 155 | tests/test_core.py#L151-L157 |
| 156 | tests/test_core.py#L160-L167 |
| 157 | tests/test_core.py#L170-L173 |
| 158 | tests/test_core.py#L176-L184 |
| 159 | tests/test_core.py#L187-L196 |
| 160 | tests/test_core.py#L199-L213 |
| 161 | file:tests/test_index.py |
| 162 | tests/test_index.py#L1-L5 |
| 163 | tests/test_index.py#L8-L8 |
| 164 | tests/test_index.py#L11-L12 |
| 165 | tests/test_index.py#L9-L10 |
| 166 | tests/test_index.py#L15-L26 |

## Directed evidence

- privacy.py#L1-L5 → config.py#L27-L37: privacy.py:5 imports config.Config (import)
- models.py#L1-L8 → config.py#L27-L37: models.py:7 imports config.Config (import)
- models.py#L1-L8 → config.py#L14-L14: models.py:7 imports config.MAX_MODEL_CALLS (import)
- models.py#L1-L8 → privacy.py#L8-L13: models.py:8 imports privacy.disable_tracing (import)
- download.py#L1-L7 → config.py#L27-L37: download.py:7 imports config.Config (import)
- vectorstore.py#L1-L7 → ingest.py#L19-L23: vectorstore.py:5 imports ingest.corpus_identity (import)
- vectorstore.py#L1-L7 → ingest.py#L26-L42: vectorstore.py:5 imports ingest.load_chunks (import)
- vectorstore.py#L1-L7 → models.py#L23-L26: vectorstore.py:6 imports models.get_embeddings (import)
- vectorstore.py#L1-L7 → config.py#L8-L8: vectorstore.py:7 imports config.TOP_K (import)
- web_search.py#L1-L4 → privacy.py#L23-L30: web_search.py:4 imports privacy.approved_query (import)
- citations.py#L1-L3 → schemas.py#L30-L32: citations.py:3 imports schemas.Draft (import)
- citations.py#L1-L3 → schemas.py#L5-L5: citations.py:3 imports schemas.REFUSAL (import)
- graph.py#L1-L5 → config.py#L9-L9: graph.py:3 imports config.MIN_RELEVANT (import)
- graph.py#L1-L5 → config.py#L10-L10: graph.py:3 imports config.MAX_RETRIEVAL_REWRITES (import)
- graph.py#L1-L5 → config.py#L11-L11: graph.py:3 imports config.MAX_ANSWER_REWRITES (import)
- graph.py#L1-L5 → config.py#L12-L12: graph.py:3 imports config.MAX_REGENERATIONS (import)
- graph.py#L1-L5 → config.py#L13-L13: graph.py:3 imports config.MAX_WEB_SEARCHES (import)
- graph.py#L1-L5 → schemas.py#L60-L84: graph.py:4 imports schemas.State (import)
- graph.py#L1-L5 → schemas.py#L8-L9: graph.py:4 imports schemas.RouteQuery (import)
- graph.py#L1-L5 → schemas.py#L17-L18: graph.py:4 imports schemas.GradeBatch (import)
- graph.py#L1-L5 → schemas.py#L21-L22: graph.py:4 imports schemas.RewriteQuery (import)
- graph.py#L1-L5 → schemas.py#L30-L32: graph.py:4 imports schemas.Draft (import)
- graph.py#L1-L5 → schemas.py#L35-L37: graph.py:4 imports schemas.GradeHallucination (import)
- graph.py#L1-L5 → schemas.py#L40-L42: graph.py:4 imports schemas.GradeAnswer (import)
- graph.py#L1-L5 → schemas.py#L5-L5: graph.py:4 imports schemas.REFUSAL (import)
- graph.py#L1-L5 → citations.py#L6-L20: graph.py:5 imports citations.render (import)
- run.py#L1-L11 → config.py#L27-L37: run.py:5 imports config.Config (import)
- run.py#L1-L11 → config.py#L15-L15: run.py:5 imports config.RECURSION_LIMIT (import)
- run.py#L1-L11 → models.py#L29-L29: run.py:6 imports models.Models (import)
- run.py#L1-L11 → privacy.py#L23-L30: run.py:7 imports privacy.approved_query (import)
- run.py#L1-L11 → graph.py#L120-L136: run.py:8 imports graph.build_graph (import)
- run.py#L1-L11 → vectorstore.py#L26-L50: run.py:9 imports vectorstore.open_index (import)
- run.py#L1-L11 → vectorstore.py#L53-L63: run.py:9 imports vectorstore.retrieve (import)
- run.py#L1-L11 → web_search.py#L7-L21: run.py:10 imports web_search.search_web (import)
- run.py#L1-L11 → schemas.py#L87-L96: run.py:11 imports schemas.Result (import)
- run.py#L1-L11 → schemas.py#L5-L5: run.py:11 imports schemas.REFUSAL (import)
- app.py#L1-L7 → config.py#L27-L37: app.py:4 imports config.Config (import)
- app.py#L1-L7 → run.py#L14-L57: app.py:5 imports run.execute (import)
- app.py#L1-L7 → vectorstore.py#L26-L50: app.py:6 imports vectorstore.open_index (import)
- app.py#L1-L7 → vectorstore.py#L10-L23: app.py:6 imports vectorstore.model_digest (import)
- app.py#L1-L7 → ingest.py#L19-L23: app.py:7 imports ingest.corpus_identity (import)
- evaluation.py#L1-L14 → config.py#L27-L37: evaluation.py:10 imports config.Config (import)
- evaluation.py#L1-L14 → models.py#L29-L29: evaluation.py:11 imports models.Models (import)
- evaluation.py#L1-L14 → schemas.py#L45-L47: evaluation.py:12 imports schemas.Accuracy (import)
- evaluation.py#L1-L14 → schemas.py#L17-L18: evaluation.py:12 imports schemas.GradeBatch (import)
- evaluation.py#L1-L14 → schemas.py#L8-L9: evaluation.py:12 imports schemas.RouteQuery (import)
- evaluation.py#L1-L14 → vectorstore.py#L26-L50: evaluation.py:13 imports vectorstore.open_index (import)
- evaluation.py#L1-L14 → vectorstore.py#L53-L63: evaluation.py:13 imports vectorstore.retrieve (import)
- evaluation.py#L1-L14 → run.py#L14-L57: evaluation.py:14 imports run.execute (import)
- tests/test_core.py#L1-L13 → config.py#L27-L37: tests/test_core.py:5 imports config.Config (import)
- tests/test_core.py#L1-L13 → schemas.py#L8-L9: tests/test_core.py:6 imports schemas.RouteQuery (import)
- tests/test_core.py#L1-L13 → schemas.py#L17-L18: tests/test_core.py:6 imports schemas.GradeBatch (import)
- tests/test_core.py#L1-L13 → schemas.py#L12-L14: tests/test_core.py:6 imports schemas.GradeDoc (import)
- tests/test_core.py#L1-L13 → schemas.py#L21-L22: tests/test_core.py:6 imports schemas.RewriteQuery (import)
- tests/test_core.py#L1-L13 → schemas.py#L30-L32: tests/test_core.py:6 imports schemas.Draft (import)
- tests/test_core.py#L1-L13 → schemas.py#L25-L27: tests/test_core.py:6 imports schemas.Claim (import)
- tests/test_core.py#L1-L13 → schemas.py#L35-L37: tests/test_core.py:6 imports schemas.GradeHallucination (import)
- tests/test_core.py#L1-L13 → schemas.py#L40-L42: tests/test_core.py:6 imports schemas.GradeAnswer (import)
- tests/test_core.py#L1-L13 → schemas.py#L5-L5: tests/test_core.py:6 imports schemas.REFUSAL (import)
- tests/test_core.py#L1-L13 → privacy.py#L23-L30: tests/test_core.py:7 imports privacy.approved_query (import)
- tests/test_core.py#L1-L13 → models.py#L29-L29: tests/test_core.py:8 imports models.Models (import)
- tests/test_core.py#L1-L13 → run.py#L14-L57: tests/test_core.py:9 imports run.execute (import)
- tests/test_core.py#L1-L13 → citations.py#L6-L20: tests/test_core.py:10 imports citations.render (import)
- tests/test_core.py#L1-L13 → evaluation.py#L76-L86: tests/test_core.py:11 imports evaluation.grader_metrics (import)
- tests/test_core.py#L1-L13 → evaluation.py#L17-L21: tests/test_core.py:11 imports evaluation.read_questions (import)
- tests/test_core.py#L1-L13 → evaluation.py#L55-L73: tests/test_core.py:11 imports evaluation.summarize (import)
- tests/test_core.py#L1-L13 → ingest.py#L26-L42: tests/test_core.py:13 imports ingest.load_chunks (import)
- tests/test_core.py#L114-L125 → models.py#L11-L12: tests/test_core.py:120 imports models.BudgetExceeded (import)
- tests/test_index.py#L1-L5 → config.py#L27-L37: tests/test_index.py:4 imports config.Config (import)
- tests/test_index.py#L1-L5 → vectorstore.py#L26-L50: tests/test_index.py:5 imports vectorstore.open_index (import)
- tests/test_index.py#L1-L5 → vectorstore.py#L53-L63: tests/test_index.py:5 imports vectorstore.retrieve (import)
- config.py#L39-L46 → config.py#L18-L24: config.py:42 object.__setattr__(self, "ollama_url", local_endpoint(self.ollama_url)) → config.py (local_endpoint) (explicit call)
- privacy.py#L23-L30 → privacy.py#L16-L20: privacy.py:26 redacted = redact_query(question) → privacy.py (redact_query) (explicit call)
- models.py#L15-L20 → privacy.py#L8-L13: models.py:16 disable_tracing() → privacy.py (disable_tracing) (explicit call)
- models.py#L23-L26 → privacy.py#L8-L13: models.py:24 disable_tracing() → privacy.py (disable_tracing) (explicit call)
- models.py#L30-L39 → models.py#L15-L20: models.py:32 self.llm = llm if llm is not None else get_llm(config) → models.py (get_llm) (explicit call)
- models.py#L41-L66 → config.py#L14-L14: models.py:44 if self.calls >= MAX_MODEL_CALLS: → config.py (MAX_MODEL_CALLS) (constant reference)
- models.py#L41-L66 → models.py#L11-L12: models.py:45 raise BudgetExceeded("Model call budget exhausted") → models.py (BudgetExceeded) (explicit call)
- download.py#L33-L34 → download.py#L10-L30: download.py:34 print(json.dumps(download(Config.load().data), indent=2)) → download.py (download) (explicit call)
- ingest.py#L26-L42 → ingest.py#L10-L16: ingest.py:32 pages = strip_repeated_edges([p.extract_text() or "" for p in PdfReader(path).pages]) → ingest.py (strip_repeated_edges) (explicit call)
- vectorstore.py#L26-L50 → ingest.py#L19-L23: vectorstore.py:28 spec={**corpus_identity(config),"embedding_digest":digest if digest is not None else model_digest(config), → ingest.py (corpus_identity) (explicit call)
- vectorstore.py#L26-L50 → ingest.py#L26-L42: vectorstore.py:42 chunks,skipped=load_chunks(config) → ingest.py (load_chunks) (explicit call)
- vectorstore.py#L26-L50 → models.py#L23-L26: vectorstore.py:27 embeddings=embeddings if embeddings is not None else get_embeddings(config) → models.py (get_embeddings) (explicit call)
- vectorstore.py#L26-L50 → vectorstore.py#L10-L23: vectorstore.py:28 spec={**corpus_identity(config),"embedding_digest":digest if digest is not None else model_digest(config), → vectorstore.py (model_digest) (explicit call)
- vectorstore.py#L53-L63 → config.py#L8-L8: vectorstore.py:54 rows=store.similarity_search_with_score(query,k=TOP_K) → config.py (TOP_K) (constant reference)
- web_search.py#L7-L21 → privacy.py#L23-L30: web_search.py:8 query=approved_query(config,question,consent) → privacy.py (approved_query) (explicit call)
- citations.py#L6-L20 → schemas.py#L5-L5: citations.py:9 return REFUSAL,[] → schemas.py (REFUSAL) (constant reference)
- graph.py#L22-L29 → graph.py#L7-L7: graph.py:25 if route=="direct" and state["question"].strip().lower() not in DIRECT: → graph.py (DIRECT) (constant reference)
- graph.py#L22-L29 → graph.py#L10-L11: graph.py:29 return event(state,"route:"+route,route=route,next_node={"vectorstore":"retrieve","web":"web","direct":"direct"}[route]) → graph.py (event) (explicit call)
- graph.py#L31-L33 → graph.py#L10-L11: graph.py:33 return event(state,f"retrieve:{len(evidence)}",evidence=evidence,relevant=[],source_kind="document",next_node="grade") → graph.py (event) (explicit call)
- graph.py#L35-L54 → config.py#L9-L9: graph.py:44 if len(relevant)>=MIN_RELEVANT: → config.py (MIN_RELEVANT) (constant reference)
- graph.py#L35-L54 → config.py#L10-L10: graph.py:46 elif state["source_kind"]=="document" and state["retrieval_rewrites"]<MAX_RETRIEVAL_REWRITES: → config.py (MAX_RETRIEVAL_REWRITES) (constant reference)
- graph.py#L35-L54 → config.py#L13-L13: graph.py:48 elif state["source_kind"]=="document" and self.config.allow_web and state["consent"] and state["web_searches"]<MAX_WEB_SEARCHES: → config.py (MAX_WEB_SEARCHES) (constant reference)
- graph.py#L35-L54 → graph.py#L10-L11: graph.py:52 return event(state,f"grade:{len(relevant)}/{len(evidence)}",relevant=relevant,grades=[*state.get("grades",[]), → graph.py (event) (explicit call)
- graph.py#L56-L69 → config.py#L10-L10: graph.py:59 limit=MAX_ANSWER_REWRITES if kind=="answer" else MAX_RETRIEVAL_REWRITES → config.py (MAX_RETRIEVAL_REWRITES) (constant reference)
- graph.py#L56-L69 → config.py#L11-L11: graph.py:59 limit=MAX_ANSWER_REWRITES if kind=="answer" else MAX_RETRIEVAL_REWRITES → config.py (MAX_ANSWER_REWRITES) (constant reference)
- graph.py#L56-L69 → config.py#L13-L13: graph.py:67 target="web" if self.config.allow_web and state["consent"] and state["web_searches"]<MAX_WEB_SEARCHES else "refuse" → config.py (MAX_WEB_SEARCHES) (constant reference)
- graph.py#L56-L69 → graph.py#L10-L11: graph.py:61 return event(state,"rewrite:limit",next_node="refuse",reason="rewrite budget") → graph.py (event) (explicit call)
- graph.py#L71-L79 → config.py#L13-L13: graph.py:72 if not self.config.allow_web or not state["consent"] or state["web_searches"]>=MAX_WEB_SEARCHES: → config.py (MAX_WEB_SEARCHES) (constant reference)
- graph.py#L71-L79 → graph.py#L10-L11: graph.py:73 return event(state,"web:blocked",next_node="refuse",reason="web not permitted") → graph.py (event) (explicit call)
- graph.py#L81-L89 → citations.py#L6-L20: graph.py:86 answer,citations=render(draft,state["relevant"]) → citations.py (render) (explicit call)
- graph.py#L81-L89 → graph.py#L10-L11: graph.py:85 return event(state,"generate:refused",next_node="refuse",reason="generation refused") → graph.py (event) (explicit call)
- graph.py#L91-L95 → config.py#L12-L12: graph.py:92 if state["regenerations"]>=MAX_REGENERATIONS: → config.py (MAX_REGENERATIONS) (constant reference)
- graph.py#L91-L95 → graph.py#L10-L11: graph.py:93 return event(state,"grounded:no:limit",next_node="refuse",reason="grounding budget exhausted",grounded=False,feedback=feedback) → graph.py (event) (explicit call)
- graph.py#L97-L102 → graph.py#L10-L11: graph.py:102 return event(state,"grounded:yes",grounded=True,next_node="useful") → graph.py (event) (explicit call)
- graph.py#L104-L111 → config.py#L11-L11: graph.py:109 if state["answer_rewrites"]>=MAX_ANSWER_REWRITES: → config.py (MAX_ANSWER_REWRITES) (constant reference)
- graph.py#L104-L111 → graph.py#L10-L11: graph.py:108 return event(state,"useful:yes",useful=True,refused=False,reason="verified",next_node="end") → graph.py (event) (explicit call)
- graph.py#L113-L114 → graph.py#L10-L11: graph.py:114 return event(state,"direct",answer="I can answer questions about the indexed NIST documents, with citations.",citations=[],refused=False,reason="non-factual dir → graph.py (event) (explicit call)
- graph.py#L116-L117 → schemas.py#L5-L5: graph.py:117 return event(state,"refuse",answer=REFUSAL,citations=[],draft={},refused=True,next_node="end") → schemas.py (REFUSAL) (constant reference)
- graph.py#L116-L117 → graph.py#L10-L11: graph.py:117 return event(state,"refuse",answer=REFUSAL,citations=[],draft={},refused=True,next_node="end") → graph.py (event) (explicit call)
- graph.py#L120-L136 → graph.py#L19-L20: graph.py:121 nodes=Nodes(config,models,retrieve,web) → graph.py (Nodes.__init__) (explicit call)
- run.py#L14-L57 → config.py#L15-L15: run.py:36 for update in graph.stream(initial,config={"recursion_limit":RECURSION_LIMIT},stream_mode="updates"): → config.py (RECURSION_LIMIT) (constant reference)
- run.py#L14-L57 → models.py#L30-L39: run.py:19 models=models if models is not None else Models(config) → models.py (Models.__init__) (explicit call)
- run.py#L14-L57 → privacy.py#L23-L30: run.py:25 approved_query(config,q,c) → privacy.py (approved_query) (explicit call)
- run.py#L14-L57 → graph.py#L120-L136: run.py:28 graph=build_graph(config,models,retrieval,web) → graph.py (build_graph) (explicit call)
- run.py#L14-L57 → vectorstore.py#L26-L50: run.py:21 store=store if store is not None else open_index(config) → vectorstore.py (open_index) (explicit call)
- run.py#L14-L57 → vectorstore.py#L53-L63: run.py:22 retrieval=lambda query:retrieve(store,query) → vectorstore.py (retrieve) (explicit call)
- run.py#L14-L57 → web_search.py#L7-L21: run.py:27 return search_web(config,q,c) → web_search.py (search_web) (explicit call)
- run.py#L14-L57 → schemas.py#L87-L96: run.py:55 return Result(answer=state["answer"] if accepted else REFUSAL,citations=state.get("citations",[]) if accepted else [], → schemas.py (Result) (explicit call)
- run.py#L14-L57 → schemas.py#L5-L5: run.py:55 return Result(answer=state["answer"] if accepted else REFUSAL,citations=state.get("citations",[]) if accepted else [], → schemas.py (REFUSAL) (constant reference)
- run.py#L60-L75 → graph.py#L120-L136: run.py:69 print(build_graph(cfg,None,None,None).get_graph().draw_mermaid()) → graph.py (build_graph) (explicit call)
- run.py#L60-L75 → vectorstore.py#L26-L50: run.py:71 print("Indexed",len(open_index(cfg).store),"chunks") → vectorstore.py (open_index) (explicit call)
- run.py#L60-L75 → run.py#L14-L57: run.py:73 print(execute(args.question,cfg,consent=args.allow_web_for_question).model_dump_json(indent=2)) → run.py (execute) (explicit call)
- run.py#L78-L79 → run.py#L60-L75: run.py:79 main() → run.py (main) (explicit call)
- app.py#L10-L12 → vectorstore.py#L26-L50: app.py:12 return open_index(config) → vectorstore.py (open_index) (explicit call)
- app.py#L15-L45 → run.py#L14-L57: app.py:33 result=execute(question,cfg,store=cached_index(cfg,identity),consent=web,progress=progress) → run.py (execute) (explicit call)
- app.py#L15-L45 → vectorstore.py#L10-L23: app.py:32 identity={**corpus_identity(cfg),"embedding_digest":model_digest(cfg)} → vectorstore.py (model_digest) (explicit call)
- app.py#L15-L45 → ingest.py#L19-L23: app.py:32 identity={**corpus_identity(cfg),"embedding_digest":model_digest(cfg)} → ingest.py (corpus_identity) (explicit call)
- app.py#L15-L45 → app.py#L10-L12: app.py:33 result=execute(question,cfg,store=cached_index(cfg,identity),consent=web,progress=progress) → app.py (cached_index) (explicit call)
- app.py#L48-L49 → app.py#L15-L45: app.py:49 main() → app.py (main) (explicit call)
- evals/baseline_adapter.py#L37-L38 → evals/baseline_adapter.py#L7-L34: evals/baseline_adapter.py:38 main() → evals/baseline_adapter.py (main) (explicit call)
- evaluation.py#L55-L73 → evaluation.py#L45-L47: evaluation.py:66 "accuracy":mean_known([int(r["correct"]) if isinstance(r.get("correct"),bool) else None for r in valid]), → evaluation.py (mean_known) (explicit call)
- evaluation.py#L55-L73 → evaluation.py#L50-L52: evaluation.py:71 "p50_ms":percentile(ms,.5),"p95_ms":percentile(ms,.95), → evaluation.py (percentile) (explicit call)
- evaluation.py#L89-L99 → vectorstore.py#L53-L63: evaluation.py:94 evidence=retrieve(store,q["question"]) → vectorstore.py (retrieve) (explicit call)
- evaluation.py#L102-L120 → models.py#L30-L39: evaluation.py:109 models=Models(config) → models.py (Models.__init__) (explicit call)
- evaluation.py#L123-L130 → models.py#L30-L39: evaluation.py:127 model=Models(config) → models.py (Models.__init__) (explicit call)
- evaluation.py#L133-L204 → models.py#L30-L39: evaluation.py:186 judge=Models(replace(cfg,backend="local")) → models.py (Models.__init__) (explicit call)
- evaluation.py#L133-L204 → vectorstore.py#L26-L50: evaluation.py:166 store=open_index(cfg) → vectorstore.py (open_index) (explicit call)
- evaluation.py#L133-L204 → run.py#L14-L57: evaluation.py:179 result=old[q["id"]] if system=="day2" else execute(q["question"],replace(cfg,backend=system),store=store).model_dump() → run.py (execute) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L17-L21: evaluation.py:165 questions=read_questions() → evaluation.py (read_questions) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L24-L27: evaluation.py:146 save(out/"summary.json",table) → evaluation.py (save) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L30-L42: evaluation.py:173 old=baseline(questions,args.baseline_python) → evaluation.py (baseline) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L55-L73: evaluation.py:145 table=summarize(rows) → evaluation.py (summarize) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L76-L86: evaluation.py:159 save(out/f"grader-{cfg.backend}.json",{"metrics":grader_metrics(rows),"rows":rows}) → evaluation.py (grader_metrics) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L89-L99: evaluation.py:168 save(out/"grader_pairs.json",prepare_pairs(cfg,store,questions)) → evaluation.py (prepare_pairs) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L102-L120: evaluation.py:158 rows=evaluate_pairs(cfg,pairs) → evaluation.py (evaluate_pairs) (explicit call)
- evaluation.py#L133-L204 → evaluation.py#L123-L130: evaluation.py:162 rows=evaluate_router(cfg) → evaluation.py (evaluate_router) (explicit call)
- evaluation.py#L207-L208 → evaluation.py#L133-L204: evaluation.py:208 main() → evaluation.py (main) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L8-L9: tests/test_core.py:31 return None if self.malformed else RouteQuery(datasource=self.route) → schemas.py (RouteQuery) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L17-L18: tests/test_core.py:34 return GradeBatch(grades=[GradeDoc(id=e["id"],relevant=self.grade_calls>self.weak) for e in payload["evidence"]]) → schemas.py (GradeBatch) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L12-L14: tests/test_core.py:34 return GradeBatch(grades=[GradeDoc(id=e["id"],relevant=self.grade_calls>self.weak) for e in payload["evidence"]]) → schemas.py (GradeDoc) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L21-L22: tests/test_core.py:37 return RewriteQuery(query="AI risk management "+str(self.rewrites)) → schemas.py (RewriteQuery) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L30-L32: tests/test_core.py:39 return Draft(refused=False,claims=[Claim(text="AI risk management.",evidence_ids=[1])]) → schemas.py (Draft) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L25-L27: tests/test_core.py:39 return Draft(refused=False,claims=[Claim(text="AI risk management.",evidence_ids=[1])]) → schemas.py (Claim) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L35-L37: tests/test_core.py:41 return GradeHallucination(grounded=self.grounded,unsupported_claims=[] if self.grounded else ["unsupported"]) → schemas.py (GradeHallucination) (explicit call)
- tests/test_core.py#L28-L44 → schemas.py#L40-L42: tests/test_core.py:43 return GradeAnswer(useful=self.useful,reason="test") → schemas.py (GradeAnswer) (explicit call)
- tests/test_core.py#L50-L51 → config.py#L27-L37: tests/test_core.py:51 return execute("What is AI risk?",cfg or Config(),models=fake,retrieval=lambda q:evidence(),web=web,consent=consent) → config.py (Config) (explicit call)
- tests/test_core.py#L50-L51 → run.py#L14-L57: tests/test_core.py:51 return execute("What is AI risk?",cfg or Config(),models=fake,retrieval=lambda q:evidence(),web=web,consent=consent) → run.py (execute) (explicit call)
- tests/test_core.py#L50-L51 → tests/test_core.py#L16-L17: tests/test_core.py:51 return execute("What is AI risk?",cfg or Config(),models=fake,retrieval=lambda q:evidence(),web=web,consent=consent) → tests/test_core.py (evidence) (explicit call)
- tests/test_core.py#L54-L57 → tests/test_core.py#L21-L26: tests/test_core.py:55 r=ask(FakeModels()) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L54-L57 → tests/test_core.py#L50-L51: tests/test_core.py:55 r=ask(FakeModels()) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L60-L63 → tests/test_core.py#L21-L26: tests/test_core.py:61 r=ask(FakeModels(weak=1)) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L60-L63 → tests/test_core.py#L50-L51: tests/test_core.py:61 r=ask(FakeModels(weak=1)) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L66-L68 → tests/test_core.py#L21-L26: tests/test_core.py:67 r=ask(FakeModels(weak=99)) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L66-L68 → tests/test_core.py#L50-L51: tests/test_core.py:67 r=ask(FakeModels(weak=99)) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L71-L74 → schemas.py#L5-L5: tests/test_core.py:73 assert r.refused and r.answer==REFUSAL and not r.citations → schemas.py (REFUSAL) (constant reference)
- tests/test_core.py#L71-L74 → tests/test_core.py#L21-L26: tests/test_core.py:72 r=ask(FakeModels(grounded=False)) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L71-L74 → tests/test_core.py#L50-L51: tests/test_core.py:72 r=ask(FakeModels(grounded=False)) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L77-L79 → tests/test_core.py#L21-L26: tests/test_core.py:78 r=ask(FakeModels(useful=False)) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L77-L79 → tests/test_core.py#L50-L51: tests/test_core.py:78 r=ask(FakeModels(useful=False)) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L82-L86 → config.py#L27-L37: tests/test_core.py:85 r=execute("hello",Config(),models=FakeModels(route="direct"),retrieval=lambda q:evidence()) → config.py (Config) (explicit call)
- tests/test_core.py#L82-L86 → run.py#L14-L57: tests/test_core.py:85 r=execute("hello",Config(),models=FakeModels(route="direct"),retrieval=lambda q:evidence()) → run.py (execute) (explicit call)
- tests/test_core.py#L82-L86 → tests/test_core.py#L16-L17: tests/test_core.py:85 r=execute("hello",Config(),models=FakeModels(route="direct"),retrieval=lambda q:evidence()) → tests/test_core.py (evidence) (explicit call)
- tests/test_core.py#L82-L86 → tests/test_core.py#L21-L26: tests/test_core.py:83 assert not ask(FakeModels(malformed=True)).refused → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L82-L86 → tests/test_core.py#L50-L51: tests/test_core.py:83 assert not ask(FakeModels(malformed=True)).refused → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L89-L94 → config.py#L27-L37: tests/test_core.py:93 r=ask(FakeModels(weak=2),Config(allow_web=True),web=lambda q,c:evidence(source="web"),consent=True) → config.py (Config) (explicit call)
- tests/test_core.py#L89-L94 → tests/test_core.py#L16-L17: tests/test_core.py:93 r=ask(FakeModels(weak=2),Config(allow_web=True),web=lambda q,c:evidence(source="web"),consent=True) → tests/test_core.py (evidence) (explicit call)
- tests/test_core.py#L89-L94 → tests/test_core.py#L21-L26: tests/test_core.py:92 assert ask(FakeModels(route="web"),web=forbidden).path[0]=="route:vectorstore" → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L89-L94 → tests/test_core.py#L50-L51: tests/test_core.py:92 assert ask(FakeModels(route="web"),web=forbidden).path[0]=="route:vectorstore" → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L97-L106 → config.py#L27-L37: tests/test_core.py:99 Config(ollama_url="https://remote.example") → config.py (Config) (explicit call)
- tests/test_core.py#L97-L106 → privacy.py#L23-L30: tests/test_core.py:103 approved_query(Config(),"public question",True) → privacy.py (approved_query) (explicit call)
- tests/test_core.py#L109-L111 → schemas.py#L30-L32: tests/test_core.py:110 d=Draft(refused=False,claims=[Claim(text="Invented",evidence_ids=[99])]) → schemas.py (Draft) (explicit call)
- tests/test_core.py#L109-L111 → schemas.py#L25-L27: tests/test_core.py:110 d=Draft(refused=False,claims=[Claim(text="Invented",evidence_ids=[99])]) → schemas.py (Claim) (explicit call)
- tests/test_core.py#L109-L111 → schemas.py#L5-L5: tests/test_core.py:111 assert render(d,evidence())==(REFUSAL,[]) → schemas.py (REFUSAL) (constant reference)
- tests/test_core.py#L109-L111 → citations.py#L6-L20: tests/test_core.py:111 assert render(d,evidence())==(REFUSAL,[]) → citations.py (render) (explicit call)
- tests/test_core.py#L109-L111 → tests/test_core.py#L16-L17: tests/test_core.py:111 assert render(d,evidence())==(REFUSAL,[]) → tests/test_core.py (evidence) (explicit call)
- tests/test_core.py#L114-L125 → config.py#L27-L37: tests/test_core.py:121 m=Models(Config(),llm=Invalid()) → config.py (Config) (explicit call)
- tests/test_core.py#L114-L125 → models.py#L30-L39: tests/test_core.py:121 m=Models(Config(),llm=Invalid()) → models.py (Models.__init__) (explicit call)
- tests/test_core.py#L128-L140 → config.py#L27-L37: tests/test_core.py:137 chunks,skipped=load_chunks(Config(data=tmp_path)) → config.py (Config) (explicit call)
- tests/test_core.py#L128-L140 → ingest.py#L26-L42: tests/test_core.py:137 chunks,skipped=load_chunks(Config(data=tmp_path)) → ingest.py (load_chunks) (explicit call)
- tests/test_core.py#L143-L148 → evaluation.py#L76-L86: tests/test_core.py:146 assert grader_metrics(rows)["precision"]==.5 → evaluation.py (grader_metrics) (explicit call)
- tests/test_core.py#L143-L148 → evaluation.py#L17-L21: tests/test_core.py:144 assert len(read_questions())==30 → evaluation.py (read_questions) (explicit call)
- tests/test_core.py#L143-L148 → evaluation.py#L55-L73: tests/test_core.py:148 assert summarize([])[0]["accuracy"] is None → evaluation.py (summarize) (explicit call)
- tests/test_core.py#L151-L157 → schemas.py#L17-L18: tests/test_core.py:155 return GradeBatch(grades=[GradeDoc(id=1,relevant=True)]*3) → schemas.py (GradeBatch) (explicit call)
- tests/test_core.py#L151-L157 → schemas.py#L12-L14: tests/test_core.py:155 return GradeBatch(grades=[GradeDoc(id=1,relevant=True)]*3) → schemas.py (GradeDoc) (explicit call)
- tests/test_core.py#L151-L157 → tests/test_core.py#L50-L51: tests/test_core.py:157 assert ask(BadGrades()).refused → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L160-L167 → schemas.py#L21-L22: tests/test_core.py:164 return RewriteQuery(query=payload["query"]) → schemas.py (RewriteQuery) (explicit call)
- tests/test_core.py#L160-L167 → tests/test_core.py#L50-L51: tests/test_core.py:166 r=ask(SameQuery(weak=99)) → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L170-L173 → config.py#L27-L37: tests/test_core.py:173 assert ask(FakeModels(route="web"),Config(allow_web=True),web=forbidden).path[0]=="route:vectorstore" → config.py (Config) (explicit call)
- tests/test_core.py#L170-L173 → tests/test_core.py#L21-L26: tests/test_core.py:173 assert ask(FakeModels(route="web"),Config(allow_web=True),web=forbidden).path[0]=="route:vectorstore" → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L170-L173 → tests/test_core.py#L50-L51: tests/test_core.py:173 assert ask(FakeModels(route="web"),Config(allow_web=True),web=forbidden).path[0]=="route:vectorstore" → tests/test_core.py (ask) (explicit call)
- tests/test_core.py#L176-L184 → config.py#L27-L37: tests/test_core.py:179 result=execute("What is AI risk?",Config(),models=FakeModels(),retrieval=unavailable) → config.py (Config) (explicit call)
- tests/test_core.py#L176-L184 → run.py#L14-L57: tests/test_core.py:179 result=execute("What is AI risk?",Config(),models=FakeModels(),retrieval=unavailable) → run.py (execute) (explicit call)
- tests/test_core.py#L176-L184 → evaluation.py#L55-L73: tests/test_core.py:182 summary=summarize(rows)[1] → evaluation.py (summarize) (explicit call)
- tests/test_core.py#L176-L184 → tests/test_core.py#L21-L26: tests/test_core.py:179 result=execute("What is AI risk?",Config(),models=FakeModels(),retrieval=unavailable) → tests/test_core.py (FakeModels.__init__) (explicit call)
- tests/test_core.py#L187-L196 → config.py#L27-L37: tests/test_core.py:193 model=Models(Config(),llm=Invalid()) → config.py (Config) (explicit call)
- tests/test_core.py#L187-L196 → models.py#L30-L39: tests/test_core.py:193 model=Models(Config(),llm=Invalid()) → models.py (Models.__init__) (explicit call)
- tests/test_core.py#L187-L196 → run.py#L14-L57: tests/test_core.py:194 result=execute("What is AI risk?",Config(),models=model,retrieval=lambda q:evidence()) → run.py (execute) (explicit call)
- tests/test_core.py#L187-L196 → tests/test_core.py#L16-L17: tests/test_core.py:194 result=execute("What is AI risk?",Config(),models=model,retrieval=lambda q:evidence()) → tests/test_core.py (evidence) (explicit call)
- tests/test_core.py#L199-L213 → config.py#L27-L37: tests/test_core.py:211 rows=evaluation.evaluate_pairs(Config(),pairs) → config.py (Config) (explicit call)
- tests/test_core.py#L199-L213 → evaluation.py#L76-L86: tests/test_core.py:213 assert grader_metrics(rows)["ungraded"]==0 → evaluation.py (grader_metrics) (explicit call)
- tests/test_core.py#L199-L213 → tests/test_core.py#L16-L17: tests/test_core.py:209 batch=evidence() → tests/test_core.py (evidence) (explicit call)
- tests/test_index.py#L15-L26 → config.py#L27-L37: tests/test_index.py:22 cfg=Config(data=data,indexes=tmp_path/"index") → config.py (Config) (explicit call)
- tests/test_index.py#L15-L26 → vectorstore.py#L26-L50: tests/test_index.py:23 store=open_index(cfg,FakeEmbedding(),digest="test") → vectorstore.py (open_index) (explicit call)
- tests/test_index.py#L15-L26 → vectorstore.py#L53-L63: tests/test_index.py:26 assert retrieve(loaded,"risk")[0]["page"]==1 → vectorstore.py (retrieve) (explicit call)
- tests/test_index.py#L15-L26 → tests/test_index.py#L8-L8: tests/test_index.py:23 store=open_index(cfg,FakeEmbedding(),digest="test") → tests/test_index.py (FakeEmbedding) (explicit call)
- config.py#L52-L62 → config.py#L27-L37: config.py:58 return cls(backend=os.getenv("MODEL_BACKEND","local"), allow_web=web=="true", → config.py:27-37 (Config) (qualified reference)
- privacy.py#L23-L30 → config.py#L27-L37: privacy.py:23 def approved_query(config: Config, question, consent): → config.py:27-37 (Config) (qualified reference)
- models.py#L15-L20 → config.py#L27-L37: models.py:15 def get_llm(config: Config): → config.py:27-37 (Config) (qualified reference)
- models.py#L23-L26 → config.py#L27-L37: models.py:23 def get_embeddings(config: Config): → config.py:27-37 (Config) (qualified reference)
- schemas.py#L17-L18 → schemas.py#L12-L14: schemas.py:18 grades: list[GradeDoc] → schemas.py:12-14 (GradeDoc) (qualified reference)
- schemas.py#L30-L32 → schemas.py#L25-L27: schemas.py:32 claims: list[Claim] → schemas.py:25-27 (Claim) (qualified reference)
- schemas.py#L60-L84 → schemas.py#L50-L57: schemas.py:65 evidence: list[Evidence] → schemas.py:50-57 (Evidence) (qualified reference)
- citations.py#L6-L20 → schemas.py#L30-L32: citations.py:6 def render(draft: Draft, evidence): → schemas.py:30-32 (Draft) (qualified reference)
- graph.py#L22-L29 → schemas.py#L8-L9: graph.py:23 decision=self.models.structured(RouteQuery,"Route questions about NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.", → schemas.py:8-9 (RouteQuery) (qualified reference)
- graph.py#L35-L54 → schemas.py#L17-L18: graph.py:37 response=self.models.structured(GradeBatch,"Grade every evidence ID once for relevance to the ORIGINAL question. Return boolean relevance for each.",{"question":state["question"]," → schemas.py:17-18 (GradeBatch) (qualified reference)
- graph.py#L56-L69 → schemas.py#L21-L22: graph.py:62 result=self.models.structured(RewriteQuery,"Rewrite for document retrieval; expand relevant acronyms and use corpus terminology. Preserve original intent.", → schemas.py:21-22 (RewriteQuery) (qualified reference)
- graph.py#L81-L89 → schemas.py#L30-L32: graph.py:82 draft=self.models.structured(Draft,"Answer only using evidence. Each claim needs supporting evidence IDs. Do not write citations or URLs yourself. Refuse if insufficient.", → schemas.py:30-32 (Draft) (qualified reference)
- graph.py#L97-L102 → schemas.py#L35-L37: graph.py:98 result=self.models.structured(GradeHallucination,"Check every claim against its cited evidence, including contradictions and overgeneralization. Return unsupported claims.", → schemas.py:35-37 (GradeHallucination) (qualified reference)
- graph.py#L104-L111 → schemas.py#L40-L42: graph.py:105 result=self.models.structured(GradeAnswer,"Does the answer fully address the original question? Reject missing parts and off-topic answers.", → schemas.py:40-42 (GradeAnswer) (qualified reference)
- graph.py#L31-L33 → vectorstore.py#L53-L63: graph.py:32 evidence=self.retrieve(state["query"]) → vectorstore.py:53-63 (retrieve) (qualified reference)
- graph.py#L71-L79 → web_search.py#L7-L21: graph.py:75 evidence=self.web(state["question"],state["consent"]) → web_search.py:7-21 (search_web) (qualified reference)
- graph.py#L81-L89 → graph.py#L91-L95: graph.py:88 return self.reject(state,"invalid evidence IDs or citation markup") → graph.py:91-95 (Nodes.reject) (qualified reference)
- graph.py#L97-L102 → graph.py#L91-L95: graph.py:101 return self.reject(state,"; ".join(result.unsupported_claims) if result else "unparseable grounding verdict") → graph.py:91-95 (Nodes.reject) (qualified reference)
- graph.py#L120-L136 → schemas.py#L60-L84: graph.py:122 graph=StateGraph(State) → schemas.py:60-84 (State) (qualified reference)
- run.py#L14-L57 → models.py#L68-L77: run.py:48 usage=models.metrics() → models.py:68-77 (Models.metrics) (qualified reference)
- run.py#L60-L75 → config.py#L52-L62: run.py:67 cfg=Config.load() → config.py:52-62 (Config.load) (qualified reference)
- download.py#L33-L34 → config.py#L52-L62: download.py:34 print(json.dumps(download(Config.load().data), indent=2)) → config.py:52-62 (Config.load) (qualified reference)
- app.py#L15-L45 → config.py#L52-L62: app.py:18 cfg=Config.load() → config.py:52-62 (Config.load) (qualified reference)
- app.py#L15-L45 → config.py#L48-L50: app.py:22 st.caption("Local privacy mode" if cfg.private else "External provider or search enabled") → config.py:48-50 (Config.private) (qualified reference)
- evaluation.py#L133-L204 → config.py#L52-L62: evaluation.py:142 cfg=replace(Config.load(),allow_web=False) → config.py:52-62 (Config.load) (qualified reference)
- evaluation.py#L133-L204 → models.py#L41-L66: evaluation.py:191 grade=judge.structured(Accuracy,"Compare answer to reference; judge factual correctness and completeness, ignore style.", → models.py:41-66 (Models.structured) (qualified reference)
- evaluation.py#L133-L204 → schemas.py#L45-L47: evaluation.py:191 grade=judge.structured(Accuracy,"Compare answer to reference; judge factual correctness and completeness, ignore style.", → schemas.py:45-47 (Accuracy) (qualified reference)
- evaluation.py#L133-L204 → models.py#L68-L77: evaluation.py:195 entry.update(result,correct=correct,judge_reason=reason,judge_usage=judge.metrics()) → models.py:68-77 (Models.metrics) (qualified reference)
- evaluation.py#L102-L120 → models.py#L41-L66: evaluation.py:110 grade=models.structured(GradeBatch,"Grade every evidence ID once for relevance to the ORIGINAL question. Return boolean relevance for each.", → models.py:41-66 (Models.structured) (qualified reference)
- evaluation.py#L102-L120 → schemas.py#L17-L18: evaluation.py:110 grade=models.structured(GradeBatch,"Grade every evidence ID once for relevance to the ORIGINAL question. Return boolean relevance for each.", → schemas.py:17-18 (GradeBatch) (qualified reference)
- evaluation.py#L102-L120 → models.py#L68-L77: evaluation.py:115 batches[key]=(evidence,verdicts,models.metrics()) → models.py:68-77 (Models.metrics) (qualified reference)
- evaluation.py#L123-L130 → models.py#L41-L66: evaluation.py:128 result=model.structured(RouteQuery,"Route NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.",{"question":case["questi → models.py:41-66 (Models.structured) (qualified reference)
- evaluation.py#L123-L130 → schemas.py#L8-L9: evaluation.py:128 result=model.structured(RouteQuery,"Route NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.",{"question":case["questi → schemas.py:8-9 (RouteQuery) (qualified reference)
- evaluation.py#L30-L42 → evals/baseline_adapter.py#L37-L38: evaluation.py:31 path=Path(__file__).resolve().parent/"evals"/"baseline_adapter.py" → evals/baseline_adapter.py:37-38 (execution guard) (qualified reference)
- tests/test_core.py#L114-L125 → models.py#L41-L66: tests/test_core.py:122 assert m.structured(RouteQuery,"route",{}) is None and m.calls==2 → models.py:41-66 (Models.structured) (qualified reference)
- tests/test_index.py#L9-L10 → tests/test_index.py#L11-L12: tests/test_index.py:10 return [self.embed_query(t) for t in texts] → tests/test_index.py:11-12 (FakeEmbedding.embed_query) (qualified reference)
- graph.py#L22-L29 → models.py#L41-L66: graph.py:23 decision=self.models.structured(RouteQuery,"Route questions about NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.", → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L35-L54 → models.py#L41-L66: graph.py:37 response=self.models.structured(GradeBatch,"Grade every evidence ID once for relevance to the ORIGINAL question. Return boolean relevance for each.",{"question":state["question"]," → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L56-L69 → models.py#L41-L66: graph.py:62 result=self.models.structured(RewriteQuery,"Rewrite for document retrieval; expand relevant acronyms and use corpus terminology. Preserve original intent.", → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L81-L89 → models.py#L41-L66: graph.py:82 draft=self.models.structured(Draft,"Answer only using evidence. Each claim needs supporting evidence IDs. Do not write citations or URLs yourself. Refuse if insufficient.", → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L97-L102 → models.py#L41-L66: graph.py:98 result=self.models.structured(GradeHallucination,"Check every claim against its cited evidence, including contradictions and overgeneralization. Return unsupported claims.", → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L104-L111 → models.py#L41-L66: graph.py:105 result=self.models.structured(GradeAnswer,"Does the answer fully address the original question? Reject missing parts and off-topic answers.", → models.py:41-66 (Models.structured) (injected production adapter)
- graph.py#L120-L136 → graph.py#L22-L29: graph.py:123 mapping={"router":nodes.router,"retrieve":nodes.retrieval,"grade":nodes.grade,"rewrite":nodes.rewrite, → graph.py:22-29 (Nodes.router) (graph registration)
- graph.py#L120-L136 → graph.py#L31-L33: graph.py:123 mapping={"router":nodes.router,"retrieve":nodes.retrieval,"grade":nodes.grade,"rewrite":nodes.rewrite, → graph.py:31-33 (Nodes.retrieval) (graph registration)
- graph.py#L120-L136 → graph.py#L35-L54: graph.py:123 mapping={"router":nodes.router,"retrieve":nodes.retrieval,"grade":nodes.grade,"rewrite":nodes.rewrite, → graph.py:35-54 (Nodes.grade) (graph registration)
- graph.py#L120-L136 → graph.py#L56-L69: graph.py:123 mapping={"router":nodes.router,"retrieve":nodes.retrieval,"grade":nodes.grade,"rewrite":nodes.rewrite, → graph.py:56-69 (Nodes.rewrite) (graph registration)
- graph.py#L120-L136 → graph.py#L71-L79: graph.py:124 "web":nodes.web_search,"generate":nodes.generate,"ground":nodes.ground,"useful":nodes.useful, → graph.py:71-79 (Nodes.web_search) (graph registration)
- graph.py#L120-L136 → graph.py#L81-L89: graph.py:124 "web":nodes.web_search,"generate":nodes.generate,"ground":nodes.ground,"useful":nodes.useful, → graph.py:81-89 (Nodes.generate) (graph registration)
- graph.py#L120-L136 → graph.py#L97-L102: graph.py:124 "web":nodes.web_search,"generate":nodes.generate,"ground":nodes.ground,"useful":nodes.useful, → graph.py:97-102 (Nodes.ground) (graph registration)
- graph.py#L120-L136 → graph.py#L104-L111: graph.py:124 "web":nodes.web_search,"generate":nodes.generate,"ground":nodes.ground,"useful":nodes.useful, → graph.py:104-111 (Nodes.useful) (graph registration)
- graph.py#L120-L136 → graph.py#L113-L114: graph.py:125 "direct":nodes.direct,"refuse":nodes.refuse} → graph.py:113-114 (Nodes.direct) (graph registration)
- graph.py#L120-L136 → graph.py#L116-L117: graph.py:125 "direct":nodes.direct,"refuse":nodes.refuse} → graph.py:116-117 (Nodes.refuse) (graph registration)
- graph.py#L120-L136 → graph.py#L14-L15: graph.py:135 graph.add_conditional_edges(name,next_node,{target:END if target=="end" else target for target in targets}) → graph.py:14-15 (next_node) (graph routing callback)
- config.py#L52-L62 → config.py#L39-L46: config.py:58 return cls(backend=os.getenv("MODEL_BACKEND","local"), allow_web=web=="true", → config.py:39-46 (Config.__post_init__) (dataclass initialization binding)
- tests/test_core.py#L151-L157 → tests/test_core.py#L28-L44: tests/test_core.py:156 return super().structured(schema,instruction,payload) → tests/test_core.py:28-44 (FakeModels.structured) (test fixture override)
- tests/test_core.py#L160-L167 → tests/test_core.py#L28-L44: tests/test_core.py:165 return super().structured(schema,instruction,payload) → tests/test_core.py:28-44 (FakeModels.structured) (test fixture override)
- tests/test_index.py#L15-L26 → tests/test_index.py#L11-L12: tests/test_index.py:23 store=open_index(cfg,FakeEmbedding(),digest="test") → tests/test_index.py:11-12 (FakeEmbedding.embed_query) (injected embedding implementation)
- tests/test_index.py#L15-L26 → tests/test_index.py#L9-L10: tests/test_index.py:23 store=open_index(cfg,FakeEmbedding(),digest="test") → tests/test_index.py:9-10 (FakeEmbedding.embed_documents) (injected embedding implementation)
- tests/test_core.py#L199-L213 → evaluation.py#L102-L120: tests/test_core.py:211 rows=evaluation.evaluate_pairs(Config(),pairs) → evaluation.py:102-120 (evaluate_pairs) (qualified test call)
- tests/test_core.py#L199-L213 → tests/test_core.py#L28-L44: tests/test_core.py:207 return super().structured(schema,instruction,payload) → tests/test_core.py:28-44 (FakeModels.structured) (fixture override)
- tests/test_core.py#L199-L213 → tests/test_core.py#L21-L26: tests/test_core.py:204 super().__init__() → tests/test_core.py:21-26 (FakeModels.__init__) (fixture constructor)

## Structural/procedural prerequisites

- pyproject.toml#L1-L17 before config.py#L1-L6: Declare dependencies before imports.
- config.py#L1-L6 before config.py#L8-L8: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L9-L9: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L10-L10: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L11-L11: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L12-L12: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L13-L13: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L14-L14: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L15-L15: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L18-L24: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L27-L37: Introduce module imports before definitions.
- config.py#L1-L6 before config.py#L39-L46: Introduce module imports before definitions.
- config.py#L27-L37 before config.py#L39-L46: Enclosing class precedes its members.
- config.py#L1-L6 before config.py#L48-L50: Introduce module imports before definitions.
- config.py#L27-L37 before config.py#L48-L50: Enclosing class precedes its members.
- config.py#L1-L6 before config.py#L52-L62: Introduce module imports before definitions.
- config.py#L27-L37 before config.py#L52-L62: Enclosing class precedes its members.
- pyproject.toml#L1-L17 before privacy.py#L1-L5: Declare dependencies before imports.
- privacy.py#L1-L5 before privacy.py#L8-L13: Introduce module imports before definitions.
- privacy.py#L1-L5 before privacy.py#L16-L20: Introduce module imports before definitions.
- privacy.py#L1-L5 before privacy.py#L23-L30: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before schemas.py#L1-L3: Declare dependencies before imports.
- schemas.py#L1-L3 before schemas.py#L5-L5: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L8-L9: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L12-L14: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L17-L18: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L21-L22: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L25-L27: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L30-L32: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L35-L37: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L40-L42: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L45-L47: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L50-L57: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L60-L84: Introduce module imports before definitions.
- schemas.py#L1-L3 before schemas.py#L87-L96: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before models.py#L1-L8: Declare dependencies before imports.
- models.py#L1-L8 before models.py#L11-L12: Introduce module imports before definitions.
- models.py#L1-L8 before models.py#L15-L20: Introduce module imports before definitions.
- models.py#L1-L8 before models.py#L23-L26: Introduce module imports before definitions.
- models.py#L1-L8 before models.py#L29-L29: Introduce module imports before definitions.
- models.py#L1-L8 before models.py#L30-L39: Introduce module imports before definitions.
- models.py#L29-L29 before models.py#L30-L39: Enclosing class precedes its members.
- models.py#L1-L8 before models.py#L41-L66: Introduce module imports before definitions.
- models.py#L29-L29 before models.py#L41-L66: Enclosing class precedes its members.
- models.py#L30-L39 before models.py#L41-L66: Introduce initialization before instance consumers.
- models.py#L1-L8 before models.py#L68-L77: Introduce module imports before definitions.
- models.py#L29-L29 before models.py#L68-L77: Enclosing class precedes its members.
- models.py#L30-L39 before models.py#L68-L77: Introduce initialization before instance consumers.
- pyproject.toml#L1-L17 before download.py#L1-L7: Declare dependencies before imports.
- download.py#L1-L7 before download.py#L10-L30: Introduce module imports before definitions.
- download.py#L1-L7 before download.py#L33-L34: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before ingest.py#L1-L7: Declare dependencies before imports.
- ingest.py#L1-L7 before ingest.py#L10-L16: Introduce module imports before definitions.
- ingest.py#L1-L7 before ingest.py#L19-L23: Introduce module imports before definitions.
- ingest.py#L1-L7 before ingest.py#L26-L42: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before vectorstore.py#L1-L7: Declare dependencies before imports.
- vectorstore.py#L1-L7 before vectorstore.py#L10-L23: Introduce module imports before definitions.
- vectorstore.py#L1-L7 before vectorstore.py#L26-L50: Introduce module imports before definitions.
- vectorstore.py#L1-L7 before vectorstore.py#L53-L63: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before web_search.py#L1-L4: Declare dependencies before imports.
- web_search.py#L1-L4 before web_search.py#L7-L21: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before citations.py#L1-L3: Declare dependencies before imports.
- citations.py#L1-L3 before citations.py#L6-L20: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before graph.py#L1-L5: Declare dependencies before imports.
- graph.py#L1-L5 before graph.py#L7-L7: Introduce module imports before definitions.
- graph.py#L1-L5 before graph.py#L10-L11: Introduce module imports before definitions.
- graph.py#L1-L5 before graph.py#L14-L15: Introduce module imports before definitions.
- graph.py#L1-L5 before graph.py#L18-L18: Introduce module imports before definitions.
- graph.py#L1-L5 before graph.py#L19-L20: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L19-L20: Enclosing class precedes its members.
- graph.py#L1-L5 before graph.py#L22-L29: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L22-L29: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L22-L29: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L31-L33: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L31-L33: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L31-L33: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L35-L54: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L35-L54: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L35-L54: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L56-L69: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L56-L69: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L56-L69: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L71-L79: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L71-L79: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L71-L79: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L81-L89: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L81-L89: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L81-L89: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L91-L95: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L91-L95: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L91-L95: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L97-L102: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L97-L102: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L97-L102: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L104-L111: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L104-L111: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L104-L111: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L113-L114: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L113-L114: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L113-L114: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L116-L117: Introduce module imports before definitions.
- graph.py#L18-L18 before graph.py#L116-L117: Enclosing class precedes its members.
- graph.py#L19-L20 before graph.py#L116-L117: Introduce initialization before instance consumers.
- graph.py#L1-L5 before graph.py#L120-L136: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before run.py#L1-L11: Declare dependencies before imports.
- run.py#L1-L11 before run.py#L14-L57: Introduce module imports before definitions.
- run.py#L1-L11 before run.py#L60-L75: Introduce module imports before definitions.
- run.py#L1-L11 before run.py#L78-L79: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before app.py#L1-L7: Declare dependencies before imports.
- app.py#L1-L7 before app.py#L10-L12: Introduce module imports before definitions.
- app.py#L1-L7 before app.py#L15-L45: Introduce module imports before definitions.
- app.py#L1-L7 before app.py#L48-L49: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before evals/baseline_adapter.py#L1-L4: Declare dependencies before imports.
- evals/baseline_adapter.py#L1-L4 before evals/baseline_adapter.py#L7-L34: Introduce module imports before definitions.
- evals/baseline_adapter.py#L1-L4 before evals/baseline_adapter.py#L37-L38: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before evaluation.py#L1-L14: Declare dependencies before imports.
- evaluation.py#L1-L14 before evaluation.py#L17-L21: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L24-L27: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L30-L42: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L45-L47: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L50-L52: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L55-L73: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L76-L86: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L89-L99: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L102-L120: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L123-L130: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L133-L204: Introduce module imports before definitions.
- evaluation.py#L1-L14 before evaluation.py#L207-L208: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before tests/test_core.py#L1-L13: Declare dependencies before imports.
- tests/test_core.py#L1-L13 before tests/test_core.py#L16-L17: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L20-L20: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L21-L26: Introduce module imports before definitions.
- tests/test_core.py#L20-L20 before tests/test_core.py#L21-L26: Enclosing class precedes its members.
- tests/test_core.py#L1-L13 before tests/test_core.py#L28-L44: Introduce module imports before definitions.
- tests/test_core.py#L20-L20 before tests/test_core.py#L28-L44: Enclosing class precedes its members.
- tests/test_core.py#L21-L26 before tests/test_core.py#L28-L44: Introduce initialization before instance consumers.
- tests/test_core.py#L1-L13 before tests/test_core.py#L46-L47: Introduce module imports before definitions.
- tests/test_core.py#L20-L20 before tests/test_core.py#L46-L47: Enclosing class precedes its members.
- tests/test_core.py#L21-L26 before tests/test_core.py#L46-L47: Introduce initialization before instance consumers.
- tests/test_core.py#L1-L13 before tests/test_core.py#L50-L51: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L54-L57: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L60-L63: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L66-L68: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L71-L74: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L77-L79: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L82-L86: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L89-L94: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L97-L106: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L109-L111: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L114-L125: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L128-L140: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L143-L148: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L151-L157: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L160-L167: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L170-L173: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L176-L184: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L187-L196: Introduce module imports before definitions.
- tests/test_core.py#L1-L13 before tests/test_core.py#L199-L213: Introduce module imports before definitions.
- pyproject.toml#L1-L17 before tests/test_index.py#L1-L5: Declare dependencies before imports.
- tests/test_index.py#L1-L5 before tests/test_index.py#L8-L8: Introduce module imports before definitions.
- tests/test_index.py#L1-L5 before tests/test_index.py#L9-L10: Introduce module imports before definitions.
- tests/test_index.py#L8-L8 before tests/test_index.py#L9-L10: Enclosing class precedes its members.
- tests/test_index.py#L1-L5 before tests/test_index.py#L11-L12: Introduce module imports before definitions.
- tests/test_index.py#L8-L8 before tests/test_index.py#L11-L12: Enclosing class precedes its members.
- tests/test_index.py#L1-L5 before tests/test_index.py#L15-L26: Introduce module imports before definitions.
- data/sources.json#L1-L17 before download.py#L10-L30: Downloader consumes fixed source records.
- download.py#L33-L34 before ingest.py#L26-L42: Downloaded PDF artifacts precede ingestion.
- ingest.py#L26-L42 before vectorstore.py#L26-L50: Create chunks before embedding/cache construction.
- vectorstore.py#L26-L50 before vectorstore.py#L53-L63: Introduce persisted local index before query retrieval.
- .env.example#L1-L5 before config.py#L52-L62: Define backend and model configuration before reading it.
- .env.example#L6-L9 before privacy.py#L23-L30: Define default-off web configuration before consent guard.
- .env.example#L10-L12 before ingest.py#L19-L23: Define corpus paths and chunk settings before reading them.
- .env.example#L13-L15 before models.py#L68-L77: Define provider rates before calculating charges.
- privacy.py#L8-L13 before models.py#L15-L20: Disable external tracing before constructing providers.
- privacy.py#L8-L13 before models.py#L23-L26: Disable external tracing before constructing embedding client.
- web_search.py#L7-L21 before run.py#L14-L57: Introduce guarded adapter before injecting it.
- evals/qa.jsonl#L1-L20 before evaluation.py#L17-L21: Author benchmark records before reading them.
- evals/qa.jsonl#L21-L25 before evaluation.py#L17-L21: Author benchmark records before reading them.
- evals/qa.jsonl#L26-L30 before evaluation.py#L17-L21: Author benchmark records before reading them.
- evals/router_cases.jsonl#L1-L10 before evaluation.py#L123-L130: Define expected routes before measuring predictions.
- .streamlit/config.toml#L1-L2 before app.py#L15-L45: Disable UI telemetry before serving.
- .streamlit/config.toml#L3-L4 before app.py#L15-L45: Set loopback bind before serving.
- evals/baseline_adapter.py#L37-L38 before evaluation.py#L133-L204: Complete the isolated baseline before running the comparison.
- run.py#L14-L57 before app.py#L15-L45: Share the verified terminal runner in UI.
- run.py#L14-L57 before evaluation.py#L133-L204: Complete application runner before comparative evaluation.
- graph.py#L22-L29 before graph.py#L31-L33: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L31-L33 before graph.py#L35-L54: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L35-L54 before graph.py#L56-L69: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L56-L69 before graph.py#L71-L79: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L71-L79 before graph.py#L81-L89: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L81-L89 before graph.py#L97-L102: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L97-L102 before graph.py#L104-L111: Teach the forward conceptual path before its bounded runtime return routes.
- graph.py#L104-L111 before graph.py#L116-L117: Teach the forward conceptual path before its bounded runtime return routes.
- tests/test_core.py#L50-L51 before tests/test_core.py#L54-L57: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L54-L57: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L54-L57: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L60-L63: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L60-L63: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L60-L63: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L66-L68: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L66-L68: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L66-L68: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L71-L74: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L71-L74: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L71-L74: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L77-L79: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L77-L79: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L77-L79: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L82-L86: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L82-L86: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L82-L86: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L89-L94: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L89-L94: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L89-L94: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L97-L106: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L97-L106: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L97-L106: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L109-L111: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L109-L111: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L109-L111: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L114-L125: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L114-L125: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L114-L125: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L128-L140: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L128-L140: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L128-L140: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L143-L148: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L143-L148: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L143-L148: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L151-L157: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L151-L157: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L151-L157: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L160-L167: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L160-L167: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L160-L167: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L170-L173: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L170-L173: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L170-L173: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L176-L184: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L176-L184: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L176-L184: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L187-L196: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L187-L196: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L187-L196: Complete mock model protocol before tests.
- tests/test_core.py#L50-L51 before tests/test_core.py#L199-L213: Complete shared mock graph fixture before component tests.
- tests/test_core.py#L28-L44 before tests/test_core.py#L199-L213: Complete mock model protocol before tests.
- tests/test_core.py#L46-L47 before tests/test_core.py#L199-L213: Complete mock model protocol before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L1-L13: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L16-L17: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L20-L20: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L21-L26: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L28-L44: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L46-L47: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L50-L51: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L54-L57: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L60-L63: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L66-L68: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L71-L74: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L77-L79: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L82-L86: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L89-L94: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L97-L106: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L109-L111: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L114-L125: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L128-L140: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L143-L148: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L151-L157: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L160-L167: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L170-L173: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L176-L184: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L187-L196: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_core.py#L199-L213: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_index.py#L1-L5: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_index.py#L8-L8: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_index.py#L9-L10: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_index.py#L11-L12: Declare development dependencies before tests.
- pyproject.toml#L18-L19 before tests/test_index.py#L15-L26: Declare development dependencies before tests.
- config.py#L39-L46 before models.py#L15-L20: Teach validated backend and local endpoint before constructing the provider.
- config.py#L39-L46 before models.py#L23-L26: Teach validated local endpoint before constructing embeddings.
- config.py#L52-L62 before run.py#L60-L75: Complete configuration loader before CLI.
- config.py#L52-L62 before download.py#L33-L34: Downloader uses the environment-selected data directory.
- config.py#L39-L46 before vectorstore.py#L10-L23: Validate loopback endpoint before querying installed model identity.
- config.py#L14-L14 before graph.py#L22-L29: Introduce global invocation limit before first model node.
- models.py#L68-L77 before run.py#L14-L57: Complete usage accounting before terminal response consumes it.
- schemas.py#L87-L96 before run.py#L14-L57: Define terminal response contract before runner.
- privacy.py#L23-L30 before graph.py#L71-L79: Introduce guarded external-query policy before fallback node.
- web_search.py#L7-L21 before graph.py#L71-L79: Introduce actual external-search adapter before the injected consumer.
- vectorstore.py#L53-L63 before graph.py#L31-L33: Introduce the underlying ranked retrieval adapter before graph callback.
- graph.py#L91-L95 before graph.py#L81-L89: Define shared bounded rejection helper before draft validation calls it.
- graph.py#L91-L95 before graph.py#L97-L102: Define shared bounded rejection helper before hallucination grading calls it.
- graph.py#L116-L117 before graph.py#L120-L136: Finish terminal refusal before registering it.
- graph.py#L113-L114 before graph.py#L120-L136: Finish restricted direct response before registering it.
- evals/baseline_adapter.py#L37-L38 before evaluation.py#L30-L42: Subprocess target must exist before its runner is taught.
- download.py#L33-L34 before evals/baseline_adapter.py#L7-L34: Downloaded corpus is also consumed by Day 02; its separate index must already be built.
- evaluation.py#L89-L99 before evaluation.py#L102-L120: Collect and human-label candidate pairs before evaluation consumes them.
- evaluation.py#L76-L86 before evaluation.py#L133-L204: Define grader metric computations before CLI aggregates them.
- evaluation.py#L55-L73 before evaluation.py#L133-L204: Define aggregation before the evaluation command.
- run.py#L60-L75 before app.py#L15-L45: Teach the CLI execution path before the interactive wrapper.
- pyproject.toml#L22-L24 before tests/test_core.py#L1-L13: Introduce test discovery configuration before test suite.
- pyproject.toml#L22-L24 before tests/test_index.py#L1-L5: Introduce test discovery configuration before test suite.
- tests/test_index.py#L11-L12 before tests/test_index.py#L15-L26: Complete deterministic embedding fixture before cache test.
- tests/test_index.py#L9-L10 before tests/test_index.py#L15-L26: Complete deterministic embedding fixture before cache test.
- config.py#L39-L46 before run.py#L14-L57: Validate configuration before run construction.
- config.py#L39-L46 before app.py#L15-L45: Validate UI backend and local endpoint settings.
- vectorstore.py#L10-L23 before app.py#L10-L12: Installed embedding digest participates in the cache key passed by the UI.
- ingest.py#L19-L23 before app.py#L10-L12: Corpus hashes are part of UI cache identity.
- models.py#L41-L66 before models.py#L68-L77: Usage and exhausted structured-output counts are produced by structured invocations.
- models.py#L68-L77 before evaluation.py#L55-L73: Runtime failure and usage metrics precede their aggregation.
- graph.py#L35-L54 before evaluation.py#L102-L120: Use the same production batch relevance prompt and ID-validation contract when evaluating graders.
- run.py#L14-L57 before evaluation.py#L55-L73: Define terminal execution-error metrics before calculating successful refusal statistics.
- evaluation.py#L102-L120 before tests/test_core.py#L199-L213: Introduce the evaluation implementation before testing full-batch behavior.
- evaluation.py#L55-L73 before tests/test_core.py#L176-L184: Define summary denominators before regression testing them.
- models.py#L41-L66 before tests/test_core.py#L187-L196: Define exhausted structured-output handling before testing it.
- run.py#L14-L57 before tests/test_core.py#L176-L184: Introduce runtime error classification before its regression test.
- run.py#L14-L57 before tests/test_core.py#L187-L196: Introduce terminal failure classification before its regression test.
- tests/test_core.py#L28-L44 before tests/test_core.py#L50-L51: Complete injected model protocol before the shared graph test runner.
- tests/test_core.py#L46-L47 before tests/test_core.py#L50-L51: Complete injected metrics protocol before the shared graph test runner.
- run.py#L78-L79 before app.py#L15-L45: Introduce CLI execution before the interactive wrapper.
- evals/qa.jsonl#L26-L30 before evaluation.py#L89-L99: The pair sampler includes unanswerable questions from the fixed dataset.
