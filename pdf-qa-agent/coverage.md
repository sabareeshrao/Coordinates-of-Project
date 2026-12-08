# PDF Q&A Agent — Code Coordinate IDE

Series completion: **2 / 20**; upstream ID: **03**. [Pinned source](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/03-pdf-qa-agent) · [History audit](history-audit.md) · [Catalog](../catalog.md)

## Inventory and dependency audit

- 5 tracked files in the requested directory; 4 indexed; README.md excluded as documentation. Root MIT license preserved separately. Other agents excluded by scope.
- 5 domains; 10 coordinates; 14 replay events (4 file introductions); 77/77 nonblank lines covered. Manual syntactic range extraction, whole functions retained; not AST-complete analysis.
- 12 directed source references and 15 structural/procedural constraints. Baseline manifest order: 1 static and 1 procedural violations; revised replay: zero mapped violations. 3 file switches. All forward/reverse events checked; no legacy sessions for this project.
- The index is created before either question mode; single-question mode taught before interactive mode for simplicity, not because it calls interactive mode. Runtime execution branches between them. The explicit GPT-4o-mini model is configured in interactive_qa; single_question uses the index query engine defaults. Dependencies preserved exactly, not tested for install compatibility. No tracked tests, actual PDF processing, API execution or real-browser acceptance performed; Pages deployment not verified. No real API keys are included. Dynamic library calls are not exhaustively resolved.

## Domains

| Domain | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup | 5 | 3 | 4 | Declares the LlamaIndex dependencies, OpenAI API key placeholder, project metadata and environment loading. |
| Document indexing | 1 | 0 | 1 | Loads the selected PDF through a reader and builds a vector index from its documents. |
| Single-question answering | 1 | 0 | 1 | Retrieves relevant indexed material, answers one question and reports the number of referenced source nodes. |
| Conversational Q&A | 1 | 0 | 1 | Sets up a context chat engine with bounded conversation memory and accepts follow-up questions. |
| Command-line interface | 2 | 1 | 1 | Reads the PDF path and optional question, builds the index and selects the appropriate answering mode. |

## Source ranges

| File | Range | Block | Domain |
|---|---|---|---|
| requirements.txt | 1–4 | dependencies | Project setup |
| .env.example | 1–1 | API key placeholder | Project setup |
| metadata.yaml | 1–11 | Agent metadata | Project setup |
| agent.py | 1–18 | imports | Project setup |
| agent.py | 20–20 | load environment | Project setup |
| agent.py | 23–29 | build_index | Document indexing |
| agent.py | 32–50 | interactive_qa | Conversational Q&A |
| agent.py | 53–61 | single_question | Single-question answering |
| agent.py | 64–75 | main | Command-line interface |
| agent.py | 78–79 | execution guard | Command-line interface |

## Files

| File | Primary domain | Technical layer | Pinned blob |
|---|---|---|---|
| requirements.txt | Project setup | Configuration | 9e7a780dbcbcac73f2a9203868cf2be789917c24 |
| .env.example | Project setup | Configuration | 3cac181dfed1f43a34eb222146d112008d1b6a6e |
| metadata.yaml | Project setup | Project metadata | 08cd45915ede19a224469298d20ad12ed68571a8 |
| agent.py | Command-line interface | Agent implementation | f9adbda8546399dd2b2ecee73a9c82a8ba191bd0 |

## Replay

| Step | Event |
|---:|---|
| 1 | file:requirements.txt |
| 2 | requirements.txt#L1-L4 |
| 3 | file:.env.example |
| 4 | .env.example#L1-L1 |
| 5 | file:agent.py |
| 6 | agent.py#L1-L18 |
| 7 | agent.py#L20-L20 |
| 8 | agent.py#L23-L29 |
| 9 | agent.py#L53-L61 |
| 10 | agent.py#L32-L50 |
| 11 | agent.py#L64-L75 |
| 12 | agent.py#L78-L79 |
| 13 | file:metadata.yaml |
| 14 | metadata.yaml#L1-L11 |

## Static evidence

- agent.py#L1-L18 → requirements.txt#L1-L4: agent.py:15-18 imports libraries declared at requirements.txt:1-4
- agent.py#L20-L20 → agent.py#L1-L18: agent.py:20 calls load_dotenv imported at line 15
- agent.py#L23-L29 → agent.py#L1-L18: agent.py:23,25,27 uses VectorStoreIndex and SimpleDirectoryReader imported at line 16
- agent.py#L32-L50 → agent.py#L1-L18: agent.py:32-34 uses VectorStoreIndex, OpenAI and ChatMemoryBuffer imported at lines 16-18
- agent.py#L53-L61 → agent.py#L1-L18: agent.py:53 annotates index as VectorStoreIndex imported at line 16
- agent.py#L64-L75 → agent.py#L1-L18: agent.py:65 uses argparse imported at line 12
- agent.py#L64-L75 → agent.py#L23-L29: agent.py:70 calls build_index
- agent.py#L64-L75 → agent.py#L53-L61: agent.py:73 calls single_question
- agent.py#L64-L75 → agent.py#L32-L50: agent.py:75 calls interactive_qa
- agent.py#L78-L79 → agent.py#L64-L75: agent.py:79 calls main
- metadata.yaml#L1-L11 → requirements.txt#L1-L4: metadata.yaml:11 declares requirements.txt
- metadata.yaml#L1-L11 → agent.py#L78-L79: metadata.yaml:10 declares agent.py as entrypoint, whose guard is lines 78-79

## Procedural evidence

- requirements.txt#L1-L4 before agent.py#L1-L18: Declare pinned dependencies before imports.
- .env.example#L1-L1 before agent.py#L20-L20: Document required API key before loading .env; example is not itself loaded.
- agent.py#L1-L18 before agent.py#L20-L20: Import load_dotenv before calling it.
- agent.py#L20-L20 before agent.py#L23-L29: Module-level dotenv initialization precedes later definitions and execution.
- agent.py#L20-L20 before agent.py#L53-L61: Module-level dotenv initialization precedes later definitions and execution.
- agent.py#L20-L20 before agent.py#L32-L50: Module-level dotenv initialization precedes later definitions and execution.
- agent.py#L20-L20 before agent.py#L64-L75: Module-level dotenv initialization precedes later definitions and execution.
- agent.py#L23-L29 before agent.py#L53-L61: The index returned at agent.py:29 is created at line 70 and passed into the selected answer mode at 73/75. Artifact prerequisite, not direct call.
- agent.py#L23-L29 before agent.py#L32-L50: The index returned at agent.py:29 is created at line 70 and passed into the selected answer mode at 73/75. Artifact prerequisite, not direct call.
- agent.py#L23-L29 before agent.py#L64-L75: Define helper before introducing main's invocation.
- agent.py#L53-L61 before agent.py#L64-L75: Define helper before introducing main's invocation.
- agent.py#L32-L50 before agent.py#L64-L75: Define helper before introducing main's invocation.
- agent.py#L64-L75 before agent.py#L78-L79: Define main before direct invocation.
- agent.py#L78-L79 before metadata.yaml#L1-L11: Introduce the executable entrypoint before metadata registration.
- requirements.txt#L1-L4 before metadata.yaml#L1-L11: Introduce requirements before metadata references them.
