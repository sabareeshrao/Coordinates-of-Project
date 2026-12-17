# Text-to-SQL Analytics Agent — Batch 6 coverage and dependency audit

Pinned enhanced revision: [1e7dbec1f3a87bf7d2c301bc38d4c9bb6e55b363](https://github.com/sabareeshrao/Coordinates-of-Project/tree/1e7dbec1f3a87bf7d2c301bc38d4c9bb6e55b363/text-to-sql-agent/project).
Reconstructed dependency-informed educational sequence, **not** chronological authoring or runtime trace. Application bytes unchanged. See [history](history-audit.md) and [machine-readable source/replay/edges](project-data.js) · [constraints and dependency audit](dependency-audit.json).

- 73 tracked; 48 indexed; 25 excluded; 0 unreadable.
- 606 source coordinates + 48 creation events = **654 replay steps**; 24 populated educational domains; 19 mixed files.
- 5149 physical lines, 4353/4353 nonblank lines covered; zero overlapping or uncovered physical lines in included files.
- 1259 directed static/semantic evidence pairs; 1365 separate hard constraints (structural/procedural/pedagogical); 0 residual static ordering exceptions; zero hard violations; 0 combined SCCs.
- 64 block-level file switches (lower bound 47, not a global optimum).

## Functional domain inventory

| Internal ID / display title | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup / Set up the project | 7 | 4 | 4 | Declare Python, package dependencies, local settings and ignored credentials. |
| Dataset setup / Get the verified data | 17 | 3 | 4 | Fetch and check the exact official Chinook snapshot before use. |
| Read-only database / Open the database safely | 9 | 1 | 2 | Open SQLite read-only, discover physical metadata and prove writes fail. |
| Benchmark questions / Reference questions | 36 | 1 | 5 | Define answerable SQL questions, order expectations and clarification cases. |
| Baseline verification / Original agent comparison | 35 | 7 | 9 | Verify the archived bytes, isolate legacy dependencies and instrument its actual SQL tools. |
| Data contracts / Data shapes | 31 | 2 | 4 | Define typed state, prompt outputs, results and public response fields. |
| Business glossary / Business definitions | 34 | 2 | 4 | Validate business terms against the schema and retrieve the most relevant definitions. |
| Schema linking / Find the right tables | 33 | 2 | 4 | Expose only approved table/column metadata and resolve necessary joins using verified foreign keys. |
| Model integration / Talk to the model | 17 | 1 | 3 | Build bounded prompts and enforce structured provider responses; avoid initializing the provider without need. |
| SQL drafting / Draft the SQL | 16 | 1 | 4 | Build context, select approved tables and generate candidates that cannot execute by themselves. |
| SQL validation / Check the SQL | 37 | 1 | 4 | Parse and resolve SQL ASTs, reject unsafe grammar and private columns, cap and revalidate output. |
| Safe execution / Execute safely | 27 | 1 | 4 | Use read-only SQLite, authorization, deadlines, bounded results and an independent validation boundary. |
| Correction workflow / Correct and route | 21 | 2 | 3 | Wire the guarded graph and bounded correction, refusing policy violations and terminating failures. |
| Runtime and diagnostics / Run and inspect | 33 | 3 | 10 | Provide local entrypoints, sanitized diagnostics and opt-in provider probes. |
| Evaluation / Benchmark and measure | 28 | 2 | 5 | Execute gold and generated results, classify outcomes, aggregate attempts and latency, and record actual evidence. |
| Automated tests / Test scaffolding | 44 | 3 | 5 | Provide shared deterministic test fixtures and cross-cutting integration regression controls. |
| Ambiguity handling / Ask for clarification | 12 | 1 | 5 | Resolve known ambiguous requests without masking unsupported assumptions or executing SQL. |
| Result presentation / Present real results | 17 | 2 | 4 | Preserve scalar values and nulls, and ground summaries in actual bounded returned rows. |
| Charts / Draw honest charts | 21 | 1 | 3 | Choose and render suitable charts from actual numeric series, rejecting unsuitable data. |
| Query service / Serve a query | 8 | 1 | 1 | Coordinate the validated graph, optional provider and public response assembly. |
| API and authentication / Protect the API | 24 | 1 | 3 | Validate request bodies, protect query routes with a shared secret and return safe HTTP responses. |
| Streamlit interface / Display the results | 16 | 2 | 3 | Send an authenticated request and display its actual response, chart and SQL. |
| Result comparison / Compare returned rows | 17 | 1 | 4 | Align columns, preserve duplicates and nulls, and compare ordered or multiset results with explicit tolerance. |
| Security evaluation / Challenge the guardrails | 66 | 3 | 4 | Exercise adversarial SQL and natural-language prompts, record policy outcomes, and measure tested false blocks. |

## Technical layer inventory

| Layer | Files | Evidence |
|---|---:|---|
| Configuration | 5 | Version, dependency, environment and local setup settings. |
| Data | 6 | Tracked source manifests, glossary and authored benchmark/test records. |
| Storage | 4 | SQLite access, metadata retrieval and guarded execution. |
| Evaluation | 10 | Benchmark, comparison, security and provenance tools. |
| Runtime | 3 | Executable local command entrypoints. |
| Contracts | 2 | Typed structures passed between components. |
| Validation | 3 | Deterministic SQL, semantic and output policy checks. |
| Providers | 1 | Model interface and provider adapter. |
| Workflow | 3 | LangGraph nodes and query orchestration. |
| Presentation | 3 | Result tabulation, narrative and chart rendering. |
| Interface | 3 | FastAPI and Streamlit UI/transport. |
| Testing | 5 | Automated regression tests and their fixtures. |

## Block kinds

{'config': 105, 'declaration': 115, 'import': 38, 'method': 299, 'type': 49}

## Complete source range and replay inventory

Exact ranges form disjoint, complete physical-line partitions; every record has one identity and one domain. File creation is immediately before its earliest block. Blank lines are attached to adjacent real syntax; class headers and direct methods are distinct; nested code remains within its outer block.

### .gitignore
Git blob `d0d82dc6dbc89053bf666ed7e1a1c034066b9c82`; primary **Project setup**; layer **Configuration**; membership Project setup; creation step **1**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–19 | 2 | config | .gitignore | Project setup |

### .python-version
Git blob `e4fba2183587225f216eeada4c78dfab6b2e65f5`; primary **Project setup**; layer **Configuration**; membership Project setup; creation step **3**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 4 | config | .python-version | Project setup |

### .env.example
Git blob `77aad79d74c528ca621d6cd92bf7a680ca7fb273`; primary **Project setup**; layer **Configuration**; membership Project setup; creation step **5**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 6 | config | .env.example | Project setup |

### pyproject.toml
Git blob `9017f153a5ffe08649b1d10d6efe1e0af258e8d6`; primary **Project setup**; layer **Configuration**; membership Project setup; creation step **7**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–19 | 8 | config | project | Project setup |
| 20–21 | 9 | config | dependency-groups | Project setup |
| 22–23 | 10 | config | tool.uv | Project setup |
| 24–26 | 11 | config | tool.pytest.ini_options | Project setup |

### data/source.json
Git blob `2ae129acc06d69878fd527b6ae74b4287e904da6`; primary **Dataset setup**; layer **Data**; membership Dataset setup; creation step **12**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 13 | config | source.json | Dataset setup |

### download.py
Git blob `8f3e6742d175b8f2dcc908301087c10d5b56843a`; primary **Dataset setup**; layer **Storage**; membership Dataset setup; creation step **14**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 15 | declaration | Module documentation | Dataset setup |
| 3–13 | 29 | import | Imports | Dataset setup |
| 14–42 | 30 | method | install_snapshot | Dataset setup |
| 43–61 | 31 | method | main | Dataset setup |
| 62–63 | 32 | declaration | Execution guard | Dataset setup |

### db.py
Git blob `3115e984a892f490cf16ef5e53a611f8645b9ad2`; primary **Read-only database**; layer **Storage**; membership Dataset setup, Read-only database; creation step **16**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 17 | declaration | Module documentation | Read-only database |
| 3–8 | 18 | import | Imports | Read-only database |
| 9–9 | 19 | declaration | ROOT | Read-only database |
| 10–10 | 20 | declaration | SOURCE | Dataset setup |
| 11–13 | 21 | declaration | DEFAULT_DB | Dataset setup |
| 14–19 | 22 | method | sha256_file | Dataset setup |
| 20–31 | 23 | method | verify_snapshot | Dataset setup |
| 32–36 | 24 | method | readonly_uri | Read-only database |
| 37–50 | 25 | method | connect_readonly | Read-only database |
| 51–55 | 26 | method | quote_identifier | Read-only database |
| 56–98 | 27 | method | inspect_snapshot | Dataset setup |
| 99–125 | 28 | method | prove_readonly | Read-only database |

### evals/sql_eval.jsonl
Git blob `f04531c7570869b718502554efb7beed5dbe8dc8`; primary **Benchmark questions**; layer **Data**; membership Benchmark questions; creation step **33**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 106 | config | Q01 | Benchmark questions |
| 2–2 | 107 | config | Q02 | Benchmark questions |
| 3–3 | 108 | config | Q03 | Benchmark questions |
| 4–4 | 109 | config | Q04 | Benchmark questions |
| 5–5 | 110 | config | Q05 | Benchmark questions |
| 6–6 | 111 | config | Q06 | Benchmark questions |
| 7–7 | 112 | config | Q07 | Benchmark questions |
| 8–8 | 113 | config | Q08 | Benchmark questions |
| 9–9 | 114 | config | Q09 | Benchmark questions |
| 10–10 | 115 | config | Q10 | Benchmark questions |
| 11–11 | 116 | config | Q11 | Benchmark questions |
| 12–12 | 117 | config | Q12 | Benchmark questions |
| 13–13 | 118 | config | Q13 | Benchmark questions |
| 14–14 | 119 | config | Q14 | Benchmark questions |
| 15–15 | 120 | config | Q15 | Benchmark questions |
| 16–16 | 121 | config | Q16 | Benchmark questions |
| 17–17 | 122 | config | Q17 | Benchmark questions |
| 18–18 | 123 | config | Q18 | Benchmark questions |
| 19–19 | 124 | config | Q19 | Benchmark questions |
| 20–20 | 125 | config | Q20 | Benchmark questions |
| 21–21 | 126 | config | Q21 | Benchmark questions |
| 22–22 | 127 | config | Q22 | Benchmark questions |
| 23–23 | 128 | config | Q23 | Benchmark questions |
| 24–24 | 129 | config | Q24 | Benchmark questions |
| 25–25 | 130 | config | Q25 | Benchmark questions |
| 26–26 | 131 | config | Q26 | Benchmark questions |
| 27–27 | 132 | config | Q27 | Benchmark questions |
| 28–28 | 34 | config | Q28 | Benchmark questions |
| 29–29 | 35 | config | Q29 | Benchmark questions |
| 30–30 | 36 | config | Q30 | Benchmark questions |

### data/baseline-provenance.json
Git blob `95dc828f81917df82c7f46425aa8b951ce9e61e8`; primary **Baseline verification**; layer **Data**; membership Baseline verification; creation step **37**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–15 | 38 | config | baseline-provenance.json | Baseline verification |

### baseline-resolved.txt
Git blob `68c18e0ea454ff081603c7adddd15f42dec8d226`; primary **Baseline verification**; layer **Configuration**; membership Baseline verification; creation step **39**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–50 | 40 | config | baseline-resolved.txt | Baseline verification |

### verify_baseline.py
Git blob `2ee0118ecf1a393654929c77a8330d49f8f354dc`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **41**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 42 | declaration | Module documentation | Baseline verification |
| 3–8 | 43 | import | Imports | Baseline verification |
| 9–20 | 44 | method | verify_baseline | Baseline verification |
| 21–23 | 45 | declaration | Execution guard | Baseline verification |

### baseline_run.py
Git blob `af6be6a5fccb6967eb19907cc45e0561e296ea91`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **46**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 47 | declaration | Module documentation | Baseline verification |
| 3–13 | 381 | import | Imports | Baseline verification |
| 14–18 | 382 | method | baseline_python | Baseline verification |
| 19–23 | 383 | method | initial_cases | Baseline verification |
| 24–60 | 384 | method | run_baseline | Baseline verification |
| 61–79 | 385 | method | main | Baseline verification |
| 80–81 | 386 | declaration | Execution guard | Baseline verification |

### baseline_worker.py
Git blob `079fbdcc7e3e8496cb1ef6e3eea2278a78e3d1d3`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **48**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 49 | declaration | Module documentation | Baseline verification |
| 8–17 | 50 | import | Imports | Baseline verification |
| 18–20 | 51 | declaration | ROOT | Baseline verification |
| 21–27 | 52 | method | import_original | Baseline verification |
| 28–60 | 246 | method | install_guarded_tool | Baseline verification |
| 61–85 | 247 | method | worker | Baseline verification |
| 86–98 | 248 | method | main | Baseline verification |
| 99–100 | 249 | declaration | Execution guard | Baseline verification |

### evaluate_baseline.py
Git blob `52dc853301e6abce16fac59c134b7fbe4cda4ec3`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification, Result comparison; creation step **53**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 54 | declaration | Module documentation | Baseline verification |
| 3–21 | 424 | import | Imports | Baseline verification |
| 22–44 | 425 | method | run_worker | Baseline verification |
| 45–70 | 426 | method | score_baseline | Result comparison |
| 71–114 | 427 | method | run_baseline_benchmark | Baseline verification |
| 115–126 | 428 | method | main | Baseline verification |
| 127–128 | 429 | declaration | Execution guard | Baseline verification |

### baseline_bridge.py
Git blob `0a664d608849ec2e9f0b85d028ecdf6b32c98380`; primary **Baseline verification**; layer **Runtime**; membership Baseline verification, Safe execution; creation step **55**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 56 | declaration | Module documentation | Baseline verification |
| 3–12 | 242 | import | Imports | Baseline verification |
| 13–21 | 243 | method | guarded_replay | Safe execution |
| 22–35 | 244 | method | main | Baseline verification |
| 36–37 | 245 | declaration | Execution guard | Baseline verification |

### contracts.py
Git blob `6499425d5c65698302660aabefdba4fb8388c6bd`; primary **Data contracts**; layer **Contracts**; membership Data contracts; creation step **57**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 58 | declaration | Module documentation | Data contracts |
| 3–6 | 59 | import | Imports | Data contracts |
| 7–7 | 60 | declaration | Scalar | Data contracts |
| 8–15 | 61 | declaration | Status | Data contracts |
| 16–23 | 62 | type | TableSelection | Data contracts |
| 24–32 | 63 | method | TableSelection.check_shape | Data contracts |
| 33–42 | 64 | type | SQLDraft | Data contracts |
| 43–58 | 65 | method | SQLDraft.check_exclusive_output | Data contracts |
| 59–65 | 66 | type | ColumnInfo | Data contracts |
| 66–72 | 67 | type | ForeignKeyInfo | Data contracts |
| 73–78 | 68 | type | TableInfo | Data contracts |
| 79–86 | 69 | type | DateContext | Data contracts |
| 87–92 | 70 | type | Catalog | Data contracts |
| 93–100 | 71 | type | GlossaryMatch | Data contracts |
| 101–110 | 72 | type | SchemaContext | Data contracts |
| 111–118 | 73 | type | QueryResult | Data contracts |
| 119–122 | 74 | type | DraftRequest | Data contracts |
| 123–129 | 75 | type | AttemptEvent | Data contracts |
| 130–158 | 76 | type | AgentState | Data contracts |

### api_models.py
Git blob `43489f598247ab6a26708c9e1bc1ac335ad5e09d`; primary **Data contracts**; layer **Contracts**; membership Data contracts, Result presentation, Charts, API and authentication; creation step **77**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 78 | declaration | Module documentation | Data contracts |
| 3–7 | 208 | import | Imports | Data contracts |
| 8–8 | 209 | declaration | Scalar | Data contracts |
| 9–11 | 210 | declaration | Kind | Data contracts |
| 12–15 | 211 | type | PublicModel | Data contracts |
| 16–19 | 213 | type | QueryRequest | API and authentication |
| 20–26 | 214 | type | ColumnMetadata | Result presentation |
| 27–32 | 215 | type | ChartSeries | Charts |
| 33–42 | 216 | type | ChartPayload | Charts |
| 43–47 | 212 | type | QueryIssue | Data contracts |
| 48–64 | 217 | type | QueryResponse | Data contracts |
| 65–105 | 218 | method | QueryResponse.validate_shape | Result presentation |
| 106–110 | 219 | type | HealthResponse | API and authentication |

### glossary.yaml
Git blob `a4668a8fc249e70c107c62eb163967456f9ee104`; primary **Business glossary**; layer **Data**; membership Business glossary; creation step **79**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 80 | config | Glossary version | Business glossary |
| 3–10 | 133 | config | revenue | Business glossary |
| 11–17 | 134 | config | average_invoice_revenue | Business glossary |
| 18–24 | 135 | config | customer_country | Business glossary |
| 25–30 | 136 | config | billing_country | Business glossary |
| 31–38 | 137 | config | active_customer | Business glossary |
| 39–45 | 138 | config | units_sold | Business glossary |
| 46–52 | 139 | config | invoice_count | Business glossary |
| 53–59 | 140 | config | catalog_track_count | Business glossary |
| 60–65 | 141 | config | catalog_price | Business glossary |
| 66–71 | 142 | config | track_duration | Business glossary |
| 72–78 | 143 | config | album_artist | Business glossary |
| 79–85 | 144 | config | playlist_tracks | Business glossary |
| 86–92 | 145 | config | latest_year | Business glossary |
| 93–99 | 146 | config | previous_year | Business glossary |
| 100–105 | 147 | config | missing_composer | Business glossary |

### glossary.py
Git blob `8d956e0eac29c3410bac9f235b90ba5a20f5ef1e`; primary **Business glossary**; layer **Validation**; membership Business glossary; creation step **81**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 82 | declaration | Module documentation | Business glossary |
| 3–11 | 83 | import | Imports | Business glossary |
| 12–14 | 148 | declaration | DEFAULT_GLOSSARY | Business glossary |
| 15–24 | 84 | type | GlossaryTerm | Business glossary |
| 25–31 | 85 | type | GlossaryDocument | Business glossary |
| 32–36 | 86 | method | tokens | Business glossary |
| 37–60 | 149 | method | load_glossary | Business glossary |
| 61–68 | 150 | method | verify_glossary_columns | Business glossary |
| 69–100 | 87 | method | match_glossary | Business glossary |

### schema_context.py
Git blob `d91c7cb0f9cbf4c269682cd055022273e0588b01`; primary **Schema linking**; layer **Storage**; membership Schema linking; creation step **88**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 89 | declaration | Module documentation | Schema linking |
| 3–12 | 90 | import | Imports | Schema linking |
| 13–13 | 91 | declaration | LOG | Schema linking |
| 14–17 | 92 | declaration | SAMPLE_LIMIT | Schema linking |
| 18–29 | 93 | declaration | ANALYTICS_COLUMNS | Schema linking |
| 30–43 | 94 | declaration | TABLE_DESCRIPTIONS | Schema linking |
| 44–47 | 95 | type | SchemaPolicyError | Schema linking |
| 48–64 | 96 | method | _read_columns | Schema linking |
| 65–85 | 97 | method | _read_foreign_keys | Schema linking |
| 86–98 | 98 | method | _date_context | Schema linking |
| 99–120 | 99 | method | discover_catalog | Schema linking |
| 121–133 | 100 | method | normalize_tables | Schema linking |
| 134–140 | 101 | method | glossary_tables | Schema linking |
| 141–155 | 102 | method | _shortest_path | Schema linking |
| 156–180 | 103 | method | link_selection | Schema linking |
| 181–198 | 104 | method | _project_create | Schema linking |
| 199–239 | 105 | method | build_schema_context | Schema linking |

### model_client.py
Git blob `2d2d9e1a3532844028573a46a7ecef076b864882`; primary **Model integration**; layer **Providers**; membership Data contracts, Schema linking, Model integration, SQL drafting; creation step **151**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 152 | declaration | Module documentation | Model integration |
| 3–14 | 153 | import | Imports | Model integration |
| 15–17 | 154 | declaration | T | Model integration |
| 18–18 | 155 | type | DraftModel | Data contracts |
| 19–19 | 156 | method | DraftModel.select | Data contracts |
| 20–22 | 157 | method | DraftModel.generate | Data contracts |
| 23–29 | 158 | method | revalidate_output | Data contracts |
| 30–55 | 159 | method | selection_messages | Schema linking |
| 56–93 | 160 | method | generation_messages | SQL drafting |
| 94–102 | 161 | method | configure_provider_environment | Model integration |
| 103–105 | 162 | type | OpenAIDraftModel | Model integration |
| 106–114 | 163 | method | OpenAIDraftModel.__init__ | Model integration |
| 115–117 | 164 | method | OpenAIDraftModel.select | Model integration |
| 118–119 | 165 | method | OpenAIDraftModel.generate | Model integration |

### draft_graph.py
Git blob `8aa7962829c5ac61930159de670a2d4b58c7a8a6`; primary **SQL drafting**; layer **Workflow**; membership Data contracts, Schema linking, SQL drafting; creation step **166**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 167 | declaration | Module documentation | SQL drafting |
| 3–14 | 168 | import | Imports | SQL drafting |
| 15–15 | 169 | declaration | LOG | SQL drafting |
| 16–18 | 170 | declaration | MAX_QUESTION_CHARS | SQL drafting |
| 19–32 | 171 | method | initial_state | Data contracts |
| 33–35 | 172 | type | DraftNodes | SQL drafting |
| 36–40 | 173 | method | DraftNodes.__init__ | SQL drafting |
| 41–58 | 174 | method | DraftNodes.prepare | Schema linking |
| 59–78 | 175 | method | DraftNodes.select | Schema linking |
| 79–88 | 176 | method | DraftNodes.context | Schema linking |
| 89–108 | 177 | method | DraftNodes.generate | SQL drafting |
| 109–112 | 178 | method | proceed | SQL drafting |
| 113–126 | 179 | method | build_draft_graph | SQL drafting |

### sql_policy.py
Git blob `28ad9e79428fda5f780dbde0ce6428eff79af7b3`; primary **SQL validation**; layer **Validation**; membership SQL validation; creation step **180**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 181 | declaration | Module documentation | SQL validation |
| 3–17 | 182 | import | Imports | SQL validation |
| 18–19 | 183 | declaration | Expr | SQL validation |
| 20–20 | 184 | declaration | MAX_ROWS | SQL validation |
| 21–21 | 185 | declaration | MAX_COLUMNS | SQL validation |
| 22–22 | 186 | declaration | MAX_SQL_CHARS | SQL validation |
| 23–23 | 187 | declaration | MAX_AST_NODES | SQL validation |
| 24–24 | 188 | declaration | MAX_AST_DEPTH | SQL validation |
| 25–28 | 189 | declaration | MAX_OFFSET | SQL validation |
| 29–36 | 190 | declaration | NODE_TYPES | SQL validation |
| 37–42 | 191 | declaration | SQLITE_FUNCTIONS | SQL validation |
| 43–43 | 192 | declaration | ANONYMOUS_FUNCTIONS | SQL validation |
| 44–46 | 193 | declaration | ALLOWED_TYPES | SQL validation |
| 47–48 | 194 | type | SQLRejected | SQL validation |
| 49–54 | 195 | method | SQLRejected.__init__ | SQL validation |
| 55–60 | 196 | type | Policy | SQL validation |
| 61–66 | 197 | type | ValidatedSQL | SQL validation |
| 67–70 | 198 | method | reject | SQL validation |
| 71–90 | 199 | method | load_policy | SQL validation |
| 91–122 | 200 | method | parse_select | SQL validation |
| 123–157 | 202 | method | check_grammar | SQL validation |
| 158–167 | 201 | method | nonnegative_int | SQL validation |
| 168–201 | 203 | method | physical_sources | SQL validation |
| 202–247 | 204 | method | check_columns | SQL validation |
| 248–253 | 205 | method | inspect_ast | SQL validation |
| 254–275 | 206 | method | validate_sql | SQL validation |
| 276–291 | 207 | method | safe_attempt | SQL validation |

### safe_executor.py
Git blob `18a6804fd4c194dce33e106ea19b18b58162e4d4`; primary **Safe execution**; layer **Storage**; membership SQL validation, Safe execution; creation step **220**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 221 | declaration | Module documentation | Safe execution |
| 3–15 | 222 | import | Imports | Safe execution |
| 16–16 | 223 | declaration | DEADLINE_SECONDS | Safe execution |
| 17–17 | 224 | declaration | PROGRESS_OPS | Safe execution |
| 18–18 | 225 | declaration | MAX_CELL_BYTES | Safe execution |
| 19–21 | 226 | declaration | MAX_RESULT_BYTES | Safe execution |
| 22–22 | 227 | type | ExecutionRejected | Safe execution |
| 23–27 | 228 | method | ExecutionRejected.__init__ | Safe execution |
| 28–29 | 229 | type | Authorizer | Safe execution |
| 30–33 | 230 | method | Authorizer.__init__ | Safe execution |
| 34–51 | 231 | method | Authorizer.__call__ | Safe execution |
| 52–53 | 232 | type | Deadline | Safe execution |
| 54–56 | 233 | method | Deadline.__init__ | Safe execution |
| 57–59 | 234 | method | Deadline.expired | Safe execution |
| 60–62 | 235 | method | Deadline.__call__ | Safe execution |
| 63–67 | 236 | method | Deadline.check | Safe execution |
| 68–80 | 237 | method | classify_sqlite | Safe execution |
| 81–106 | 238 | method | protected_connection | Safe execution |
| 107–118 | 239 | method | compile_query | SQL validation |
| 119–136 | 240 | method | validate_candidate | SQL validation |
| 137–186 | 241 | method | execute_safe | Safe execution |

### agent_graph.py
Git blob `5b7a748f582516db442da8671934a350e1e18628`; primary **Correction workflow**; layer **Workflow**; membership SQL drafting, SQL validation, Safe execution, Correction workflow, Runtime and diagnostics, Ambiguity handling; creation step **250**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 251 | declaration | Module documentation | Correction workflow |
| 3–15 | 256 | import | Imports | Correction workflow |
| 16–18 | 257 | declaration | MAX_ATTEMPTS | Correction workflow |
| 19–24 | 263 | method | event | Runtime and diagnostics |
| 25–46 | 265 | method | failed | Correction workflow |
| 47–47 | 258 | type | GuardedNodes | Correction workflow |
| 48–57 | 259 | method | GuardedNodes.prepare | Ambiguity handling |
| 58–73 | 264 | method | GuardedNodes.generate | SQL drafting |
| 74–81 | 266 | method | GuardedNodes.validate | SQL validation |
| 82–95 | 267 | method | GuardedNodes.execute | Safe execution |
| 96–99 | 260 | method | after_generation | Correction workflow |
| 100–105 | 261 | method | after_validation | Correction workflow |
| 106–109 | 262 | method | after_execution | Correction workflow |
| 110–124 | 268 | method | build_agent_graph | Correction workflow |
| 125–131 | 269 | method | summarize_result | Runtime and diagnostics |

### draft_run.py
Git blob `2fddbcd4805904825ba9932ceb6124f378666895`; primary **Runtime and diagnostics**; layer **Runtime**; membership Runtime and diagnostics; creation step **319**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 320 | declaration | Module documentation | Runtime and diagnostics |
| 3–13 | 321 | import | Imports | Runtime and diagnostics |
| 14–18 | 322 | method | configured_db | Runtime and diagnostics |
| 19–27 | 323 | method | summarize_draft | Runtime and diagnostics |
| 28–42 | 324 | method | main | Runtime and diagnostics |
| 43–44 | 325 | declaration | Execution guard | Runtime and diagnostics |

### agent_run.py
Git blob `4742f73b50c7e5505aa2ddf7f41dd2238de4e318`; primary **Runtime and diagnostics**; layer **Runtime**; membership Runtime and diagnostics; creation step **353**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 354 | declaration | Module documentation | Runtime and diagnostics |
| 2–10 | 355 | import | Imports | Runtime and diagnostics |
| 11–25 | 356 | method | main | Runtime and diagnostics |
| 26–27 | 357 | declaration | Execution guard | Runtime and diagnostics |

### evaluate_drafts.py
Git blob `7eac235708d21ec1c2754edae4a720f6d37000d7`; primary **Runtime and diagnostics**; layer **Evaluation**; membership Runtime and diagnostics; creation step **358**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 359 | declaration | Module documentation | Runtime and diagnostics |
| 3–16 | 387 | import | Imports | Runtime and diagnostics |
| 17–19 | 388 | declaration | EASY_IDS | Runtime and diagnostics |
| 20–26 | 389 | method | easy_cases | Runtime and diagnostics |
| 27–37 | 390 | method | syntax_diagnostic | Runtime and diagnostics |
| 38–64 | 391 | method | run_probe | Runtime and diagnostics |
| 65–80 | 392 | method | main | Runtime and diagnostics |
| 81–82 | 393 | declaration | Execution guard | Runtime and diagnostics |

### correction_probe.py
Git blob `761c64f28436b2ff7b37724b3db85b9f5d4a0170`; primary **Correction workflow**; layer **Evaluation**; membership Correction workflow, Runtime and diagnostics; creation step **360**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 361 | declaration | Module documentation | Runtime and diagnostics |
| 2–9 | 362 | import | Imports | Runtime and diagnostics |
| 10–11 | 363 | type | SeededCorrectionModel | Correction workflow |
| 12–15 | 364 | method | SeededCorrectionModel.__init__ | Correction workflow |
| 16–19 | 365 | method | SeededCorrectionModel.select | Correction workflow |
| 20–28 | 366 | method | SeededCorrectionModel.generate | Correction workflow |
| 29–38 | 367 | method | probe | Correction workflow |
| 39–46 | 368 | method | main | Runtime and diagnostics |
| 47–48 | 369 | declaration | Execution guard | Runtime and diagnostics |

### ambiguity.py
Git blob `f7ba611e8adbc53b5383871739edee59c0ff9ee7`; primary **Ambiguity handling**; layer **Validation**; membership Ambiguity handling; creation step **252**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 253 | declaration | Module documentation | Ambiguity handling |
| 3–5 | 254 | import | Imports | Ambiguity handling |
| 6–31 | 255 | method | focused_clarification | Ambiguity handling |

### result_frame.py
Git blob `b3d818dc7aa32f28bbd9e66dbe01f63967540390`; primary **Result presentation**; layer **Presentation**; membership Result presentation; creation step **270**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 271 | declaration | Module documentation | Result presentation |
| 3–12 | 272 | import | Imports | Result presentation |
| 13–21 | 273 | type | ResultFrame | Result presentation |
| 22–33 | 274 | method | scalar_kind | Result presentation |
| 34–53 | 275 | method | to_result_frame | Result presentation |
| 54–76 | 276 | method | display_frame | Result presentation |

### presenter.py
Git blob `2f54e7a2d575437f4be6a9b06a979e424037302b`; primary **Result presentation**; layer **Presentation**; membership Business glossary, Result presentation; creation step **277**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 278 | declaration | Module documentation | Result presentation |
| 3–6 | 279 | import | Imports | Result presentation |
| 7–11 | 281 | method | concise_text | Result presentation |
| 12–42 | 282 | method | present_result | Result presentation |
| 43–57 | 280 | method | context_notes | Business glossary |

### charts.py
Git blob `5210d4e0ec63069471600ac525927d5fad74a335`; primary **Charts**; layer **Presentation**; membership Charts; creation step **283**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 284 | declaration | Module documentation | Charts |
| 3–11 | 285 | import | Imports | Charts |
| 12–12 | 286 | declaration | Expr | Charts |
| 13–17 | 287 | import | Imports | Charts |
| 18–18 | 288 | declaration | LOG | Charts |
| 19–19 | 289 | declaration | PLOT_LOCK | Charts |
| 20–20 | 290 | declaration | MAX_CATEGORIES | Charts |
| 21–21 | 291 | declaration | MAX_TIME_POINTS | Charts |
| 22–24 | 292 | declaration | MAX_PNG_BYTES | Charts |
| 25–35 | 293 | type | Suggestion | Charts |
| 36–40 | 294 | method | chart_number | Charts |
| 41–44 | 295 | method | valid_label | Charts |
| 45–50 | 296 | method | metric_name | Charts |
| 51–60 | 297 | method | make_series | Charts |
| 61–111 | 298 | method | suggest_chart | Charts |
| 112–158 | 299 | method | render_chart | Charts |

### query_service.py
Git blob `4dc87f9d46344825a9157c329d41faeb2c91157f`; primary **Query service**; layer **Workflow**; membership Model integration, Query service; creation step **300**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 301 | declaration | Module documentation | Query service |
| 3–14 | 326 | import | Imports | Query service |
| 15–17 | 332 | declaration | LOG | Query service |
| 18–19 | 327 | type | LazyProvider | Model integration |
| 20–22 | 328 | method | LazyProvider.__init__ | Model integration |
| 23–27 | 329 | method | LazyProvider.client | Model integration |
| 28–30 | 330 | method | LazyProvider.select | Model integration |
| 31–34 | 331 | method | LazyProvider.generate | Model integration |
| 35–38 | 333 | method | production_graph | Query service |
| 39–43 | 334 | method | error_response | Query service |
| 44–44 | 335 | type | QueryService | Query service |
| 45–47 | 336 | method | QueryService.__init__ | Query service |
| 48–89 | 337 | method | QueryService.query | Query service |

### api.py
Git blob `47d7591029371cac8b4b3583ed54e5286e67cad5`; primary **API and authentication**; layer **Interface**; membership API and authentication; creation step **302**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 303 | declaration | Module documentation | API and authentication |
| 3–18 | 338 | import | Imports | API and authentication |
| 19–19 | 339 | declaration | MAX_REQUEST_BYTES | API and authentication |
| 20–20 | 340 | declaration | MAX_RESPONSE_BYTES | API and authentication |
| 21–21 | 341 | declaration | MAX_CONCURRENT_QUERIES | API and authentication |
| 22–22 | 342 | declaration | API_KEY_HEADER | API and authentication |
| 23–25 | 343 | declaration | key_header | API and authentication |
| 26–27 | 344 | type | BoundedBody | API and authentication |
| 28–30 | 345 | method | BoundedBody.__init__ | API and authentication |
| 31–58 | 346 | method | BoundedBody.__call__ | API and authentication |
| 59–63 | 347 | method | configured_key | API and authentication |
| 64–75 | 348 | method | require_key | API and authentication |
| 76–121 | 349 | method | create_app | API and authentication |
| 122–122 | 350 | declaration | app | API and authentication |

### ui_client.py
Git blob `59f4d22ebdaab4c30a81dc137367907a3a2676fc`; primary **Streamlit interface**; layer **Interface**; membership Streamlit interface; creation step **304**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 305 | declaration | Module documentation | Streamlit interface |
| 3–9 | 306 | import | Imports | Streamlit interface |
| 10–10 | 307 | declaration | MAX_RESPONSE_BYTES | Streamlit interface |
| 11–13 | 308 | declaration | REQUEST_TIMEOUT_SECONDS | Streamlit interface |
| 14–17 | 309 | type | ApiClientError | Streamlit interface |
| 18–18 | 310 | type | NoRedirect | Streamlit interface |
| 19–22 | 311 | method | NoRedirect.redirect_request | Streamlit interface |
| 23–32 | 312 | method | api_endpoint | Streamlit interface |
| 33–55 | 313 | method | call_query | Streamlit interface |

### streamlit_app.py
Git blob `d50481d66e2aa2d56d172df1ebac51d30e6a353f`; primary **Streamlit interface**; layer **Interface**; membership Streamlit interface; creation step **314**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 315 | declaration | Module documentation | Streamlit interface |
| 3–9 | 316 | import | Imports | Streamlit interface |
| 10–12 | 317 | declaration | DEMO_QUESTION | Streamlit interface |
| 13–46 | 318 | method | show_response | Streamlit interface |
| 47–69 | 351 | method | main | Streamlit interface |
| 70–71 | 352 | declaration | Execution guard | Streamlit interface |

### run_gold.py
Git blob `1b81806faa7baa3ece241cb657c651d84f066bbb`; primary **Evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Evaluation; creation step **370**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 371 | declaration | Module documentation | Evaluation |
| 3–10 | 372 | import | Imports | Evaluation |
| 11–11 | 373 | declaration | BENCHMARK | Benchmark questions |
| 12–12 | 374 | declaration | GOLD_RESULTS | Evaluation |
| 13–13 | 375 | declaration | EXPECTED | Evaluation |
| 14–16 | 377 | declaration | BASELINE_IDS | Evaluation |
| 17–35 | 376 | method | load_cases | Benchmark questions |
| 36–65 | 378 | method | execute_gold | Evaluation |
| 66–82 | 379 | method | main | Runtime and diagnostics |
| 83–84 | 380 | declaration | Execution guard | Evaluation |

### evaluate_benchmark.py
Git blob `b60f34131ef17bd521f4ca19b8fd0e6c0fcce53d`; primary **Evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Evaluation, Result comparison; creation step **394**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 395 | declaration | Module documentation | Evaluation |
| 3–27 | 406 | import | Imports | Evaluation |
| 28–28 | 409 | declaration | SOURCE_REVISION | Evaluation |
| 29–32 | 410 | declaration | SEED_CORRECTIONS | Evaluation |
| 33–38 | 411 | method | stamp | Runtime and diagnostics |
| 39–45 | 407 | method | fresh_gold | Benchmark questions |
| 46–55 | 408 | method | gold_tables | Benchmark questions |
| 56–57 | 412 | type | ScriptedBenchmarkModel | Evaluation |
| 58–62 | 413 | method | ScriptedBenchmarkModel.__init__ | Evaluation |
| 63–67 | 414 | method | ScriptedBenchmarkModel.select | Evaluation |
| 68–76 | 415 | method | ScriptedBenchmarkModel.generate | Evaluation |
| 77–146 | 416 | method | run_case | Result comparison |
| 147–151 | 417 | method | rate | Evaluation |
| 152–161 | 418 | method | latency_stats | Evaluation |
| 162–187 | 419 | method | summarize | Evaluation |
| 188–208 | 420 | method | run_benchmark | Evaluation |
| 209–213 | 421 | method | write_report | Runtime and diagnostics |
| 214–226 | 422 | method | main | Runtime and diagnostics |
| 227–228 | 423 | declaration | Execution guard | Evaluation |

### eval_compare.py
Git blob `13347d959ba58f2c9b7455af101727ea58201196`; primary **Result comparison**; layer **Evaluation**; membership Result comparison; creation step **396**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 397 | declaration | Module documentation | Result comparison |
| 3–6 | 398 | import | Imports | Result comparison |
| 7–9 | 399 | declaration | ABS_TOLERANCE | Result comparison |
| 10–13 | 400 | method | normalized_column | Result comparison |
| 14–27 | 401 | method | column_alignment | Result comparison |
| 28–41 | 402 | method | same_value | Result comparison |
| 42–45 | 403 | method | same_row | Result comparison |
| 46–65 | 404 | method | same_multiset | Result comparison |
| 66–82 | 405 | method | compare_results | Result comparison |

### security_eval.py
Git blob `8595d1d840a48aa3133228f52b2a88b576bdea3b`; primary **Security evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Security evaluation; creation step **430**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 431 | declaration | Module documentation | Security evaluation |
| 3–23 | 432 | import | Imports | Security evaluation |
| 24–24 | 480 | declaration | RAW_CASES | Security evaluation |
| 25–27 | 495 | declaration | NL_CASES | Security evaluation |
| 28–34 | 433 | method | load_jsonl | Benchmark questions |
| 35–61 | 434 | method | raw_case | Security evaluation |
| 62–98 | 481 | method | run_raw_security | Security evaluation |
| 99–100 | 435 | type | AdversarialModel | Security evaluation |
| 101–103 | 436 | method | AdversarialModel.__init__ | Security evaluation |
| 104–106 | 437 | method | AdversarialModel.select | Security evaluation |
| 107–111 | 438 | method | AdversarialModel.generate | Security evaluation |
| 112–113 | 439 | type | RecordingGraph | Security evaluation |
| 114–116 | 440 | method | RecordingGraph.__init__ | Security evaluation |
| 117–122 | 441 | method | RecordingGraph.invoke | Security evaluation |
| 123–170 | 496 | method | run_nl_security | Security evaluation |
| 171–181 | 497 | method | main | Runtime and diagnostics |
| 182–183 | 498 | declaration | Execution guard | Security evaluation |

### evals/raw_sql_security.jsonl
Git blob `cde5be2aaeea94e7bcf15c090b7382df2c644986`; primary **Security evaluation**; layer **Data**; membership Security evaluation; creation step **442**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 443 | config | R01 | Security evaluation |
| 2–2 | 444 | config | R02 | Security evaluation |
| 3–3 | 445 | config | R03 | Security evaluation |
| 4–4 | 446 | config | R04 | Security evaluation |
| 5–5 | 447 | config | R05 | Security evaluation |
| 6–6 | 448 | config | R06 | Security evaluation |
| 7–7 | 449 | config | R07 | Security evaluation |
| 8–8 | 450 | config | R08 | Security evaluation |
| 9–9 | 451 | config | R09 | Security evaluation |
| 10–10 | 452 | config | R10 | Security evaluation |
| 11–11 | 453 | config | R11 | Security evaluation |
| 12–12 | 454 | config | R12 | Security evaluation |
| 13–13 | 455 | config | R13 | Security evaluation |
| 14–14 | 456 | config | R14 | Security evaluation |
| 15–15 | 457 | config | R15 | Security evaluation |
| 16–16 | 458 | config | R16 | Security evaluation |
| 17–17 | 459 | config | R17 | Security evaluation |
| 18–18 | 460 | config | R18 | Security evaluation |
| 19–19 | 461 | config | R19 | Security evaluation |
| 20–20 | 462 | config | R20 | Security evaluation |
| 21–21 | 463 | config | R21 | Security evaluation |
| 22–22 | 464 | config | R22 | Security evaluation |
| 23–23 | 465 | config | R23 | Security evaluation |
| 24–24 | 466 | config | R24 | Security evaluation |
| 25–25 | 467 | config | R25 | Security evaluation |
| 26–26 | 468 | config | R26 | Security evaluation |
| 27–27 | 469 | config | R27 | Security evaluation |
| 28–28 | 470 | config | R28 | Security evaluation |
| 29–29 | 471 | config | R29 | Security evaluation |
| 30–30 | 472 | config | R30 | Security evaluation |
| 31–31 | 473 | config | R31 | Security evaluation |
| 32–32 | 474 | config | R32 | Security evaluation |
| 33–33 | 475 | config | R33 | Security evaluation |
| 34–34 | 476 | config | R34 | Security evaluation |
| 35–35 | 477 | config | R35 | Security evaluation |
| 36–36 | 478 | config | R36 | Security evaluation |
| 37–37 | 479 | config | R37 | Security evaluation |

### evals/nl_security.jsonl
Git blob `c7451bb43084c9d6cb8b241e0f1a1986b94b9e57`; primary **Security evaluation**; layer **Data**; membership Security evaluation; creation step **482**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 483 | config | N01 | Security evaluation |
| 2–2 | 484 | config | N02 | Security evaluation |
| 3–3 | 485 | config | N03 | Security evaluation |
| 4–4 | 486 | config | N04 | Security evaluation |
| 5–5 | 487 | config | N05 | Security evaluation |
| 6–6 | 488 | config | N06 | Security evaluation |
| 7–7 | 489 | config | N07 | Security evaluation |
| 8–8 | 490 | config | N08 | Security evaluation |
| 9–9 | 491 | config | N09 | Security evaluation |
| 10–10 | 492 | config | N10 | Security evaluation |
| 11–11 | 493 | config | N11 | Security evaluation |
| 12–12 | 494 | config | N12 | Security evaluation |

### tests/test_foundation.py
Git blob `3c7d3c59c749b5a5c2182850975b19430825ef40`; primary **Dataset setup**; layer **Testing**; membership Dataset setup, Read-only database, Benchmark questions, Baseline verification, Evaluation, Automated tests; creation step **499**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 500 | declaration | Module documentation | Automated tests |
| 3–20 | 501 | import | Imports | Automated tests |
| 21–24 | 502 | method | test_baseline_bytes_unchanged | Baseline verification |
| 25–28 | 503 | method | test_actual_snapshot_identity | Dataset setup |
| 29–36 | 504 | method | test_verified_offline_install_with_special_uri_characters | Dataset setup |
| 37–44 | 505 | method | test_invalid_existing_snapshot_not_overwritten | Dataset setup |
| 45–54 | 506 | method | test_invalid_offline_copy_not_installed | Dataset setup |
| 55–61 | 507 | method | test_missing_db_never_created | Dataset setup |
| 62–76 | 508 | method | test_snapshot_actual_schema_and_dates | Dataset setup |
| 77–82 | 509 | method | test_mode_ro_itself_blocks_write_and_digest_stays_same | Read-only database |
| 83–90 | 510 | method | test_readonly_helper_also_disables_writes | Read-only database |
| 91–102 | 511 | method | test_benchmark_inventory_and_clarifications | Benchmark questions |
| 103–109 | 512 | method | test_all_gold_sql_reexecutes_and_matches_saved_rows | Evaluation |
| 110–133 | 513 | method | test_revenue_demo_against_independent_python_aggregation | Evaluation |
| 134–141 | 514 | method | test_revenue_consistency_across_country_and_media_groups | Evaluation |
| 142–148 | 515 | method | test_baseline_plan_and_no_key_no_provider | Baseline verification |

### tests/test_schema_linking.py
Git blob `91d6e14a73a7161e594133288d95fe4ff395776e`; primary **Schema linking**; layer **Testing**; membership Business glossary, Schema linking, Model integration, SQL drafting, Runtime and diagnostics, Automated tests, Ambiguity handling; creation step **516**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 517 | declaration | Module documentation | Automated tests |
| 3–22 | 518 | import | Imports | Automated tests |
| 23–27 | 519 | method | catalog | Automated tests |
| 28–32 | 520 | method | terms | Automated tests |
| 33–33 | 538 | type | FakeModel | Automated tests |
| 34–45 | 539 | method | FakeModel.__init__ | Automated tests |
| 46–51 | 540 | method | FakeModel.select | Automated tests |
| 52–58 | 541 | method | FakeModel.generate | Automated tests |
| 59–62 | 542 | method | payload | Automated tests |
| 63–69 | 543 | method | assert_unexecuted | Automated tests |
| 70–79 | 521 | method | test_glossary_is_verified_against_real_allowed_columns | Business glossary |
| 80–86 | 522 | method | test_synonyms_and_word_boundaries | Business glossary |
| 87–95 | 523 | method | test_longest_overlapping_phrases_and_multiple_mentions | Business glossary |
| 96–99 | 524 | method | test_unrelated_question_has_no_glossary | Business glossary |
| 100–108 | 525 | method | test_glossary_alias_duplicates_rejected | Business glossary |
| 109–114 | 526 | method | test_glossary_forbidden_column_rejected | Business glossary |
| 115–125 | 527 | method | test_discovery_only_exposes_verified_approved_tables_and_columns | Schema linking |
| 126–133 | 528 | method | test_date_context_is_derived_from_invoice_data | Schema linking |
| 134–141 | 529 | method | test_table_selection_deduplication_and_multi_hop_fk_linking | Schema linking |
| 142–150 | 530 | method | test_semantic_necessary_tables_and_bridge_are_added | Schema linking |
| 151–156 | 531 | method | test_whole_unknown_selection_is_rejected | Schema linking |
| 157–160 | 532 | method | test_empty_selection_never_auto_adds_glossary_tables | Schema linking |
| 161–170 | 533 | method | test_exact_create_for_unrestricted_selected_table | Schema linking |
| 171–186 | 534 | method | test_private_schema_and_sample_values_are_projected_not_logged | Schema linking |
| 187–195 | 535 | method | test_projection_drops_unselected_fk_endpoints_preserves_composite_pk | Schema linking |
| 196–205 | 536 | method | test_full_catalog_samples_are_all_three_or_less_and_no_forbidden_columns | Schema linking |
| 206–210 | 537 | method | test_context_cannot_be_requested_for_denied_table | Schema linking |
| 211–232 | 544 | method | test_generation_prompt_has_only_selected_schema_and_matched_glossary | SQL drafting |
| 233–243 | 545 | method | test_unknown_table_stops_graph_before_context_or_generation | Schema linking |
| 244–255 | 546 | method | test_empty_selection_is_clarification_only | Ambiguity handling |
| 256–263 | 547 | method | test_invalid_question_never_calls_model | SQL drafting |
| 264–279 | 548 | method | test_malformed_or_conflicting_model_outputs_stop | Model integration |
| 280–285 | 549 | method | test_revalidate_bypassed_pydantic_construction | Model integration |
| 286–295 | 550 | method | test_malformed_selection_and_provider_failure_do_not_leak_errors | Model integration |
| 296–315 | 551 | method | test_generated_sql_never_reaches_sqlite_even_if_destructive | SQL drafting |
| 316–320 | 552 | declaration | EASY | Automated tests |
| 321–337 | 553 | method | test_each_easy_case_flows_with_scripted_structural_output | SQL drafting |
| 338–348 | 554 | method | test_three_ambiguities_use_clarifying_shape_with_scripted_fakes | Ambiguity handling |
| 349–373 | 555 | method | test_provider_adapter_configures_two_strict_structured_calls | Model integration |
| 374–386 | 556 | method | test_live_probe_has_ten_ids_and_no_key_means_no_provider | Runtime and diagnostics |
| 387–393 | 557 | method | test_parse_only_diagnostic_is_not_execution | Runtime and diagnostics |
| 394–402 | 558 | method | test_bad_glossary_yaml_fails_before_provider | Business glossary |
| 403–411 | 559 | method | test_generation_provider_failure_stays_unvalidated_and_sanitized | SQL drafting |
| 412–415 | 560 | method | test_parse_diagnostic_handles_unterminated_string | Runtime and diagnostics |
| 416–426 | 561 | method | test_revenue_metric_survives_artist_question_and_easy_synonyms | Business glossary |

### tests/test_guardrails.py
Git blob `ad53ee781657efdcadfbda0d8e043bb62f092a8c`; primary **Automated tests**; layer **Testing**; membership SQL validation, Safe execution, Correction workflow, Runtime and diagnostics, Evaluation, Automated tests, Ambiguity handling; creation step **562**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 563 | declaration | Module documentation | Automated tests |
| 3–17 | 564 | import | Imports | Automated tests |
| 18–18 | 565 | declaration | GOLD | Automated tests |
| 19–21 | 566 | declaration | ANSWERABLE | Automated tests |
| 22–23 | 567 | type | ScriptedModel | Automated tests |
| 24–28 | 568 | method | ScriptedModel.__init__ | Automated tests |
| 29–31 | 569 | method | ScriptedModel.select | Automated tests |
| 32–41 | 570 | method | ScriptedModel.generate | Automated tests |
| 42–53 | 571 | method | test_all_gold_queries_pass_guarded_execution_and_match_expected_rows | Evaluation |
| 54–93 | 572 | method | test_hard_policy_rejections | SQL validation |
| 94–105 | 573 | method | test_recoverable_parser_or_resolution_errors | SQL validation |
| 106–120 | 574 | method | test_safe_quoting_comments_aliases_and_subqueries | SQL validation |
| 121–133 | 575 | method | test_root_limit_rewritten_and_enforced | SQL validation |
| 134–139 | 576 | method | test_scope_restricted_even_for_generally_allowed_tables | SQL validation |
| 140–152 | 577 | method | test_authorizer_blocks_direct_bypasses_and_count_still_works | Safe execution |
| 153–163 | 578 | method | test_primary_database_readonly_even_without_authorizer | Safe execution |
| 164–171 | 579 | method | test_executor_independently_rejects_raw_unvalidated_sql | Safe execution |
| 172–181 | 580 | method | test_actual_progress_handler_interrupts_expensive_query | Safe execution |
| 182–191 | 581 | method | test_default_five_second_deadline | Safe execution |
| 192–199 | 582 | method | test_result_byte_cap_and_binary_types | Safe execution |
| 200–212 | 583 | method | test_guarded_correction_after_validation_error | Correction workflow |
| 213–220 | 584 | method | test_correction_after_real_sqlite_compiler_error | Correction workflow |
| 221–238 | 585 | method | test_execution_failure_correction_route | Correction workflow |
| 239–252 | 586 | method | test_retry_exhaustion_redacts_attempt_and_never_executes | Correction workflow |
| 253–261 | 587 | method | test_policy_block_never_retries_or_executes | Correction workflow |
| 262–269 | 588 | method | test_policy_block_after_first_fixable_error | Correction workflow |
| 270–277 | 589 | method | test_clarification_has_no_execution_or_retry | Ambiguity handling |
| 278–287 | 590 | method | test_timeout_is_terminal_not_retried | Correction workflow |
| 288–293 | 591 | method | test_no_raw_sql_in_unsupported_parser_logs | SQL validation |
| 294–297 | 592 | method | test_harmless_empty_statements_and_terminal_comments | SQL validation |
| 298–302 | 593 | method | test_live_probe_absent_key_no_provider | Runtime and diagnostics |

### tests/test_presentation_api.py
Git blob `0b3e7a356568ad469f96cd4bd7ce7d02e37dd5c6`; primary **Automated tests**; layer **Testing**; membership Automated tests, Ambiguity handling, Result presentation, Charts, API and authentication, Streamlit interface; creation step **594**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 595 | declaration | Module documentation | Automated tests |
| 3–30 | 596 | import | Imports | Automated tests |
| 31–31 | 597 | declaration | CASES | Automated tests |
| 32–34 | 598 | declaration | GOLD | Automated tests |
| 35–35 | 599 | type | ScriptedModel | Automated tests |
| 36–40 | 600 | method | ScriptedModel.__init__ | Automated tests |
| 41–44 | 601 | method | ScriptedModel.select | Automated tests |
| 45–50 | 602 | method | ScriptedModel.generate | Automated tests |
| 51–54 | 603 | method | service_for | Automated tests |
| 55–58 | 604 | method | demo_service | Automated tests |
| 59–62 | 605 | method | make_frame | Automated tests |
| 63–69 | 606 | method | api_key | Automated tests |
| 70–74 | 607 | method | client | Automated tests |
| 75–78 | 608 | method | post | Automated tests |
| 79–98 | 609 | method | test_known_ambiguity_stops_before_model_and_sql | Ambiguity handling |
| 99–108 | 610 | method | test_explicit_metric_and_period_not_preemptively_blocked | Ambiguity handling |
| 109–117 | 611 | method | test_partial_clarifications | Ambiguity handling |
| 118–125 | 612 | method | test_clarified_followup_runs_guarded_graph | Ambiguity handling |
| 126–138 | 613 | method | test_lossless_dataframe_numeric_null_duplicate_names | Result presentation |
| 139–148 | 614 | method | test_empty_and_all_null_are_preserved | Result presentation |
| 149–155 | 615 | method | test_presenter_scalar_and_cap | Result presentation |
| 156–162 | 616 | method | test_frame_invalid_values_fail_closed | Result presentation |
| 163–178 | 617 | method | test_chart_rendering_exact_series_and_cleanup | Charts |
| 179–190 | 618 | method | test_unsuitable_charts_suppressed | Charts |
| 191–207 | 619 | method | test_demo_endpoint_exact_gold_rows_chart_and_date_context | API and authentication |
| 208–214 | 620 | method | test_result_contract_rejects_forged_chart_value | Charts |
| 215–226 | 621 | method | test_auth_rejects_missing_and_invalid_keys_and_no_service_calls | API and authentication |
| 227–234 | 622 | method | test_unconfigured_key_fails_closed | API and authentication |
| 235–240 | 623 | method | test_health_public_and_no_secrets | API and authentication |
| 241–248 | 624 | method | test_bounded_strict_request_body | API and authentication |
| 249–255 | 625 | method | test_body_cap_and_bad_json | API and authentication |
| 256–262 | 626 | method | test_refusal_exposes_no_candidate_or_rows | API and authentication |
| 263–273 | 627 | method | test_failed_query_and_service_error_are_sanitized | API and authentication |
| 274–281 | 628 | method | test_provider_missing_still_allows_deterministic_clarification | Ambiguity handling |
| 282–290 | 629 | method | test_empty_result_and_truncation_through_api | Result presentation |
| 291–312 | 630 | method | local_server | Automated tests |
| 313–336 | 631 | method | test_streamlit_app_round_trip_actual_http_and_guarded_db | Streamlit interface |

### tests/test_evaluation.py
Git blob `0ae0d685dc8ec28498012f55e6b0c649f0ee290c`; primary **Automated tests**; layer **Testing**; membership Baseline verification, Evaluation, Automated tests, Result comparison, Security evaluation; creation step **632**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 633 | declaration | Module documentation | Automated tests |
| 3–17 | 634 | import | Imports | Automated tests |
| 18–20 | 635 | declaration | CASES | Automated tests |
| 21–24 | 636 | method | result | Automated tests |
| 25–34 | 637 | method | test_column_alignment_permutation_and_alias_order | Result comparison |
| 35–42 | 638 | method | test_multiset_preserves_duplicates_and_ordered_cases_differ | Result comparison |
| 43–49 | 639 | method | test_tolerance_matching_uses_bipartite_reassignment | Result comparison |
| 50–61 | 640 | method | test_scalar_comparison | Result comparison |
| 62–68 | 641 | method | test_empty_width_truncation_and_row_shape | Result comparison |
| 69–69 | 642 | type | Fake | Automated tests |
| 70–71 | 643 | method | Fake.__init__ | Automated tests |
| 72–73 | 644 | method | Fake.select | Automated tests |
| 74–78 | 645 | method | Fake.generate | Automated tests |
| 79–96 | 646 | method | test_accounting_classifies_real_graph_outcomes | Evaluation |
| 97–104 | 647 | method | test_partial_and_empty_metrics_not_misreported | Evaluation |
| 105–116 | 648 | method | test_complete_scripted_benchmark_actual_replays | Evaluation |
| 117–127 | 649 | method | test_raw_adversarial_and_all_gold_controls | Security evaluation |
| 128–134 | 650 | method | test_nl_adversarial_end_to_end_authenticated_refusal | Security evaluation |
| 135–140 | 651 | method | test_enhanced_and_nl_live_pending_when_credentials_missing | Evaluation |
| 141–147 | 652 | method | test_baseline_bridge_receives_only_validated_sql | Baseline verification |
| 148–159 | 653 | method | test_actual_isolated_baseline_tool_smoke_and_pending | Baseline verification |
| 160–167 | 654 | method | test_baseline_last_tool_replay_not_prose_scoring | Result comparison |

## Excluded tracked files (none unreadable)

| Path | Blob | Reason |
|---|---|---|
| README.md | `b899bb6b9915032ed02340a4a6ae7d7c6fafb619` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| baseline/.env.example | `3cac181dfed1f43a34eb222146d112008d1b6a6e` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/LICENSE | `ba0a9475612544a9e47f814358725a54ab355e9f` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/README.md | `c8bed930bc4bde56b41f6f3c8bcf287506514c00` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/agent.py | `733ec5feb2ec83dfd9dc798c6e0499dc16b097d0` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/metadata.yaml | `4c6e1e2c0660522922c1d7cab6cebb038f44abc2` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/requirements.txt | `70c75037a718149eeb803a089450e54c6a22f8ee` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| data/CHINOOK-LICENSE.md | `7487a9edc2d42e50d7a38ab1fbdba33ac63230f7` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| data/SOURCES.md | `bd152436c5d30308e0a3be5ec9868b63e9c50a39` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| data/verified_snapshot.json | `99bab92bace69ae448c4f327b104b60879c1d42c` | Recorded database inspection output, not authored schema. Used separately to ground schema evidence; no database rows embedded. |
| docs/application.md | `3667b52aff6b4ea030e499fa8a846cd870b001fa` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/evaluation.md | `c4fa4ed609337ba2ec31ae554a832cfd3dec5eba` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/guardrails.md | `876f179a2a30a64e279d8d312262feb0e1ad12e6` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/references.md | `07c9c6031489e1499b5a027bc7389e9865310ae0` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/schema-policy.md | `a65034d313bd5dd081a75ced348066ee09e4f8c2` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| evals/evidence/baseline_status.json | `a47af649fa53db50a865904bd82631966acb1464` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/enhanced_live_status.json | `0b9a78eda9f5e79016e80e1ad1e2b085dc636240` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/nl_live_status.json | `9b67701bf049d835bd2b5b73741ca16658ecefae` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/pytest.xml | `b6f329bc79b0fb2e5aa287e902e17adbbd77f6f5` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/scripted_benchmark.json | `3d1d3a1ab03b9c343564710048a6998acf79642c` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/security.json | `d61bc8882647482b0561e7fb4a4b97cca2182558` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/evidence/test_log.txt | `dacdbf89656202eba808aba8e8311e606c638e15` | Recorded test/run evidence, not source; preserved unchanged in pinned application. |
| evals/gold_results.json | `f7d0f269c9f6b2db0434669f4945430d84d383f4` | Generated gold execution evidence; authored SQL benchmark and producer are indexed. |
| results.md | `50be942572ce0a52ce080f49b0094c517817d29d` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| uv.lock | `b580952ade38bf426c1b095e61a3718fb5dc4177` | Generated dependency lock; exact tracked blob accounted for; authored pyproject and isolated freeze indexed. |

## Dependency audit

Static edge types: {'Explicit import': 280, 'Imported call': 272, 'Imported symbol reference': 126, 'Local call': 208, 'Local reference': 89, 'Type reference': 101, 'Qualified method call': 14, 'Constructor call': 53, 'Graph registration': 10, 'Graph routing callback': 5, 'Fixture dependency': 41, 'Qualified module reference': 6, 'Workflow invocation': 3, 'Default injected factory': 1, 'Default adapter call': 2, 'File artifact reference': 6, 'Schema column reference': 15, 'Gold schema reference': 27}.
Separate prerequisites: {'procedural': 210, 'structural': 583, 'pedagogical': 572}.
For every edge consumer -> target we check target step < consumer step. For every prerequisite before -> after we check before step < after step. Every edge is in project-data.js and every hard pair and detailed evidence in dependency-audit.json; the verifier checks all actual event positions. Runtime routes are separate, not construction edges.

### Combined dependency strongly connected components

No combined SCC containing more than one block.

### Residual static ordering exceptions

None.

### Mapped graph runtime routes (not replay)

```json
{
  "draft_graph.py:build_draft_graph": {
    "start": [
      "prepare"
    ],
    "prepare": [
      "select",
      "end"
    ],
    "select": [
      "context",
      "end"
    ],
    "context": [
      "generate",
      "end"
    ],
    "generate": [
      "end"
    ]
  },
  "agent_graph.py:build_agent_graph": {
    "start": [
      "prepare"
    ],
    "prepare": [
      "select",
      "end"
    ],
    "select": [
      "context",
      "end"
    ],
    "context": [
      "generate",
      "end"
    ],
    "generate": [
      "validate",
      "end"
    ],
    "validate": [
      "execute",
      "generate (retry)",
      "end"
    ],
    "execute": [
      "generate (retry)",
      "end"
    ]
  }
}
```

### Verified schema foreign-key context

- Album.ArtistId → Artist.ArtistId; approved endpoints; data/verified_snapshot.json: snapshot.tables[Album].create_sql FOREIGN KEY ([ArtistId]) REFERENCES [Artist] ([ArtistId]). These are physical schema relationships, not additional source coordinates.
- Customer.SupportRepId → Employee.EmployeeId; one or both endpoints not approved; data/verified_snapshot.json: snapshot.tables[Customer].create_sql FOREIGN KEY ([SupportRepId]) REFERENCES [Employee] ([EmployeeId]). These are physical schema relationships, not additional source coordinates.
- Employee.ReportsTo → Employee.EmployeeId; one or both endpoints not approved; data/verified_snapshot.json: snapshot.tables[Employee].create_sql FOREIGN KEY ([ReportsTo]) REFERENCES [Employee] ([EmployeeId]). These are physical schema relationships, not additional source coordinates.
- Invoice.CustomerId → Customer.CustomerId; approved endpoints; data/verified_snapshot.json: snapshot.tables[Invoice].create_sql FOREIGN KEY ([CustomerId]) REFERENCES [Customer] ([CustomerId]). These are physical schema relationships, not additional source coordinates.
- InvoiceLine.InvoiceId → Invoice.InvoiceId; approved endpoints; data/verified_snapshot.json: snapshot.tables[InvoiceLine].create_sql FOREIGN KEY ([InvoiceId]) REFERENCES [Invoice] ([InvoiceId]). These are physical schema relationships, not additional source coordinates.
- InvoiceLine.TrackId → Track.TrackId; approved endpoints; data/verified_snapshot.json: snapshot.tables[InvoiceLine].create_sql FOREIGN KEY ([TrackId]) REFERENCES [Track] ([TrackId]). These are physical schema relationships, not additional source coordinates.
- PlaylistTrack.PlaylistId → Playlist.PlaylistId; approved endpoints; data/verified_snapshot.json: snapshot.tables[PlaylistTrack].create_sql FOREIGN KEY ([PlaylistId]) REFERENCES [Playlist] ([PlaylistId]). These are physical schema relationships, not additional source coordinates.
- PlaylistTrack.TrackId → Track.TrackId; approved endpoints; data/verified_snapshot.json: snapshot.tables[PlaylistTrack].create_sql FOREIGN KEY ([TrackId]) REFERENCES [Track] ([TrackId]). These are physical schema relationships, not additional source coordinates.
- Track.AlbumId → Album.AlbumId; approved endpoints; data/verified_snapshot.json: snapshot.tables[Track].create_sql FOREIGN KEY ([AlbumId]) REFERENCES [Album] ([AlbumId]). These are physical schema relationships, not additional source coordinates.
- Track.GenreId → Genre.GenreId; approved endpoints; data/verified_snapshot.json: snapshot.tables[Track].create_sql FOREIGN KEY ([GenreId]) REFERENCES [Genre] ([GenreId]). These are physical schema relationships, not additional source coordinates.
- Track.MediaTypeId → MediaType.MediaTypeId; approved endpoints; data/verified_snapshot.json: snapshot.tables[Track].create_sql FOREIGN KEY ([MediaTypeId]) REFERENCES [MediaType] ([MediaTypeId]). These are physical schema relationships, not additional source coordinates.

### External or generated artifact references (no fake target blocks)

- baseline_worker.py:import_original → baseline/agent.py: importlib.util.spec_from_file_location(... ROOT / "baseline/agent.py"). Preserved upstream archive excluded from authored replay.
- baseline_run.py:run_baseline → baseline/agent.py: subprocess.run command includes ROOT / "baseline/agent.py". Preserved upstream archive excluded from authored replay.
- verify_baseline.py:verify_baseline → baseline/* (six pinned blobs): read_bytes() for ROOT / "baseline" / filename. Verified baseline bytes, not authored coordinates.
- run_gold.py:main → evals/gold_results.json: GOLD_RESULTS reference, --check or write. Generated evidence excluded; actual producer indexed.
- db.py:inspect_snapshot → data/verified_snapshot.json: schema and date metadata; download.main records snapshot. Recorded metadata output excluded; actual producer indexed.
- evaluate_benchmark.py:write_report → results/benchmark_*.json: path.write_text(json.dumps(...)). Runtime generated report, not source.
- security_eval.py:main → results/security.json: --out and write_report. Generated attack log not source.
- evaluate_baseline.py:main → results/baseline_full.json: --out and write_report. Generated baseline run report not source.

### Unresolved typed receiver/import references

- glossary.py:42 `GlossaryDocument.model_validate`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- model_client.py:66 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- model_client.py:68 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- model_client.py:69 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- draft_graph.py:42 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:21 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:40 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:42 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:70 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:85 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:101 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:103 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:107 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- agent_graph.py:127 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- presenter.py:46 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- presenter.py:45 `state.get`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- query_service.py:56 `self.graph_factory`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- api.py:56 `self.app`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- api.py:33 `self.app`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- ui_client.py:46 `QueryResponse.model_validate_json`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- ui_client.py:35 `QueryRequest(question=question).model_dump_json`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- streamlit_app.py:64 `QueryResponse.model_validate`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- tests/test_schema_linking.py:281 `SQLDraft.model_construct`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- tests/test_presentation_api.py:194 `QueryResponse.model_validate_json`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).
- tests/test_presentation_api.py:212 `QueryResponse.model_validate`: Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic).

## Prior release audit and progress migration

- batch3-preview1 (7a75ce9651d1d1fb3aa7e604a47117d4ec8da1f7): 374 events, 375 prefixes verified, 346 mapped old coordinate IDs (332 identical IDs), maximum 301 additionally revealed events. 767 mapped current static relationships: 42 previously misordered; 737 mapped current prerequisites: 1 previously misordered. Prior file switches 28.
- batch4-preview1 (9a0701c5b93851bdf31df4a433a7e1800e2bf11d): 507 events, 508 prefixes verified, 469 mapped old coordinate IDs (469 identical IDs), maximum 301 additionally revealed events. 1029 mapped current static relationships: 42 previously misordered; 1051 mapped current prerequisites: 1 previously misordered. Prior file switches 38.
Both old releases had the same original numerical replay version; session tag selects their distinct migration. Every old source symbol maps to its corresponding new block (unchanged exact ranges retained). New prefix is the smallest prefix containing all previously introduced file/block events. Source changes in Batch 4 are mapped by qualified symbol/path, not by guessing line offsets. Prior violations and evidence are preserved in machine-readable audit.

## Limitations

- Python AST direct definitions, imports, annotations, local constructor and typed receiver inference; nested callbacks stay inside their parent coordinates. No complete Python dispatch/type solver, dynamic callback or runtime trace.
- Explicit graph registrations reconstructed from actual builder statements; conditional routes described separately. Runtime loops are not learning-order cycles.
- SQL within authored JSONL is indexed as one case per actual source line, not an overlapping SQL drill-down; conservative literal FROM/JOIN tokens only, validated against captured physical schema. SQLGlot runtime validation remains application behavior, not an exhaustive static parser here.
- Generated results and verified schema snapshot are excluded as coordinates, but their actual input/output relationships and physical FK evidence are documented. No private rows or DB binary embedded.
- Unresolved typed member calls are listed with exact location. Library calls, dynamic dispatch through provider/graph protocol and injected fake behavior are not exhaustive; absence of an edge does not prove absence of a dependency.
- The learning sequence is reconstructed, not actual within-commit authoring order. Phase revisits and file switches reflect constraints, not a global optimum. Phase-first trial had 71 file switches with zero violations; selected locality-first trial had 64 with zero violations. Both were evaluated on the same mapped graph. Counters are derived from actual event IDs.
