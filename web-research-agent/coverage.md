# Web Research Agent — Code Coordinate IDE

[Original pinned source](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/01-web-research-agent) · [History audit](history-audit.md) · [Project catalog](../catalog.md)

## Inventory

- Target scope: agents/01-web-research-agent; Python, YAML, dependency and environment configuration.
- 5 tracked files in scope, 4 indexed, 1 documentation exclusion. MIT license preserved separately.
- 6 functional domains, 11 code coordinates, 15 events (4 file creations + 11 block introductions).
- 85/85 nonblank source lines covered. Full functions preserved as single blocks; manually reviewed Python syntactic boundaries, not AST/compiler-complete analysis.
- 15 mapped directed references; 17 structural/procedural constraints; zero mapped ordering violations. Manifest-order baseline had 1 static-reference and 1 constraint violations. These are learning constraints, not a runtime call graph.
- 3 file switches. All 15 forward and reverse replay transitions checked. No legacy session migration needed for this new project.
- No tests tracked in this directory. No live Tavily/OpenAI calls, Python dependency installation or agent execution performed. Browser interaction and GitHub Pages deployment are not verified. External API behavior and dependency compatibility not tested.

## Functional domains

| Domain | Blocks | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 5 | 3 | 4 | Declares required libraries, API key placeholders and project metadata, then loads the local environment. |
| Research state | 1 | 0 | 1 | Defines the fields passed between research nodes and how messages accumulate. |
| Web search | 1 | 0 | 1 | Requests web results from Tavily and normalizes the returned response. |
| Report synthesis | 1 | 0 | 1 | Formats source excerpts, prompts the language model and returns the generated report. |
| Graph orchestration | 1 | 1 | 1 | Connects search and synthesis nodes in a compiled LangGraph workflow. |
| Command-line interface | 2 | 0 | 1 | Accepts a research query, runs the compiled agent and prints the report. |

## Exact source ranges

| File | Lines | Block | Functional domain |
|---|---|---|---|
| requirements.txt | 1–6 | Pinned Python dependencies | Project setup |
| .env.example | 1–2 | API key placeholders | Project setup |
| metadata.yaml | 1–11 | Agent metadata | Project setup |
| agent.py | 1–21 | Module documentation and imports | Project setup |
| agent.py | 23–23 | Load environment | Project setup |
| agent.py | 26–30 | ResearchState | Research state |
| agent.py | 33–42 | search_web | Web search |
| agent.py | 45–59 | synthesize_report | Report synthesis |
| agent.py | 62–69 | build_graph | Graph orchestration |
| agent.py | 72–85 | main | Command-line interface |
| agent.py | 88–89 | Direct execution guard | Command-line interface |

## File inventory

| File | Primary domain | Technical layer | Pinned Git blob |
|---|---|---|---|
| requirements.txt | Project setup | Configuration | 2423a984be5875ce4ef12692549bf843ae50dbdf |
| .env.example | Project setup | Configuration | 1fe82a1ceb1afddace3c7fa3816eac75b9d1b924 |
| metadata.yaml | Project setup | Project metadata | 9952819c77c5dea4623ad7edf07b75708a184e79 |
| agent.py | Graph orchestration | Agent implementation | 5fd549eb41a8d23524658e4f7427d7db51475379 |

Excluded: README.md (documentation and sample output, not implementation). Root LICENSE copied separately. Other repository projects intentionally out of scope. The single agent.py file is a mixed-domain file with one physical identity and six functional memberships. No real API keys are embedded: only upstream placeholders.

## Replay sequence

| Step | Event |
|---:|---|
| 1 | file:requirements.txt |
| 2 | requirements.txt#L1-L6 |
| 3 | file:.env.example |
| 4 | .env.example#L1-L2 |
| 5 | file:agent.py |
| 6 | agent.py#L1-L21 |
| 7 | agent.py#L23-L23 |
| 8 | agent.py#L26-L30 |
| 9 | agent.py#L33-L42 |
| 10 | agent.py#L45-L59 |
| 11 | agent.py#L62-L69 |
| 12 | agent.py#L72-L85 |
| 13 | agent.py#L88-L89 |
| 14 | file:metadata.yaml |
| 15 | metadata.yaml#L1-L11 |

## Static reference evidence

