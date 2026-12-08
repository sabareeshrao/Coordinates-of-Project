# Deep Research Agent with Verified Citations — v2 audit

Project 1 / 20. [Pinned source](https://github.com/sabareeshrao/Coordinates-of-Project/tree/b4cda69290ecf15a5309ec6346839469445bbfca/deep-research-agent/project) · [Baseline IDE](../web-research-agent/) · [History audit](history-audit.md) · [Catalog](../catalog.md)

## Coverage and dependency audit

- 27 application-directory files: 18 indexed implementation, configuration and test files; nine excluded documentation/baseline files. The original six-file baseline directory is separately retained and not double-indexed. Repository-level CI workflow is outside the application directory.
- 14 domains, 119 coordinates, 137 replay events, 1054/1054 nonblank lines. Curated Python boundaries, nested functions/classes kept inside their containing block when applicable, configuration groups. No overlapping ranges.
- 196 directed source-supported relationships and 243 hard learning prerequisites; zero mapped ordering violations. Prior source ranges were re-resolved against exact current source lines; new baseline instrumentation, common judge, subprocess entrypoint, result artifacts and test fixtures were audited. External/dynamic behavior is not exhaustively resolved.
- Before/after: previous replay 135 links and 175 constraints; expanded graph on still-comparable old events had 0 static and 0 structural violations. A naive extension appending new events to old order would have 4 static and 13 structural violations; deterministic topological sort resolves them all. Alphabetical inventory order would have 66 static and 46 hard violations. These are learning-order checks, not runtime call order. 17 file switches.
- All 137 forward/reverse transitions and 105 previous-version prefixes checked; all 90 previous coordinate identities mapped by path and symbol. A saved old prefix may reveal up to 33 additional events to satisfy new prerequisites. Prior session keys retained.
- Original baseline source unchanged. Live keys not available to this task: actual API runs, real costs, benchmark quality and public Streamlit deployment remain pending. The new offline tests are validated separately by [GitHub CI](https://github.com/sabareeshrao/Coordinates-of-Project/actions/workflows/deep-research-agent.yml). No measured portfolio metrics claimed.

## Domains

| Domain | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 9 | 5 | 5 | Declares dependencies, environment configuration and local project setup. |
| ReAct fundamentals | 5 | 1 | 1 | Demonstrates a bounded model-to-tool loop directly with the provider SDKs. |
| State & schemas | 3 | 1 | 1 | Defines typed graph state and validated model output contracts. |
| Provider integration | 6 | 1 | 2 | Initializes providers, bounds retries and calls language models. |
| Search & evidence | 9 | 0 | 5 | Retrieves actual page text, filters sources and validates quotations. |
| Research planning | 5 | 0 | 3 | Plans independent questions and distributes work with LangGraph Send. |
| Reflection control | 4 | 0 | 2 | Detects research gaps and limits additional search rounds. |
| Report writing | 4 | 0 | 3 | Builds the numbered evidence prompt and produces a Markdown brief. |
| Citation verification | 11 | 1 | 4 | Checks numbered citations, factual coverage, structure and sampled support; limits rewriting. |
| Graph orchestration | 4 | 1 | 1 | Assembles the directed workflow and registers node transitions. |
| Persistence & execution | 8 | 1 | 3 | Runs, resumes and inspects checkpointed research sessions through a CLI. |
| User interface | 3 | 1 | 1 | Streams progress in Streamlit and exposes accepted reports and sources. |
| Usage & evaluation | 28 | 3 | 6 | Tracks usage and prepares paired baseline benchmarks and blind ratings. |
| Verification & tests | 20 | 3 | 4 | Uses fake services, assertions and CI commands to verify behavior without live keys. |

## Exact source ranges

| File | Lines | Block | Domain |
|---|---|---|---|
| .gitignore | 1–9 | ignore local artifacts | Project setup |
| pyproject.toml | 1–15 | project dependencies | Project setup |
| pyproject.toml | 17–18 | development dependencies | Verification & tests |
| pyproject.toml | 20–21 | uv settings | Project setup |
| pyproject.toml | 23–25 | pytest settings | Verification & tests |
| .env.example | 1–5 | provider settings | Project setup |
| .env.example | 6–13 | price configuration | Usage & evaluation |
| .env.example | 14–15 | optional tracing | Project setup |
| settings.py | 1–4 | imports | Project setup |
| settings.py | 7–12 | Settings | Project setup |
| settings.py | 14–24 | Settings.from_env | Project setup |
| react_scratch.py | 1–6 | imports | ReAct fundamentals |
| react_scratch.py | 9–13 | TOOLS | ReAct fundamentals |
| react_scratch.py | 16–44 | react | ReAct fundamentals |
| react_scratch.py | 47–61 | main | ReAct fundamentals |
| react_scratch.py | 64–65 | execution guard | ReAct fundamentals |
| models.py | 1–4 | imports | State & schemas |
| models.py | 7–9 | Plan | Research planning |
| models.py | 11–19 | Plan.validate_plan | Research planning |
| models.py | 22–26 | Finding | Search & evidence |
| models.py | 29–30 | Extraction | Search & evidence |
| models.py | 33–35 | Reflection | Reflection control |
| models.py | 38–40 | Support | Citation verification |
| models.py | 43–44 | FactualLabel | Citation verification |
| models.py | 47–57 | ResearchState | State & schemas |
| models.py | 60–61 | WorkerState | State & schemas |
| services.py | 1–10 | imports | Provider integration |
| services.py | 13–22 | retry | Provider integration |
| services.py | 25–32 | canonical_url | Search & evidence |
| services.py | 35–51 | filter_results | Search & evidence |
| services.py | 54–54 | Services | Provider integration |
| services.py | 55–60 | Services.__init__ | Provider integration |
| services.py | 62–69 | Services._record | Usage & evaluation |
| services.py | 71–80 | Services.structured | Provider integration |
| services.py | 82–90 | Services.write | Report writing |
| services.py | 92–98 | Services.search | Search & evidence |
| services.py | 100–121 | Services.usage_summary | Usage & evaluation |
| citations.py | 1–6 | imports | Citation verification |
| citations.py | 9–9 | CITATION | Citation verification |
| citations.py | 12–13 | normalize | Search & evidence |
| citations.py | 16–28 | grounded_findings | Search & evidence |
| citations.py | 31–44 | number_sources | Report writing |
| citations.py | 47–57 | report_sentences | Citation verification |
| citations.py | 60–98 | inspect_report | Citation verification |
| citations.py | 101–104 | render_sources | Report writing |
| graph.py | 1–6 | imports | Graph orchestration |
| graph.py | 9–10 | loop limits | Reflection control |
| graph.py | 13–13 | ResearchNodes | Graph orchestration |
| graph.py | 14–15 | ResearchNodes.__init__ | Graph orchestration |
| graph.py | 17–24 | ResearchNodes.planner | Research planning |
| graph.py | 26–27 | ResearchNodes.dispatch | Research planning |
| graph.py | 29–37 | ResearchNodes.research | Search & evidence |
| graph.py | 39–46 | ResearchNodes.reflector | Reflection control |
| graph.py | 48–49 | ResearchNodes.after_reflection | Reflection control |
| graph.py | 51–58 | ResearchNodes.writer | Report writing |
| graph.py | 60–98 | ResearchNodes.verifier | Citation verification |
| graph.py | 100–101 | ResearchNodes.rewrite | Citation verification |
| graph.py | 103–104 | ResearchNodes.after_verification | Citation verification |
| graph.py | 107–123 | build_graph | Graph orchestration |
| run.py | 1–12 | imports | Persistence & execution |
| run.py | 15–22 | checkpoint | Persistence & execution |
| run.py | 25–61 | execute | Persistence & execution |
| run.py | 64–68 | inspect | Persistence & execution |
| run.py | 71–89 | main | Persistence & execution |
| run.py | 92–93 | execution guard | Persistence & execution |
| app.py | 1–6 | imports | User interface |
| app.py | 9–47 | main | User interface |
| app.py | 50–51 | execution guard | User interface |
| baseline-compatible.txt | 1–7 | baseline compatibility dependencies | Project setup |
| baseline_probe.py | 1–11 | imports | Usage & evaluation |
| baseline_probe.py | 14–19 | load_baseline | Usage & evaluation |
| baseline_probe.py | 22–54 | instrument | Usage & evaluation |
| baseline_probe.py | 57–78 | measure | Usage & evaluation |
| baseline_probe.py | 81–85 | main | Usage & evaluation |
| baseline_probe.py | 88–89 | execution guard | Usage & evaluation |
| evaluate.py | 1–13 | imports | Usage & evaluation |
| evaluate.py | 16–38 | QUESTIONS | Usage & evaluation |
| evaluate.py | 42–42 | URL | Usage & evaluation |
| evaluate.py | 45–49 | baseline_run | Usage & evaluation |
| evaluate.py | 52–68 | reference_index | Usage & evaluation |
| evaluate.py | 71–108 | comparable_metrics | Usage & evaluation |
| evaluate.py | 111–117 | save_records | Usage & evaluation |
| evaluate.py | 120–163 | main | Usage & evaluation |
| evaluate.py | 166–167 | execution guard | Usage & evaluation |
| summarize_results.py | 1–5 | imports | Usage & evaluation |
| summarize_results.py | 8–10 | average | Usage & evaluation |
| summarize_results.py | 13–14 | load_json | Usage & evaluation |
| summarize_results.py | 17–45 | summarize | Usage & evaluation |
| summarize_results.py | 48–53 | main | Usage & evaluation |
| summarize_results.py | 56–57 | execution guard | Usage & evaluation |
| tests/test_core.py | 1–7 | imports | Verification & tests |
| tests/test_core.py | 10–10 | TEXT | Verification & tests |
| tests/test_core.py | 13–24 | test_sources_must_be_fetched_and_exact | Search & evidence |
| tests/test_core.py | 27–31 | test_unknown_and_missing_citations | Citation verification |
| tests/test_core.py | 34–43 | test_retry_is_bounded | Provider integration |
| tests/test_core.py | 46–47 | FakeServices | Verification & tests |
| tests/test_core.py | 49–51 | FakeServices.__init__ | Verification & tests |
| tests/test_core.py | 53–54 | FakeServices.search | Verification & tests |
| tests/test_core.py | 56–67 | FakeServices.structured | Verification & tests |
| tests/test_core.py | 69–74 | FakeServices.write | Verification & tests |
| tests/test_core.py | 76–77 | FakeServices.usage_summary | Verification & tests |
| tests/test_core.py | 80–88 | test_graph_round_and_rewrite_limits | Verification & tests |
| tests/test_core.py | 91–97 | test_graph_withholds_failed_report | Verification & tests |
| tests/test_core.py | 100–103 | test_bad_length_and_direct_url_are_rejected | Citation verification |
| tests/test_core.py | 106–114 | test_sqlite_checkpoint_round_trip | Persistence & execution |
| tests/test_project.py | 1–12 | imports | Verification & tests |
| tests/test_project.py | 15–15 | BaselineModule | Verification & tests |
| tests/test_project.py | 16–21 | BaselineModule.TavilySearch | Verification & tests |
| tests/test_project.py | 23–28 | BaselineModule.ChatOpenAI | Verification & tests |
| tests/test_project.py | 30–36 | BaselineModule.build_graph | Verification & tests |
| tests/test_project.py | 39–44 | test_baseline_probe_preserves_snippet_limit_and_usage | Usage & evaluation |
| tests/test_project.py | 47–47 | Judge | Verification & tests |
| tests/test_project.py | 48–51 | Judge.structured | Verification & tests |
| tests/test_project.py | 54–61 | test_comparison_resolves_explicit_numbered_baseline | Usage & evaluation |
| tests/test_project.py | 64–67 | test_comparison_does_not_guess_source_order | Usage & evaluation |
| tests/test_project.py | 70–73 | test_counter_evidence_is_explicitly_dispatched | Research planning |
| tests/test_project.py | 76–87 | test_interrupted_run_can_resume | Persistence & execution |
| tests/test_project.py | 90–97 | test_aggregation_preserves_missing_values | Usage & evaluation |
| ci.sh | 1–5 | offline CI commands | Verification & tests |

## Indexed files

| File | Primary domain | Technical layer | SHA |
|---|---|---|---|
| .gitignore | Project setup | Configuration | 70180ba89a7bf267f45346cdcee6f2ccd251ae72 |
| pyproject.toml | Project setup | Configuration | 0b6b7fa605271f42126d4cc250d7d4eafcecc3fd |
| .env.example | Project setup | Configuration | 446d58034e5a3ae95d44774c0c1e6226726d05c3 |
| settings.py | Project setup | Configuration | 7c5f14df95f5c986afeac3f05e3a8b972d34b69e |
| react_scratch.py | ReAct fundamentals | Runtime entrypoint | 9af96de1fd220c6e2810a4b76666101c849a36dc |
| models.py | State & schemas | Runtime models | eb292b10046524db8c55fd359e68a8fc12e59a2c |
| services.py | Provider integration | Provider adapters | 5f76fdc669270a69c661f34d6d64630c5b0533fe |
| citations.py | Citation verification | Research logic | 7b639d8ac7c30b953687f1d96ca4ba8be9707ee8 |
| graph.py | Graph orchestration | Workflow | 436bf545f04a8e24299c7c5d74d6ed87b980a7cc |
| run.py | Persistence & execution | Runtime entrypoint | b991aba49d29a285bf207fc3d588180022c7c454 |
| app.py | User interface | User interface | 8ebc70fc45a6940e541ab5e4e244496424a6c375 |
| baseline-compatible.txt | Project setup | Configuration | 8e286ebf9212cca890db3c48c655c18358cbbd98 |
| baseline_probe.py | Usage & evaluation | Evaluation | dbc02f2ee9f86cae55565536065f6b8dcfa92334 |
| evaluate.py | Usage & evaluation | Evaluation | 2a7305b21437b1d8f91d310d8b38822a7939f388 |
| summarize_results.py | Usage & evaluation | Evaluation | 3751048cfc1eef68ca68910f43ffc6d23235e8a0 |
| tests/test_core.py | Verification & tests | Testing | ba13d6d89d1e5ac1d069d8c404ef49d16519d3f0 |
| tests/test_project.py | Verification & tests | Testing | 6e6acfb5e1a41976e65c0f2cea36cc877930d601 |
| ci.sh | Verification & tests | Testing | 810d0ee101a4cdfd0d0d2be29768e3eb1c1c2628 |

## Replay phases

- 01 · Project foundations: 11 coordinates
- 02 · Framework-free ReAct: 5 coordinates
- 03 · Typed research contracts: 10 coordinates
- 04 · Provider and search adapters: 11 coordinates
- 05 · Grounding and verification rules: 8 coordinates
- 06 · Deep research workflow: 14 coordinates
- 07 · Checkpointed streaming and CLI: 6 coordinates
- 08 · Streamlit interface: 3 coordinates
- 09 · Isolated baseline measurement: 7 coordinates
- 10 · Paired evaluation: 9 coordinates
- 11 · Results aggregation: 6 coordinates
- 12 · Offline verification: 28 coordinates
- 13 · CI execution: 1 coordinates

## Replay events

| Step | Event |
|---:|---|
| 1 | file:.gitignore |
| 2 | .gitignore#L1-L9 |
| 3 | file:pyproject.toml |
| 4 | pyproject.toml#L1-L15 |
| 5 | pyproject.toml#L17-L18 |
| 6 | pyproject.toml#L20-L21 |
| 7 | pyproject.toml#L23-L25 |
| 8 | file:.env.example |
| 9 | .env.example#L1-L5 |
| 10 | .env.example#L6-L13 |
| 11 | .env.example#L14-L15 |
| 12 | file:settings.py |
| 13 | settings.py#L1-L4 |
| 14 | settings.py#L7-L12 |
| 15 | settings.py#L14-L24 |
| 16 | file:react_scratch.py |
| 17 | react_scratch.py#L1-L6 |
| 18 | react_scratch.py#L9-L13 |
| 19 | react_scratch.py#L16-L44 |
| 20 | react_scratch.py#L47-L61 |
| 21 | react_scratch.py#L64-L65 |
| 22 | file:models.py |
| 23 | models.py#L1-L4 |
| 24 | models.py#L7-L9 |
| 25 | models.py#L11-L19 |
| 26 | models.py#L22-L26 |
| 27 | models.py#L29-L30 |
| 28 | models.py#L33-L35 |
| 29 | models.py#L38-L40 |
| 30 | models.py#L43-L44 |
| 31 | models.py#L47-L57 |
| 32 | models.py#L60-L61 |
| 33 | file:services.py |
| 34 | services.py#L1-L10 |
| 35 | services.py#L13-L22 |
| 36 | services.py#L25-L32 |
| 37 | services.py#L35-L51 |
| 38 | services.py#L54-L54 |
| 39 | services.py#L55-L60 |
| 40 | services.py#L62-L69 |
| 41 | services.py#L71-L80 |
| 42 | services.py#L82-L90 |
| 43 | services.py#L92-L98 |
| 44 | services.py#L100-L121 |
| 45 | file:citations.py |
| 46 | citations.py#L1-L6 |
| 47 | citations.py#L9-L9 |
| 48 | citations.py#L12-L13 |
| 49 | citations.py#L16-L28 |
| 50 | citations.py#L31-L44 |
| 51 | citations.py#L47-L57 |
| 52 | citations.py#L60-L98 |
| 53 | citations.py#L101-L104 |
| 54 | file:graph.py |
| 55 | graph.py#L1-L6 |
| 56 | graph.py#L9-L10 |
| 57 | graph.py#L13-L13 |
| 58 | graph.py#L14-L15 |
| 59 | graph.py#L17-L24 |
| 60 | graph.py#L26-L27 |
| 61 | graph.py#L29-L37 |
| 62 | graph.py#L39-L46 |
| 63 | graph.py#L48-L49 |
| 64 | graph.py#L51-L58 |
| 65 | graph.py#L60-L98 |
| 66 | graph.py#L100-L101 |
| 67 | graph.py#L103-L104 |
| 68 | graph.py#L107-L123 |
| 69 | file:run.py |
| 70 | run.py#L1-L12 |
| 71 | run.py#L15-L22 |
| 72 | run.py#L25-L61 |
| 73 | run.py#L64-L68 |
| 74 | run.py#L71-L89 |
| 75 | run.py#L92-L93 |
| 76 | file:app.py |
| 77 | app.py#L1-L6 |
| 78 | app.py#L9-L47 |
| 79 | app.py#L50-L51 |
| 80 | file:baseline-compatible.txt |
| 81 | baseline-compatible.txt#L1-L7 |
| 82 | file:baseline_probe.py |
| 83 | baseline_probe.py#L1-L11 |
| 84 | baseline_probe.py#L14-L19 |
| 85 | baseline_probe.py#L22-L54 |
| 86 | baseline_probe.py#L57-L78 |
| 87 | baseline_probe.py#L81-L85 |
| 88 | baseline_probe.py#L88-L89 |
| 89 | file:evaluate.py |
| 90 | evaluate.py#L1-L13 |
| 91 | evaluate.py#L16-L38 |
| 92 | evaluate.py#L42-L42 |
| 93 | evaluate.py#L45-L49 |
| 94 | evaluate.py#L52-L68 |
| 95 | evaluate.py#L71-L108 |
| 96 | evaluate.py#L111-L117 |
| 97 | evaluate.py#L120-L163 |
| 98 | evaluate.py#L166-L167 |
| 99 | file:summarize_results.py |
| 100 | summarize_results.py#L1-L5 |
| 101 | summarize_results.py#L8-L10 |
| 102 | summarize_results.py#L13-L14 |
| 103 | summarize_results.py#L17-L45 |
| 104 | summarize_results.py#L48-L53 |
| 105 | summarize_results.py#L56-L57 |
| 106 | file:tests/test_core.py |
| 107 | tests/test_core.py#L1-L7 |
| 108 | tests/test_core.py#L10-L10 |
| 109 | tests/test_core.py#L13-L24 |
| 110 | tests/test_core.py#L27-L31 |
| 111 | tests/test_core.py#L34-L43 |
| 112 | tests/test_core.py#L46-L47 |
| 113 | tests/test_core.py#L49-L51 |
| 114 | tests/test_core.py#L53-L54 |
| 115 | tests/test_core.py#L56-L67 |
| 116 | tests/test_core.py#L69-L74 |
| 117 | tests/test_core.py#L76-L77 |
| 118 | tests/test_core.py#L80-L88 |
| 119 | tests/test_core.py#L91-L97 |
| 120 | tests/test_core.py#L100-L103 |
| 121 | tests/test_core.py#L106-L114 |
| 122 | file:tests/test_project.py |
| 123 | tests/test_project.py#L1-L12 |
| 124 | tests/test_project.py#L15-L15 |
| 125 | tests/test_project.py#L16-L21 |
| 126 | tests/test_project.py#L23-L28 |
| 127 | tests/test_project.py#L30-L36 |
| 128 | tests/test_project.py#L39-L44 |
| 129 | tests/test_project.py#L47-L47 |
| 130 | tests/test_project.py#L48-L51 |
| 131 | tests/test_project.py#L54-L61 |
| 132 | tests/test_project.py#L64-L67 |
| 133 | tests/test_project.py#L70-L73 |
| 134 | tests/test_project.py#L76-L87 |
| 135 | tests/test_project.py#L90-L97 |
| 136 | file:ci.sh |
| 137 | ci.sh#L1-L5 |

## Static relationship evidence

- react_scratch.py#L64-L65 → react_scratch.py#L47-L61: react_scratch.py:65 main() → react_scratch.py:47-61 (main) (static reference)
- run.py#L92-L93 → run.py#L71-L89: run.py:93 main() → run.py:71-89 (main) (static reference)
- app.py#L50-L51 → app.py#L9-L47: app.py:51 main() → app.py:9-47 (main) (static reference)
- react_scratch.py#L16-L44 → react_scratch.py#L9-L13: react_scratch.py:22 response = client.chat.completions.create(model=model, messages=messages, tools=TOOLS) → react_scratch.py:9-13 (TOOLS) (static reference)
- react_scratch.py#L47-L61 → react_scratch.py#L16-L44: react_scratch.py:61 print(react(args.question, OpenAI(max_retries=2, timeout=60), search, model)) → react_scratch.py:16-44 (react) (static reference)
- react_scratch.py#L47-L61 → settings.py#L14-L24: react_scratch.py:51 settings = Settings.from_env() → settings.py:14-24 (Settings.from_env) (static reference)
- models.py#L29-L30 → models.py#L22-L26: models.py:30 findings: list[Finding] = Field(max_length=4) → models.py:22-26 (Finding) (static reference)
- services.py#L35-L51 → services.py#L25-L32: services.py:41 url = canonical_url(r.get("url", "")) → services.py:25-32 (canonical_url) (static reference)
- services.py#L55-L60 → settings.py#L7-L12: services.py:55 def __init__(self, settings: Settings): → settings.py:7-12 (Settings) (static reference)
- services.py#L71-L80 → services.py#L13-L22: services.py:73 result = retry(lambda: model.invoke([ → services.py:13-22 (retry) (static reference)
- services.py#L71-L80 → services.py#L62-L69: services.py:77 self._record(result["raw"], "fast") → services.py:62-69 (Services._record) (static reference)
- services.py#L82-L90 → services.py#L13-L22: services.py:83 response = retry(lambda: self.writer.invoke([ → services.py:13-22 (retry) (static reference)
- services.py#L82-L90 → services.py#L62-L69: services.py:87 self._record(response, "llm") → services.py:62-69 (Services._record) (static reference)
- services.py#L92-L98 → services.py#L13-L22: services.py:98 return filter_results(retry(request).get("results", [])) → services.py:13-22 (retry) (static reference)
- services.py#L92-L98 → services.py#L35-L51: services.py:98 return filter_results(retry(request).get("results", [])) → services.py:35-51 (filter_results) (static reference)
- citations.py#L16-L28 → services.py#L25-L32: citations.py:20 url = canonical_url(item.url) → services.py:25-32 (canonical_url) (static reference)
- citations.py#L16-L28 → citations.py#L12-L13: citations.py:23 if not source or len(snippet) < 20 or normalize(snippet) not in normalize(source["text"]): → citations.py:12-13 (normalize) (static reference)
- citations.py#L16-L28 → models.py#L22-L26: citations.py:25 finding = Finding(sub_question=sub_question, claim=item.claim.strip(), url=url, snippet=snippet) → models.py:22-26 (Finding) (static reference)
- citations.py#L60-L98 → citations.py#L47-L57: citations.py:61 sentences = report_sentences(report) → citations.py:47-57 (report_sentences) (static reference)
- citations.py#L60-L98 → citations.py#L9-L9: citations.py:73 word_count = len(re.findall(r"\b[\w'-]+\b", CITATION.sub("", report))) → citations.py:9-9 (CITATION) (static reference)
- graph.py#L17-L24 → models.py#L7-L9: graph.py:18 plan = self.services.structured(Plan, → models.py:7-9 (Plan) (static reference)
- graph.py#L29-L37 → models.py#L29-L30: graph.py:34 extracted = self.services.structured(Extraction, → models.py:29-30 (Extraction) (static reference)
- graph.py#L39-L46 → models.py#L33-L35: graph.py:40 reflection = self.services.structured(Reflection, → models.py:33-35 (Reflection) (static reference)
- graph.py#L60-L98 → models.py#L43-L44: graph.py:64 labels = self.services.structured(FactualLabel, → models.py:43-44 (FactualLabel) (static reference)
- graph.py#L60-L98 → models.py#L38-L40: graph.py:84 verdict = self.services.structured(Support, → models.py:38-40 (Support) (static reference)
- graph.py#L17-L24 → services.py#L71-L80: graph.py:18 plan = self.services.structured(Plan, → services.py:71-80 (Services.structured) (injected production adapter)
- graph.py#L29-L37 → services.py#L71-L80: graph.py:34 extracted = self.services.structured(Extraction, → services.py:71-80 (Services.structured) (injected production adapter)
- graph.py#L39-L46 → services.py#L71-L80: graph.py:40 reflection = self.services.structured(Reflection, → services.py:71-80 (Services.structured) (injected production adapter)
- graph.py#L60-L98 → services.py#L71-L80: graph.py:64 labels = self.services.structured(FactualLabel, → services.py:71-80 (Services.structured) (injected production adapter)
- graph.py#L29-L37 → services.py#L92-L98: graph.py:31 sources = self.services.search(question) → services.py:92-98 (Services.search) (injected production adapter)
- graph.py#L29-L37 → citations.py#L16-L28: graph.py:37 return {"findings": grounded_findings(extracted, sources, question)} → citations.py:16-28 (grounded_findings) (static reference)
- graph.py#L39-L46 → graph.py#L9-L10: graph.py:44 if not reflection.done and gaps and state["round"] < MAX_EXTRA_ROUNDS: → graph.py:9-10 (loop limits) (static reference)
- graph.py#L48-L49 → graph.py#L26-L27: graph.py:49 return self.dispatch(state) if state["sub_questions"] else "writer" → graph.py:26-27 (ResearchNodes.dispatch) (static reference)
- graph.py#L51-L58 → citations.py#L31-L44: graph.py:52 sources = number_sources(state["findings"]) → citations.py:31-44 (number_sources) (static reference)
- graph.py#L51-L58 → services.py#L82-L90: graph.py:55 draft = self.services.write( → services.py:82-90 (Services.write) (injected production adapter)
- graph.py#L60-L98 → citations.py#L47-L57: graph.py:62 sentences = report_sentences(draft) → citations.py:47-57 (report_sentences) (static reference)
- graph.py#L60-L98 → citations.py#L60-L98: graph.py:69 errors, cited, metrics = inspect_report(draft, sources, labels.factual_indices) → citations.py:60-98 (inspect_report) (static reference)
- graph.py#L60-L98 → citations.py#L9-L9: graph.py:73 refs = CITATION.findall(sentence) → citations.py:9-9 (CITATION) (static reference)
- graph.py#L60-L98 → citations.py#L101-L104: graph.py:98 return {"verdict": "passed", "errors": [], "report": draft + render_sources(sources), "metrics": metrics} → citations.py:101-104 (render_sources) (static reference)
- graph.py#L103-L104 → graph.py#L9-L10: graph.py:104 return "rewrite" if state["verdict"] == "failed" and state["rewrites"] < MAX_REWRITES else END → graph.py:9-10 (loop limits) (static reference)
- graph.py#L107-L123 → graph.py#L14-L15: graph.py:108 nodes = ResearchNodes(services) → graph.py:14-15 (ResearchNodes.__init__) (static reference)
- graph.py#L107-L123 → graph.py#L17-L24: graph.py:110 g.add_node("planner", nodes.planner) → graph.py:17-24 (ResearchNodes.planner) (static reference)
- graph.py#L107-L123 → graph.py#L29-L37: graph.py:111 g.add_node("research", nodes.research) → graph.py:29-37 (ResearchNodes.research) (static reference)
- graph.py#L107-L123 → graph.py#L39-L46: graph.py:112 g.add_node("reflector", nodes.reflector) → graph.py:39-46 (ResearchNodes.reflector) (static reference)
- graph.py#L107-L123 → graph.py#L51-L58: graph.py:113 g.add_node("writer", nodes.writer) → graph.py:51-58 (ResearchNodes.writer) (static reference)
- graph.py#L107-L123 → graph.py#L60-L98: graph.py:114 g.add_node("verify", nodes.verifier) → graph.py:60-98 (ResearchNodes.verifier) (static reference)
- graph.py#L107-L123 → graph.py#L100-L101: graph.py:115 g.add_node("rewrite", nodes.rewrite) → graph.py:100-101 (ResearchNodes.rewrite) (static reference)
- graph.py#L107-L123 → graph.py#L26-L27: graph.py:117 g.add_conditional_edges("planner", nodes.dispatch, ["research"]) → graph.py:26-27 (ResearchNodes.dispatch) (static reference)
- graph.py#L107-L123 → graph.py#L48-L49: graph.py:119 g.add_conditional_edges("reflector", nodes.after_reflection, ["research", "writer"]) → graph.py:48-49 (ResearchNodes.after_reflection) (static reference)
- graph.py#L107-L123 → graph.py#L103-L104: graph.py:121 g.add_conditional_edges("verify", nodes.after_verification, ["rewrite", END]) → graph.py:103-104 (ResearchNodes.after_verification) (static reference)
- run.py#L25-L61 → graph.py#L107-L123: run.py:27 graph = build_graph(services, saver) → graph.py:107-123 (build_graph) (static reference)
- run.py#L64-L68 → graph.py#L107-L123: run.py:65 state = build_graph(services, saver).get_state({"configurable": {"thread_id": thread_id}}) → graph.py:107-123 (build_graph) (static reference)
- run.py#L25-L61 → services.py#L100-L121: run.py:60 metrics = {**state.get("metrics", {}), **services.usage_summary(), "latency_seconds": round(time.perf_counter() - start, 3), "resumed_partial_usage": resume} → services.py:100-121 (Services.usage_summary) (injected production adapter)
- run.py#L71-L89 → run.py#L15-L22: run.py:82 with checkpoint(args.db) as saver: → run.py:15-22 (checkpoint) (static reference)
- run.py#L71-L89 → run.py#L25-L61: run.py:88 result = execute(args.question, services, saver, tid, args.resume, lambda m: print(m, flush=True)) → run.py:25-61 (execute) (static reference)
- run.py#L71-L89 → run.py#L64-L68: run.py:84 result = inspect(services, saver, args.thread_id) → run.py:64-68 (inspect) (static reference)
- run.py#L71-L89 → settings.py#L14-L24: run.py:81 services = Services(Settings.from_env()) → settings.py:14-24 (Settings.from_env) (static reference)
- run.py#L71-L89 → services.py#L55-L60: run.py:81 services = Services(Settings.from_env()) → services.py:55-60 (Services.__init__) (static reference)
- app.py#L9-L47 → run.py#L15-L22: app.py:29 with checkpoint("research.sqlite") as saver: → run.py:15-22 (checkpoint) (static reference)
- app.py#L9-L47 → run.py#L25-L61: app.py:30 st.session_state["research_result"] = execute(question, Services(Settings.from_env()), saver, tid, resume, progress) → run.py:25-61 (execute) (static reference)
- app.py#L9-L47 → services.py#L55-L60: app.py:30 st.session_state["research_result"] = execute(question, Services(Settings.from_env()), saver, tid, resume, progress) → services.py:55-60 (Services.__init__) (static reference)
- app.py#L9-L47 → settings.py#L14-L24: app.py:30 st.session_state["research_result"] = execute(question, Services(Settings.from_env()), saver, tid, resume, progress) → settings.py:14-24 (Settings.from_env) (static reference)
- tests/test_core.py#L13-L24 → services.py#L35-L51: tests/test_core.py:14 sources = filter_results([{"url": "https://example.org/p#part", "title": "Study", "raw_content": TEXT * 3}, → services.py:35-51 (filter_results) (static reference)
- tests/test_core.py#L13-L24 → citations.py#L16-L28: tests/test_core.py:22 findings = grounded_findings(items, sources, "q") → citations.py:16-28 (grounded_findings) (static reference)
- tests/test_core.py#L13-L24 → citations.py#L31-L44: tests/test_core.py:24 assert list(number_sources(findings)) == ["1"] → citations.py:31-44 (number_sources) (static reference)
- tests/test_core.py#L27-L31 → citations.py#L60-L98: tests/test_core.py:28 errors, _, metrics = inspect_report("## Summary\nA claim [99].\n\nAnother claim.\n\n## What we don't know\n", {"1": {}}) → citations.py:60-98 (inspect_report) (static reference)
- tests/test_core.py#L34-L43 → services.py#L13-L22: tests/test_core.py:40 retry(fail, sleep=lambda _: None) → services.py:13-22 (retry) (static reference)
- tests/test_core.py#L100-L103 → citations.py#L60-L98: tests/test_core.py:101 errors, _, _ = inspect_report("## Summary\nSee https://invented.example [1].\n\n## Key Findings\nA claim [1].\n\n## What we don't know\n", {"1": {}}) → citations.py:60-98 (inspect_report) (static reference)
- tests/test_core.py#L80-L88 → run.py#L15-L22: tests/test_core.py:82 with checkpoint() as saver: → run.py:15-22 (checkpoint) (static reference)
- tests/test_core.py#L80-L88 → run.py#L25-L61: tests/test_core.py:83 result = execute("Question?", services, saver) → run.py:25-61 (execute) (static reference)
- tests/test_core.py#L80-L88 → tests/test_core.py#L49-L51: tests/test_core.py:81 services = FakeServices() → tests/test_core.py:49-51 (FakeServices.__init__) (static reference)
- tests/test_core.py#L91-L97 → run.py#L15-L22: tests/test_core.py:93 with checkpoint() as saver: → run.py:15-22 (checkpoint) (static reference)
- tests/test_core.py#L91-L97 → run.py#L25-L61: tests/test_core.py:94 result = execute("Question?", services, saver) → run.py:25-61 (execute) (static reference)
- tests/test_core.py#L91-L97 → tests/test_core.py#L49-L51: tests/test_core.py:92 services = FakeServices(always_fail=True) → tests/test_core.py:49-51 (FakeServices.__init__) (static reference)
- tests/test_core.py#L106-L114 → run.py#L15-L22: tests/test_core.py:109 with checkpoint(db) as saver: → run.py:15-22 (checkpoint) (static reference)
- tests/test_core.py#L106-L114 → run.py#L25-L61: tests/test_core.py:110 result = execute("Question?", FakeServices(), saver, thread_id="offline-test") → run.py:25-61 (execute) (static reference)
- tests/test_core.py#L106-L114 → tests/test_core.py#L49-L51: tests/test_core.py:110 result = execute("Question?", FakeServices(), saver, thread_id="offline-test") → tests/test_core.py:49-51 (FakeServices.__init__) (static reference)
- tests/test_core.py#L13-L24 → tests/test_core.py#L10-L10: tests/test_core.py:14 sources = filter_results([{"url": "https://example.org/p#part", "title": "Study", "raw_content": TEXT * 3}, → tests/test_core.py:10-10 (TEXT) (static reference)
- tests/test_core.py#L53-L54 → tests/test_core.py#L10-L10: tests/test_core.py:54 return [{"url": "https://example.org/p", "title": "Study", "text": TEXT * 3}] → tests/test_core.py:10-10 (TEXT) (static reference)
- tests/test_core.py#L56-L67 → tests/test_core.py#L10-L10: tests/test_core.py:60 return Extraction(findings=[Finding(sub_question=payload["sub_question"], claim="Improvement", url="https://example.org/p", snippet=TEXT)]) → tests/test_core.py:10-10 (TEXT) (static reference)
- react_scratch.py#L1-L6 → settings.py#L7-L12: react_scratch.py:5 imports settings.Settings (import)
- services.py#L1-L10 → settings.py#L7-L12: services.py:10 imports settings.Settings (import)
- citations.py#L1-L6 → models.py#L22-L26: citations.py:5 imports models.Finding (import)
- citations.py#L1-L6 → services.py#L25-L32: citations.py:6 imports services.canonical_url (import)
- graph.py#L1-L6 → models.py#L7-L9: graph.py:5 imports models.Plan (import)
- graph.py#L1-L6 → models.py#L29-L30: graph.py:5 imports models.Extraction (import)
- graph.py#L1-L6 → models.py#L33-L35: graph.py:5 imports models.Reflection (import)
- graph.py#L1-L6 → models.py#L38-L40: graph.py:5 imports models.Support (import)
- graph.py#L1-L6 → models.py#L43-L44: graph.py:5 imports models.FactualLabel (import)
- graph.py#L1-L6 → models.py#L47-L57: graph.py:5 imports models.ResearchState (import)
- graph.py#L1-L6 → models.py#L60-L61: graph.py:5 imports models.WorkerState (import)
- graph.py#L1-L6 → citations.py#L9-L9: graph.py:6 imports citations.CITATION (import)
- graph.py#L1-L6 → citations.py#L16-L28: graph.py:6 imports citations.grounded_findings (import)
- graph.py#L1-L6 → citations.py#L31-L44: graph.py:6 imports citations.number_sources (import)
- graph.py#L1-L6 → citations.py#L47-L57: graph.py:6 imports citations.report_sentences (import)
- graph.py#L1-L6 → citations.py#L60-L98: graph.py:6 imports citations.inspect_report (import)
- graph.py#L1-L6 → citations.py#L101-L104: graph.py:6 imports citations.render_sources (import)
- run.py#L1-L12 → settings.py#L7-L12: run.py:10 imports settings.Settings (import)
- run.py#L1-L12 → services.py#L54-L54: run.py:11 imports services.Services (import)
- run.py#L1-L12 → graph.py#L107-L123: run.py:12 imports graph.build_graph (import)
- app.py#L1-L6 → settings.py#L7-L12: app.py:4 imports settings.Settings (import)
- app.py#L1-L6 → services.py#L54-L54: app.py:5 imports services.Services (import)
- app.py#L1-L6 → run.py#L15-L22: app.py:6 imports run.checkpoint (import)
- app.py#L1-L6 → run.py#L25-L61: app.py:6 imports run.execute (import)
- evaluate.py#L1-L13 → settings.py#L7-L12: evaluate.py:9 imports settings.Settings (import)
- evaluate.py#L1-L13 → services.py#L54-L54: evaluate.py:10 imports services.Services (import)
- evaluate.py#L1-L13 → services.py#L25-L32: evaluate.py:10 imports services.canonical_url (import)
- evaluate.py#L1-L13 → models.py#L43-L44: evaluate.py:11 imports models.FactualLabel (import)
- evaluate.py#L1-L13 → models.py#L38-L40: evaluate.py:11 imports models.Support (import)
- evaluate.py#L1-L13 → citations.py#L9-L9: evaluate.py:12 imports citations.CITATION (import)
- evaluate.py#L1-L13 → citations.py#L47-L57: evaluate.py:12 imports citations.report_sentences (import)
- evaluate.py#L1-L13 → run.py#L25-L61: evaluate.py:13 imports run.execute (import)
- evaluate.py#L1-L13 → run.py#L15-L22: evaluate.py:13 imports run.checkpoint (import)
- tests/test_core.py#L1-L7 → models.py#L7-L9: tests/test_core.py:3 imports models.Plan (import)
- tests/test_core.py#L1-L7 → models.py#L22-L26: tests/test_core.py:3 imports models.Finding (import)
- tests/test_core.py#L1-L7 → models.py#L29-L30: tests/test_core.py:3 imports models.Extraction (import)
- tests/test_core.py#L1-L7 → models.py#L33-L35: tests/test_core.py:3 imports models.Reflection (import)
- tests/test_core.py#L1-L7 → models.py#L38-L40: tests/test_core.py:3 imports models.Support (import)
- tests/test_core.py#L1-L7 → models.py#L43-L44: tests/test_core.py:3 imports models.FactualLabel (import)
- tests/test_core.py#L1-L7 → services.py#L35-L51: tests/test_core.py:4 imports services.filter_results (import)
- tests/test_core.py#L1-L7 → services.py#L13-L22: tests/test_core.py:4 imports services.retry (import)
- tests/test_core.py#L1-L7 → citations.py#L16-L28: tests/test_core.py:5 imports citations.grounded_findings (import)
- tests/test_core.py#L1-L7 → citations.py#L31-L44: tests/test_core.py:5 imports citations.number_sources (import)
- tests/test_core.py#L1-L7 → citations.py#L60-L98: tests/test_core.py:5 imports citations.inspect_report (import)
- tests/test_core.py#L1-L7 → graph.py#L107-L123: tests/test_core.py:6 imports graph.build_graph (import)
- tests/test_core.py#L1-L7 → run.py#L25-L61: tests/test_core.py:7 imports run.execute (import)
- tests/test_core.py#L1-L7 → run.py#L15-L22: tests/test_core.py:7 imports run.checkpoint (import)
- tests/test_core.py#L106-L114 → run.py#L64-L68: tests/test_core.py:107 imports run.inspect (import)
- tests/test_project.py#L1-L12 → baseline_probe.py#L57-L78: tests/test_project.py:6 imports baseline_probe.measure (import)
- tests/test_project.py#L1-L12 → evaluate.py#L71-L108: tests/test_project.py:7 imports evaluate.comparable_metrics (import)
- tests/test_project.py#L1-L12 → summarize_results.py#L17-L45: tests/test_project.py:8 imports summarize_results.summarize (import)
- tests/test_project.py#L1-L12 → models.py#L43-L44: tests/test_project.py:9 imports models.FactualLabel (import)
- tests/test_project.py#L1-L12 → models.py#L38-L40: tests/test_project.py:9 imports models.Support (import)
- tests/test_project.py#L1-L12 → graph.py#L13-L13: tests/test_project.py:10 imports graph.ResearchNodes (import)
- tests/test_project.py#L1-L12 → run.py#L25-L61: tests/test_project.py:11 imports run.execute (import)
- tests/test_project.py#L1-L12 → run.py#L15-L22: tests/test_project.py:11 imports run.checkpoint (import)
- tests/test_project.py#L1-L12 → tests/test_core.py#L46-L47: tests/test_project.py:12 imports test_core.FakeServices (import)
- baseline_probe.py#L57-L78 → baseline_probe.py#L14-L19: baseline_probe.py:58 module = module or load_baseline() → baseline_probe.py:14-19 (load_baseline) (static reference)
- baseline_probe.py#L57-L78 → baseline_probe.py#L22-L54: baseline_probe.py:59 evidence, usage = instrument(module) → baseline_probe.py:22-54 (instrument) (static reference)
- baseline_probe.py#L81-L85 → baseline_probe.py#L57-L78: baseline_probe.py:85 print(json.dumps(measure(args.question), ensure_ascii=False)) → baseline_probe.py:57-78 (measure) (static reference)
- baseline_probe.py#L88-L89 → baseline_probe.py#L81-L85: baseline_probe.py:89 main() → baseline_probe.py:81-85 (main) (static reference)
- evaluate.py#L45-L49 → baseline_probe.py#L88-L89: evaluate.py:47 proc = subprocess.run([python, str(root / "baseline_probe.py"), question], cwd=root / "baseline", → baseline_probe.py:88-89 (execution guard) (subprocess entrypoint)
- evaluate.py#L52-L68 → services.py#L25-L32: evaluate.py:56 url = canonical_url(item["url"]) → services.py:25-32 (canonical_url) (static reference)
- evaluate.py#L52-L68 → evaluate.py#L42-L42: evaluate.py:63 urls = URL.findall(line) → evaluate.py:42-42 (URL) (static reference)
- evaluate.py#L71-L108 → evaluate.py#L52-L68: evaluate.py:74 by_url, mapping = reference_index(report, evidence, numbered) → evaluate.py:52-68 (reference_index) (static reference)
- evaluate.py#L71-L108 → citations.py#L47-L57: evaluate.py:73 sentences = report_sentences(report) → citations.py:47-57 (report_sentences) (static reference)
- evaluate.py#L71-L108 → citations.py#L9-L9: evaluate.py:86 numbers = CITATION.findall(sentence) → citations.py:9-9 (CITATION) (static reference)
- evaluate.py#L71-L108 → evaluate.py#L42-L42: evaluate.py:87 urls = [canonical_url(u.rstrip(".,;")) for u in URL.findall(sentence)] → evaluate.py:42-42 (URL) (static reference)
- evaluate.py#L71-L108 → models.py#L43-L44: evaluate.py:78 labels = services.structured(FactualLabel, "Return zero-based indices of factual assertions; do not omit uncited claims.", {"sentences": list(enumerate(sentences))}) → models.py:43-44 (FactualLabel) (static reference)
- evaluate.py#L71-L108 → models.py#L38-L40: evaluate.py:100 result = services.structured(Support, "Does the recorded evidence support the entire factual sentence? Return false for overgeneralization or insufficient evidence.", → models.py:38-40 (Support) (static reference)
- evaluate.py#L71-L108 → services.py#L71-L80: evaluate.py:78 labels = services.structured(FactualLabel, "Return zero-based indices of factual assertions; do not omit uncited claims.", {"sentences": list(enumerate(sentences))}) → services.py:71-80 (Services.structured) (injected production adapter)
- evaluate.py#L120-L163 → evaluate.py#L16-L38: evaluate.py:132 tasks = [(domain, q) for domain, questions in QUESTIONS.items() for q in questions][:args.limit] → evaluate.py:16-38 (QUESTIONS) (static reference)
- evaluate.py#L120-L163 → evaluate.py#L45-L49: evaluate.py:138 result = baseline_run(question, str(Path(args.baseline_python).resolve())) → evaluate.py:45-49 (baseline_run) (static reference)
- evaluate.py#L120-L163 → evaluate.py#L71-L108: evaluate.py:147 comparison = comparable_metrics(result["report"], judge, evidence, numbered) → evaluate.py:71-108 (comparable_metrics) (static reference)
- evaluate.py#L120-L163 → evaluate.py#L111-L117: evaluate.py:162 save_records(out, rows, blind, key, calibration) → evaluate.py:111-117 (save_records) (static reference)
- evaluate.py#L120-L163 → services.py#L55-L60: evaluate.py:141 services = Services(settings) → services.py:55-60 (Services.__init__) (static reference)
- evaluate.py#L120-L163 → services.py#L100-L121: evaluate.py:150 result["evaluation_usage"] = judge.usage_summary() → services.py:100-121 (Services.usage_summary) (static reference)
- evaluate.py#L120-L163 → settings.py#L14-L24: evaluate.py:130 settings = Settings.from_env() → settings.py:14-24 (Settings.from_env) (static reference)
- evaluate.py#L120-L163 → run.py#L15-L22: evaluate.py:142 with checkpoint() as saver: → run.py:15-22 (checkpoint) (static reference)
- evaluate.py#L120-L163 → run.py#L25-L61: evaluate.py:143 result = execute(question, services, saver) → run.py:25-61 (execute) (static reference)
- evaluate.py#L166-L167 → evaluate.py#L120-L163: evaluate.py:167 main() → evaluate.py:120-163 (main) (static reference)
- summarize_results.py#L17-L45 → summarize_results.py#L13-L14: summarize_results.py:18 rows = load_json(directory, "runs.json") → summarize_results.py:13-14 (load_json) (static reference)
- summarize_results.py#L17-L45 → summarize_results.py#L8-L10: summarize_results.py:34 value, n = average([r.get(group, {}).get(field) for r in rows if r["system"] == system and r["verdict"] in ("baseline", "passed")]) → summarize_results.py:8-10 (average) (static reference)
- summarize_results.py#L48-L53 → summarize_results.py#L17-L45: summarize_results.py:53 (directory / "results.md").write_text(summarize(directory), encoding="utf-8") → summarize_results.py:17-45 (summarize) (static reference)
- summarize_results.py#L56-L57 → summarize_results.py#L48-L53: summarize_results.py:57 main() → summarize_results.py:48-53 (main) (static reference)
- graph.py#L17-L24 → models.py#L11-L19: graph.py:18 plan = self.services.structured(Plan, → models.py:11-19 (Plan.validate_plan) (validated schema binding)
- graph.py#L17-L24 → models.py#L47-L57: graph.py:17 def planner(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L26-L27 → models.py#L47-L57: graph.py:26 def dispatch(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L39-L46 → models.py#L47-L57: graph.py:39 def reflector(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L48-L49 → models.py#L47-L57: graph.py:48 def after_reflection(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L51-L58 → models.py#L47-L57: graph.py:51 def writer(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L60-L98 → models.py#L47-L57: graph.py:60 def verifier(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L100-L101 → models.py#L47-L57: graph.py:100 def rewrite(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L103-L104 → models.py#L47-L57: graph.py:103 def after_verification(self, state: ResearchState): → models.py:47-57 (ResearchState) (type reference)
- graph.py#L29-L37 → models.py#L60-L61: graph.py:29 def research(self, state: WorkerState): → models.py:60-61 (WorkerState) (type reference)
- graph.py#L107-L123 → models.py#L47-L57: graph.py:109 g = StateGraph(ResearchState) → models.py:47-57 (ResearchState) (static reference)
- settings.py#L14-L24 → settings.py#L7-L12: settings.py:19 return cls( → settings.py:7-12 (Settings) (class constructor)
- tests/test_core.py#L56-L67 → models.py#L7-L9: tests/test_core.py:58 return Plan(sub_questions=["question A", "question B", "counter-evidence"], counter_evidence_index=2) → models.py:7-9 (Plan) (static reference)
- tests/test_core.py#L56-L67 → models.py#L29-L30: tests/test_core.py:60 return Extraction(findings=[Finding(sub_question=payload["sub_question"], claim="Improvement", url="https://example.org/p", snippet=TEXT)]) → models.py:29-30 (Extraction) (static reference)
- tests/test_core.py#L56-L67 → models.py#L22-L26: tests/test_core.py:60 return Extraction(findings=[Finding(sub_question=payload["sub_question"], claim="Improvement", url="https://example.org/p", snippet=TEXT)]) → models.py:22-26 (Finding) (static reference)
- tests/test_core.py#L56-L67 → models.py#L33-L35: tests/test_core.py:62 return Reflection(gaps=["remaining gap"], done=False) → models.py:33-35 (Reflection) (static reference)
- tests/test_core.py#L56-L67 → models.py#L43-L44: tests/test_core.py:64 return FactualLabel(factual_indices=[0]) → models.py:43-44 (FactualLabel) (static reference)
- tests/test_core.py#L56-L67 → models.py#L38-L40: tests/test_core.py:66 return Support(supported=True, reason="Supported") → models.py:38-40 (Support) (static reference)
- tests/test_project.py#L30-L36 → tests/test_project.py#L16-L21: tests/test_project.py:33 cls.TavilySearch(max_results=5).invoke(state["query"]) → tests/test_project.py:16-21 (BaselineModule.TavilySearch) (static reference)
- tests/test_project.py#L30-L36 → tests/test_project.py#L23-L28: tests/test_project.py:34 response = cls.ChatOpenAI().invoke([]) → tests/test_project.py:23-28 (BaselineModule.ChatOpenAI) (static reference)
- tests/test_project.py#L39-L44 → baseline_probe.py#L57-L78: tests/test_project.py:40 result = measure("Question", BaselineModule) → baseline_probe.py:57-78 (measure) (static reference)
- tests/test_project.py#L39-L44 → tests/test_project.py#L30-L36: tests/test_project.py:40 result = measure("Question", BaselineModule) → tests/test_project.py:30-36 (BaselineModule.build_graph) (injected test fixture)
- tests/test_project.py#L48-L51 → models.py#L43-L44: tests/test_project.py:50 return FactualLabel(factual_indices=list(range(len(payload["sentences"])))) → models.py:43-44 (FactualLabel) (static reference)
- tests/test_project.py#L48-L51 → models.py#L38-L40: tests/test_project.py:51 return Support(supported=True, reason="Mock evidence supports the claim") → models.py:38-40 (Support) (static reference)
- tests/test_project.py#L54-L61 → evaluate.py#L71-L108: tests/test_project.py:57 result = comparable_metrics(report, Judge(), evidence) → evaluate.py:71-108 (comparable_metrics) (static reference)
- tests/test_project.py#L64-L67 → evaluate.py#L71-L108: tests/test_project.py:65 result = comparable_metrics("A claim [1].", Judge(), [{"url": "https://example.org", "snippet": "Evidence"}]) → evaluate.py:71-108 (comparable_metrics) (static reference)
- tests/test_project.py#L70-L73 → graph.py#L17-L24: tests/test_project.py:71 plan = ResearchNodes(FakeServices()).planner({"question": "Question?"}) → graph.py:17-24 (ResearchNodes.planner) (static reference)
- tests/test_project.py#L70-L73 → graph.py#L14-L15: tests/test_project.py:71 plan = ResearchNodes(FakeServices()).planner({"question": "Question?"}) → graph.py:14-15 (ResearchNodes.__init__) (static reference)
- tests/test_project.py#L76-L87 → run.py#L15-L22: tests/test_project.py:81 with checkpoint(db) as saver: → run.py:15-22 (checkpoint) (static reference)
- tests/test_project.py#L76-L87 → run.py#L25-L61: tests/test_project.py:83 execute("Question?", FakeServices(), saver, thread_id="resume-test", progress=interrupt) → run.py:25-61 (execute) (static reference)
- tests/test_project.py#L90-L97 → summarize_results.py#L17-L45: tests/test_project.py:95 report = summarize(tmp_path) → summarize_results.py:17-45 (summarize) (static reference)

## Structural/procedural prerequisites

- settings.py#L1-L4 before settings.py#L7-L12: Module imports precede its definitions and executable blocks.
- settings.py#L1-L4 before settings.py#L14-L24: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before settings.py#L1-L4: Declare/install project dependencies before using them.
- react_scratch.py#L1-L6 before react_scratch.py#L9-L13: Module imports precede its definitions and executable blocks.
- react_scratch.py#L1-L6 before react_scratch.py#L16-L44: Module imports precede its definitions and executable blocks.
- react_scratch.py#L1-L6 before react_scratch.py#L47-L61: Module imports precede its definitions and executable blocks.
- react_scratch.py#L1-L6 before react_scratch.py#L64-L65: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before react_scratch.py#L1-L6: Declare/install project dependencies before using them.
- models.py#L1-L4 before models.py#L7-L9: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L11-L19: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L22-L26: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L29-L30: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L33-L35: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L38-L40: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L43-L44: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L47-L57: Module imports precede its definitions and executable blocks.
- models.py#L1-L4 before models.py#L60-L61: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before models.py#L1-L4: Declare/install project dependencies before using them.
- services.py#L1-L10 before services.py#L13-L22: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L25-L32: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L35-L51: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L54-L54: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L55-L60: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L62-L69: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L71-L80: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L82-L90: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L92-L98: Module imports precede its definitions and executable blocks.
- services.py#L1-L10 before services.py#L100-L121: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before services.py#L1-L10: Declare/install project dependencies before using them.
- citations.py#L1-L6 before citations.py#L9-L9: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L12-L13: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L16-L28: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L31-L44: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L47-L57: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L60-L98: Module imports precede its definitions and executable blocks.
- citations.py#L1-L6 before citations.py#L101-L104: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before citations.py#L1-L6: Declare/install project dependencies before using them.
- graph.py#L1-L6 before graph.py#L9-L10: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L13-L13: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L14-L15: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L17-L24: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L26-L27: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L29-L37: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L39-L46: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L48-L49: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L51-L58: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L60-L98: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L100-L101: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L103-L104: Module imports precede its definitions and executable blocks.
- graph.py#L1-L6 before graph.py#L107-L123: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before graph.py#L1-L6: Declare/install project dependencies before using them.
- run.py#L1-L12 before run.py#L15-L22: Module imports precede its definitions and executable blocks.
- run.py#L1-L12 before run.py#L25-L61: Module imports precede its definitions and executable blocks.
- run.py#L1-L12 before run.py#L64-L68: Module imports precede its definitions and executable blocks.
- run.py#L1-L12 before run.py#L71-L89: Module imports precede its definitions and executable blocks.
- run.py#L1-L12 before run.py#L92-L93: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before run.py#L1-L12: Declare/install project dependencies before using them.
- app.py#L1-L6 before app.py#L9-L47: Module imports precede its definitions and executable blocks.
- app.py#L1-L6 before app.py#L50-L51: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before app.py#L1-L6: Declare/install project dependencies before using them.
- evaluate.py#L1-L13 before evaluate.py#L16-L38: Module imports precede its definitions and executable blocks.
- evaluate.py#L1-L13 before evaluate.py#L45-L49: Module imports precede its definitions and executable blocks.
- evaluate.py#L1-L13 before evaluate.py#L71-L108: Module imports precede its definitions and executable blocks.
- evaluate.py#L1-L13 before evaluate.py#L120-L163: Module imports precede its definitions and executable blocks.
- evaluate.py#L1-L13 before evaluate.py#L166-L167: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before evaluate.py#L1-L13: Declare/install project dependencies before using them.
- tests/test_core.py#L1-L7 before tests/test_core.py#L10-L10: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L13-L24: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L27-L31: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L34-L43: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L46-L47: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L49-L51: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L53-L54: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L56-L67: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L69-L74: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L76-L77: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L80-L88: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L91-L97: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L100-L103: Module imports precede its definitions and executable blocks.
- tests/test_core.py#L1-L7 before tests/test_core.py#L106-L114: Module imports precede its definitions and executable blocks.
- pyproject.toml#L1-L15 before tests/test_core.py#L1-L7: Declare/install project dependencies before using them.
- settings.py#L7-L12 before settings.py#L14-L24: Enclosing class declaration precedes its method.
- models.py#L7-L9 before models.py#L11-L19: Enclosing class declaration precedes its method.
- services.py#L54-L54 before services.py#L55-L60: Enclosing class declaration precedes its method.
- services.py#L54-L54 before services.py#L62-L69: Enclosing class declaration precedes its method.
- services.py#L55-L60 before services.py#L62-L69: Introduce instance initialization before its consumers.
- services.py#L54-L54 before services.py#L71-L80: Enclosing class declaration precedes its method.
- services.py#L55-L60 before services.py#L71-L80: Introduce instance initialization before its consumers.
- services.py#L54-L54 before services.py#L82-L90: Enclosing class declaration precedes its method.
- services.py#L55-L60 before services.py#L82-L90: Introduce instance initialization before its consumers.
- services.py#L54-L54 before services.py#L92-L98: Enclosing class declaration precedes its method.
- services.py#L55-L60 before services.py#L92-L98: Introduce instance initialization before its consumers.
- services.py#L54-L54 before services.py#L100-L121: Enclosing class declaration precedes its method.
- services.py#L55-L60 before services.py#L100-L121: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L14-L15: Enclosing class declaration precedes its method.
- graph.py#L13-L13 before graph.py#L17-L24: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L17-L24: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L26-L27: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L26-L27: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L29-L37: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L29-L37: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L39-L46: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L39-L46: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L48-L49: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L48-L49: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L51-L58: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L51-L58: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L60-L98: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L60-L98: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L100-L101: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L100-L101: Introduce instance initialization before its consumers.
- graph.py#L13-L13 before graph.py#L103-L104: Enclosing class declaration precedes its method.
- graph.py#L14-L15 before graph.py#L103-L104: Introduce instance initialization before its consumers.
- tests/test_core.py#L46-L47 before tests/test_core.py#L49-L51: Enclosing class declaration precedes its method.
- tests/test_core.py#L46-L47 before tests/test_core.py#L53-L54: Enclosing class declaration precedes its method.
- tests/test_core.py#L49-L51 before tests/test_core.py#L53-L54: Introduce instance initialization before its consumers.
- tests/test_core.py#L46-L47 before tests/test_core.py#L56-L67: Enclosing class declaration precedes its method.
- tests/test_core.py#L49-L51 before tests/test_core.py#L56-L67: Introduce instance initialization before its consumers.
- tests/test_core.py#L46-L47 before tests/test_core.py#L69-L74: Enclosing class declaration precedes its method.
- tests/test_core.py#L49-L51 before tests/test_core.py#L69-L74: Introduce instance initialization before its consumers.
- tests/test_core.py#L46-L47 before tests/test_core.py#L76-L77: Enclosing class declaration precedes its method.
- tests/test_core.py#L49-L51 before tests/test_core.py#L76-L77: Introduce instance initialization before its consumers.
- .env.example#L1-L5 before settings.py#L14-L24: Document required environment variables before loading local configuration.
- .env.example#L6-L13 before services.py#L100-L121: Document configurable prices before usage estimates.
- citations.py#L16-L28 before citations.py#L31-L44: Validate retrieved excerpts before numbering grounded evidence.
- graph.py#L17-L24 before graph.py#L26-L27: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L26-L27 before graph.py#L29-L37: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L29-L37 before graph.py#L39-L46: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L39-L46 before graph.py#L48-L49: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L48-L49 before graph.py#L51-L58: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L51-L58 before graph.py#L60-L98: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L60-L98 before graph.py#L100-L101: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- graph.py#L100-L101 before graph.py#L103-L104: Teach the initial forward workflow before its bounded return paths; not a claim that graph execution is acyclic.
- run.py#L15-L22 before run.py#L25-L61: Introduce the saver factory before the shared runner.
- tests/test_core.py#L49-L51 before tests/test_core.py#L80-L88: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L53-L54 before tests/test_core.py#L80-L88: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L56-L67 before tests/test_core.py#L80-L88: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L69-L74 before tests/test_core.py#L80-L88: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L76-L77 before tests/test_core.py#L80-L88: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L49-L51 before tests/test_core.py#L91-L97: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L53-L54 before tests/test_core.py#L91-L97: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L56-L67 before tests/test_core.py#L91-L97: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L69-L74 before tests/test_core.py#L91-L97: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L76-L77 before tests/test_core.py#L91-L97: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L49-L51 before tests/test_core.py#L106-L114: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L53-L54 before tests/test_core.py#L106-L114: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L56-L67 before tests/test_core.py#L106-L114: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L69-L74 before tests/test_core.py#L106-L114: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L76-L77 before tests/test_core.py#L106-L114: Complete the deterministic provider fixture before the end-to-end test.
- tests/test_core.py#L1-L7 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L10-L10 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L13-L24 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L27-L31 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L34-L43 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L46-L47 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L49-L51 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L53-L54 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L56-L67 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L69-L74 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L76-L77 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L80-L88 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L91-L97 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L100-L103 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- tests/test_core.py#L106-L114 before ci.sh#L1-L5: Introduce offline tests before the script that invokes pytest.
- pyproject.toml#L1-L15 before ci.sh#L1-L5: Project and test configuration precedes CI.
- pyproject.toml#L17-L18 before ci.sh#L1-L5: Project and test configuration precedes CI.
- pyproject.toml#L20-L21 before ci.sh#L1-L5: Project and test configuration precedes CI.
- pyproject.toml#L23-L25 before ci.sh#L1-L5: Project and test configuration precedes CI.
- .gitignore#L1-L9 before ci.sh#L1-L5: Project and test configuration precedes CI.
- .env.example#L1-L5 before ci.sh#L1-L5: Project and test configuration precedes CI.
- .env.example#L6-L13 before ci.sh#L1-L5: Project and test configuration precedes CI.
- .env.example#L14-L15 before ci.sh#L1-L5: Project and test configuration precedes CI.
- settings.py#L14-L24 before react_scratch.py#L47-L61: Configure SDK credentials before running the scratch tool loop.
- react_scratch.py#L64-L65 before graph.py#L1-L6: Day 01 teaches the framework-free loop before LangGraph; pedagogical prerequisite.
- run.py#L25-L61 before app.py#L9-L47: Share the verified-report runner rather than duplicate workflow logic in UI.
- baseline_probe.py#L1-L11 before baseline_probe.py#L14-L19: Module imports precede subsequent definitions.
- baseline_probe.py#L1-L11 before baseline_probe.py#L22-L54: Module imports precede subsequent definitions.
- baseline_probe.py#L1-L11 before baseline_probe.py#L57-L78: Module imports precede subsequent definitions.
- baseline_probe.py#L1-L11 before baseline_probe.py#L81-L85: Module imports precede subsequent definitions.
- baseline_probe.py#L1-L11 before baseline_probe.py#L88-L89: Module imports precede subsequent definitions.
- pyproject.toml#L1-L15 before baseline_probe.py#L1-L11: Declare project environment before using dependencies.
- evaluate.py#L1-L13 before evaluate.py#L42-L42: Module imports precede subsequent definitions.
- evaluate.py#L1-L13 before evaluate.py#L52-L68: Module imports precede subsequent definitions.
- evaluate.py#L1-L13 before evaluate.py#L111-L117: Module imports precede subsequent definitions.
- summarize_results.py#L1-L5 before summarize_results.py#L8-L10: Module imports precede subsequent definitions.
- summarize_results.py#L1-L5 before summarize_results.py#L13-L14: Module imports precede subsequent definitions.
- summarize_results.py#L1-L5 before summarize_results.py#L17-L45: Module imports precede subsequent definitions.
- summarize_results.py#L1-L5 before summarize_results.py#L48-L53: Module imports precede subsequent definitions.
- summarize_results.py#L1-L5 before summarize_results.py#L56-L57: Module imports precede subsequent definitions.
- pyproject.toml#L1-L15 before summarize_results.py#L1-L5: Declare project environment before using dependencies.
- tests/test_project.py#L1-L12 before tests/test_project.py#L15-L15: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L16-L21: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L23-L28: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L30-L36: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L39-L44: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L47-L47: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L48-L51: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L54-L61: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L64-L67: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L70-L73: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L76-L87: Module imports precede subsequent definitions.
- tests/test_project.py#L1-L12 before tests/test_project.py#L90-L97: Module imports precede subsequent definitions.
- pyproject.toml#L1-L15 before tests/test_project.py#L1-L12: Declare project environment before using dependencies.
- tests/test_project.py#L15-L15 before tests/test_project.py#L16-L21: Enclosing class declaration precedes its members.
- tests/test_project.py#L15-L15 before tests/test_project.py#L23-L28: Enclosing class declaration precedes its members.
- tests/test_project.py#L15-L15 before tests/test_project.py#L30-L36: Enclosing class declaration precedes its members.
- tests/test_project.py#L47-L47 before tests/test_project.py#L48-L51: Enclosing class declaration precedes its members.
- baseline-compatible.txt#L1-L7 before baseline_probe.py#L14-L19: Introduce the isolated baseline compatibility environment before executing the unchanged baseline.
- .env.example#L6-L13 before baseline_probe.py#L57-L78: Define baseline token price inputs before estimating baseline cost.
- evaluate.py#L111-L117 before summarize_results.py#L13-L14: Benchmark run records are written before aggregation reads them; artifact dependency, not a direct function call.
- evaluate.py#L166-L167 before summarize_results.py#L48-L53: Complete the paired benchmark runner before introducing its summary consumer.
- services.py#L55-L60 before graph.py#L17-L24: Introduce configured model/search providers before workflow consumers.
- services.py#L55-L60 before graph.py#L29-L37: Introduce configured model/search providers before workflow consumers.
- services.py#L55-L60 before graph.py#L39-L46: Introduce configured model/search providers before workflow consumers.
- services.py#L55-L60 before graph.py#L51-L58: Introduce configured model/search providers before workflow consumers.
- services.py#L55-L60 before graph.py#L60-L98: Introduce configured model/search providers before workflow consumers.
- tests/test_project.py#L48-L51 before tests/test_project.py#L54-L61: Complete the mock evaluator before comparison tests use it.
- tests/test_project.py#L48-L51 before tests/test_project.py#L64-L67: Complete the mock evaluator before comparison tests use it.
- tests/test_core.py#L46-L47 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L49-L51 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L53-L54 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L56-L67 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L69-L74 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L76-L77 before tests/test_project.py#L70-L73: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L46-L47 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L49-L51 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L53-L54 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L56-L67 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L69-L74 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_core.py#L76-L77 before tests/test_project.py#L76-L87: Complete the offline provider fixture before tests use it.
- tests/test_project.py#L1-L12 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L15-L15 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L16-L21 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L23-L28 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L30-L36 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L39-L44 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L47-L47 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L48-L51 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L54-L61 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L64-L67 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L70-L73 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L76-L87 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
- tests/test_project.py#L90-L97 before ci.sh#L1-L5: Introduce new offline tests before the shell command invokes pytest.