- agent.py#L1-L21 → requirements.txt#L1-L6: agent.py:16-21 imports libraries pinned in requirements.txt:1-6
- agent.py#L23-L23 → agent.py#L1-L21: agent.py:23 calls load_dotenv imported at line 16
- agent.py#L26-L30 → agent.py#L1-L21: agent.py:26-27 uses TypedDict, Annotated and add_messages from lines 14 and 21
- agent.py#L33-L42 → agent.py#L26-L30: agent.py:33 annotates ResearchState and reads state['query']; state contract at 26-30
- agent.py#L33-L42 → agent.py#L1-L21: agent.py:34 constructs TavilySearch imported at line 19
- agent.py#L45-L59 → agent.py#L26-L30: agent.py:45 annotates ResearchState; reads search_results and query and returns report/messages
- agent.py#L45-L59 → agent.py#L1-L21: agent.py:46,54-55 uses ChatOpenAI, SystemMessage and HumanMessage imported at lines 17-18
- agent.py#L62-L69 → agent.py#L1-L21: agent.py:62-68 uses StateGraph and END imported at line 20
- agent.py#L62-L69 → agent.py#L26-L30: agent.py:63 passes ResearchState to StateGraph
- agent.py#L62-L69 → agent.py#L33-L42: agent.py:64 registers search_web as the search node
- agent.py#L62-L69 → agent.py#L45-L59: agent.py:65 registers synthesize_report as the synthesize node
- agent.py#L72-L85 → agent.py#L62-L69: agent.py:79 calls build_graph()
- agent.py#L88-L89 → agent.py#L72-L85: agent.py:89 calls main()
- metadata.yaml#L1-L11 → requirements.txt#L1-L6: metadata.yaml:11 names requirements.txt
- metadata.yaml#L1-L11 → agent.py#L88-L89: metadata.yaml:10 declares agent.py as the entrypoint; agent.py:88-89 handles direct execution

## Structural and procedural constraints

- requirements.txt#L1-L6 before agent.py#L1-L21: Install pinned project dependencies before introducing imports.
- .env.example#L1-L2 before agent.py#L23-L23: Document OpenAI and Tavily environment variables before loading local .env values; example itself is not loaded.
- agent.py#L1-L21 before agent.py#L23-L23: load_dotenv import precedes invocation.
- agent.py#L23-L23 before agent.py#L26-L30: Module initialization precedes subsequent definitions and executable use.
- agent.py#L23-L23 before agent.py#L33-L42: Module initialization precedes subsequent definitions and executable use.
- agent.py#L23-L23 before agent.py#L45-L59: Module initialization precedes subsequent definitions and executable use.
- agent.py#L23-L23 before agent.py#L62-L69: Module initialization precedes subsequent definitions and executable use.
- agent.py#L23-L23 before agent.py#L72-L85: Module initialization precedes subsequent definitions and executable use.
- agent.py#L26-L30 before agent.py#L33-L42: ResearchState contract precedes annotated search node.
- agent.py#L26-L30 before agent.py#L45-L59: ResearchState contract precedes annotated synthesis node.
- agent.py#L33-L42 before agent.py#L45-L59: agent.py:67 sets search before synthesize; search returns search_results consumed at line 50 (workflow prerequisite, not direct call).
- agent.py#L33-L42 before agent.py#L62-L69: Define registered search function before assembling the graph.
- agent.py#L45-L59 before agent.py#L62-L69: Define registered synthesis function before assembling the graph.
- agent.py#L62-L69 before agent.py#L72-L85: Compile the workflow before introducing its CLI consumer.
- agent.py#L72-L85 before agent.py#L88-L89: Define main before direct execution guard.
- agent.py#L88-L89 before metadata.yaml#L1-L11: Introduce the actual executable entrypoint before its descriptive registration metadata.
- requirements.txt#L1-L6 before metadata.yaml#L1-L11: Introduce the dependency file before metadata references it.

## History-informed improvements

Both path-specific commits reviewed. Retain the corrected search normalization and explicit langchain-core dependency. Search precedes synthesis; graph assembly follows node implementations; CLI follows compilation; metadata follows entrypoint. No historical mid-commit reconstruction claimed. External library implementation and dynamic behavior are outside indexed source. No unresolved internal named references were found in this manual review. See history-audit.md.
