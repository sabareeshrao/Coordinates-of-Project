# Text-to-SQL Analytics Agent — V7 coverage and dependency audit

Pinned enhanced revision: [61486f4b27fe6aa173e632fc2f4d6eb421867d2f](https://github.com/sabareeshrao/Coordinates-of-Project/tree/61486f4b27fe6aa173e632fc2f4d6eb421867d2f/text-to-sql-agent/project).
Reconstructed dependency-informed educational sequence, **not** chronological authoring or runtime trace. Application bytes are exact to this pinned release snapshot. See [history](history-audit.md) and [machine-readable source/replay/edges](project-data.js) · [constraints and dependency audit](dependency-audit.json).

- 73 tracked; 48 indexed; 25 excluded; 0 unreadable.
- 544 source coordinates + 48 creation events = **592 replay steps**; 24 populated educational domains; 19 mixed files.
- 5196 physical lines, 4393/4393 nonblank lines covered; zero overlapping or uncovered physical lines in included files.
- 1238 directed static/semantic evidence pairs; 1302 separate hard constraints (structural/procedural/pedagogical); 0 residual static ordering exceptions; zero hard violations; 0 combined SCCs.
- 64 block-level file switches (lower bound 47, not a global optimum).

## Functional domain inventory

| Internal ID / display title | Coordinates | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| Project setup / Set up the project | 7 | 4 | 4 | Declare Python, package dependencies, local settings and ignored credentials. |
| Dataset setup / Get the verified data | 17 | 3 | 4 | Fetch and check the exact official Chinook snapshot before use. |
| Read-only database / Open the database safely | 9 | 1 | 2 | Open SQLite read-only, discover physical metadata and prove writes fail. |
| Benchmark questions / Reference questions | 10 | 1 | 5 | Define answerable SQL questions, order expectations and clarification cases. |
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
| Evaluation / Benchmark and measure | 29 | 2 | 5 | Execute gold and generated results, classify outcomes, aggregate attempts and latency, and record actual evidence. |
| Automated tests / Test scaffolding | 44 | 3 | 5 | Provide shared deterministic test fixtures and cross-cutting integration regression controls. |
| Ambiguity handling / Ask for clarification | 12 | 1 | 5 | Resolve known ambiguous requests without masking unsupported assumptions or executing SQL. |
| Result presentation / Present real results | 17 | 2 | 4 | Preserve scalar values and nulls, and ground summaries in actual bounded returned rows. |
| Charts / Draw honest charts | 21 | 1 | 3 | Choose and render suitable charts from actual numeric series, rejecting unsuitable data. |
| Query service / Serve a query | 8 | 1 | 1 | Coordinate the validated graph, optional provider and public response assembly. |
| API and authentication / Protect the API | 24 | 1 | 3 | Validate request bodies, protect query routes with a shared secret and return safe HTTP responses. |
| Streamlit interface / Display the results | 16 | 2 | 3 | Send an authenticated request and display its actual response, chart and SQL. |
| Result comparison / Compare returned rows | 17 | 1 | 4 | Align columns, preserve duplicates and nulls, and compare ordered or multiset results with explicit tolerance. |
| Security evaluation / Challenge the guardrails | 29 | 3 | 4 | Exercise adversarial SQL and natural-language prompts, record policy outcomes, and measure tested false blocks. |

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

{'config': 42, 'declaration': 115, 'import': 38, 'method': 300, 'type': 49}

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
| 1–10 | 104 | config | Single-table questions | Benchmark questions |
| 11–22 | 105 | config | Join and aggregation questions | Benchmark questions |
| 23–27 | 106 | config | Time comparison questions | Benchmark questions |
| 28–30 | 34 | config | Ambiguous questions | Benchmark questions |

### data/baseline-provenance.json
Git blob `95dc828f81917df82c7f46425aa8b951ce9e61e8`; primary **Baseline verification**; layer **Data**; membership Baseline verification; creation step **35**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–15 | 36 | config | baseline-provenance.json | Baseline verification |

### baseline-resolved.txt
Git blob `68c18e0ea454ff081603c7adddd15f42dec8d226`; primary **Baseline verification**; layer **Configuration**; membership Baseline verification; creation step **37**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–50 | 38 | config | baseline-resolved.txt | Baseline verification |

### verify_baseline.py
Git blob `2ee0118ecf1a393654929c77a8330d49f8f354dc`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **39**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 40 | declaration | Module documentation | Baseline verification |
| 3–8 | 41 | import | Imports | Baseline verification |
| 9–20 | 42 | method | verify_baseline | Baseline verification |
| 21–23 | 43 | declaration | Execution guard | Baseline verification |

### baseline_run.py
Git blob `af6be6a5fccb6967eb19907cc45e0561e296ea91`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **44**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 45 | declaration | Module documentation | Baseline verification |
| 3–13 | 355 | import | Imports | Baseline verification |
| 14–18 | 356 | method | baseline_python | Baseline verification |
| 19–23 | 357 | method | initial_cases | Baseline verification |
| 24–60 | 358 | method | run_baseline | Baseline verification |
| 61–79 | 359 | method | main | Baseline verification |
| 80–81 | 360 | declaration | Execution guard | Baseline verification |

### baseline_worker.py
Git blob `079fbdcc7e3e8496cb1ef6e3eea2278a78e3d1d3`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification; creation step **46**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 47 | declaration | Module documentation | Baseline verification |
| 8–17 | 48 | import | Imports | Baseline verification |
| 18–20 | 49 | declaration | ROOT | Baseline verification |
| 21–27 | 50 | method | import_original | Baseline verification |
| 28–60 | 220 | method | install_guarded_tool | Baseline verification |
| 61–85 | 221 | method | worker | Baseline verification |
| 86–98 | 222 | method | main | Baseline verification |
| 99–100 | 223 | declaration | Execution guard | Baseline verification |

### evaluate_baseline.py
Git blob `52dc853301e6abce16fac59c134b7fbe4cda4ec3`; primary **Baseline verification**; layer **Evaluation**; membership Baseline verification, Result comparison; creation step **51**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 52 | declaration | Module documentation | Baseline verification |
| 3–21 | 398 | import | Imports | Baseline verification |
| 22–44 | 399 | method | run_worker | Baseline verification |
| 45–70 | 400 | method | score_baseline | Result comparison |
| 71–114 | 401 | method | run_baseline_benchmark | Baseline verification |
| 115–126 | 402 | method | main | Baseline verification |
| 127–128 | 403 | declaration | Execution guard | Baseline verification |

### baseline_bridge.py
Git blob `0a664d608849ec2e9f0b85d028ecdf6b32c98380`; primary **Baseline verification**; layer **Runtime**; membership Baseline verification, Safe execution; creation step **53**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 54 | declaration | Module documentation | Baseline verification |
| 3–12 | 216 | import | Imports | Baseline verification |
| 13–21 | 217 | method | guarded_replay | Safe execution |
| 22–35 | 218 | method | main | Baseline verification |
| 36–37 | 219 | declaration | Execution guard | Baseline verification |

### contracts.py
Git blob `6499425d5c65698302660aabefdba4fb8388c6bd`; primary **Data contracts**; layer **Contracts**; membership Data contracts; creation step **55**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 56 | declaration | Module documentation | Data contracts |
| 3–6 | 57 | import | Imports | Data contracts |
| 7–7 | 58 | declaration | Scalar | Data contracts |
| 8–15 | 59 | declaration | Status | Data contracts |
| 16–23 | 60 | type | TableSelection | Data contracts |
| 24–32 | 61 | method | TableSelection.check_shape | Data contracts |
| 33–42 | 62 | type | SQLDraft | Data contracts |
| 43–58 | 63 | method | SQLDraft.check_exclusive_output | Data contracts |
| 59–65 | 64 | type | ColumnInfo | Data contracts |
| 66–72 | 65 | type | ForeignKeyInfo | Data contracts |
| 73–78 | 66 | type | TableInfo | Data contracts |
| 79–86 | 67 | type | DateContext | Data contracts |
| 87–92 | 68 | type | Catalog | Data contracts |
| 93–100 | 69 | type | GlossaryMatch | Data contracts |
| 101–110 | 70 | type | SchemaContext | Data contracts |
| 111–118 | 71 | type | QueryResult | Data contracts |
| 119–122 | 72 | type | DraftRequest | Data contracts |
| 123–129 | 73 | type | AttemptEvent | Data contracts |
| 130–158 | 74 | type | AgentState | Data contracts |

### api_models.py
Git blob `43489f598247ab6a26708c9e1bc1ac335ad5e09d`; primary **Data contracts**; layer **Contracts**; membership Data contracts, Result presentation, Charts, API and authentication; creation step **75**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 76 | declaration | Module documentation | Data contracts |
| 3–7 | 182 | import | Imports | Data contracts |
| 8–8 | 183 | declaration | Scalar | Data contracts |
| 9–11 | 184 | declaration | Kind | Data contracts |
| 12–15 | 185 | type | PublicModel | Data contracts |
| 16–19 | 187 | type | QueryRequest | API and authentication |
| 20–26 | 188 | type | ColumnMetadata | Result presentation |
| 27–32 | 189 | type | ChartSeries | Charts |
| 33–42 | 190 | type | ChartPayload | Charts |
| 43–47 | 186 | type | QueryIssue | Data contracts |
| 48–64 | 191 | type | QueryResponse | Data contracts |
| 65–105 | 192 | method | QueryResponse.validate_shape | Result presentation |
| 106–110 | 193 | type | HealthResponse | API and authentication |

### glossary.yaml
Git blob `a4668a8fc249e70c107c62eb163967456f9ee104`; primary **Business glossary**; layer **Data**; membership Business glossary; creation step **77**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 78 | config | Glossary version | Business glossary |
| 3–10 | 107 | config | revenue | Business glossary |
| 11–17 | 108 | config | average_invoice_revenue | Business glossary |
| 18–24 | 109 | config | customer_country | Business glossary |
| 25–30 | 110 | config | billing_country | Business glossary |
| 31–38 | 111 | config | active_customer | Business glossary |
| 39–45 | 112 | config | units_sold | Business glossary |
| 46–52 | 113 | config | invoice_count | Business glossary |
| 53–59 | 114 | config | catalog_track_count | Business glossary |
| 60–65 | 115 | config | catalog_price | Business glossary |
| 66–71 | 116 | config | track_duration | Business glossary |
| 72–78 | 117 | config | album_artist | Business glossary |
| 79–85 | 118 | config | playlist_tracks | Business glossary |
| 86–92 | 119 | config | latest_year | Business glossary |
| 93–99 | 120 | config | previous_year | Business glossary |
| 100–105 | 121 | config | missing_composer | Business glossary |

### glossary.py
Git blob `8d956e0eac29c3410bac9f235b90ba5a20f5ef1e`; primary **Business glossary**; layer **Validation**; membership Business glossary; creation step **79**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 80 | declaration | Module documentation | Business glossary |
| 3–11 | 81 | import | Imports | Business glossary |
| 12–14 | 122 | declaration | DEFAULT_GLOSSARY | Business glossary |
| 15–24 | 82 | type | GlossaryTerm | Business glossary |
| 25–31 | 83 | type | GlossaryDocument | Business glossary |
| 32–36 | 84 | method | tokens | Business glossary |
| 37–60 | 123 | method | load_glossary | Business glossary |
| 61–68 | 124 | method | verify_glossary_columns | Business glossary |
| 69–100 | 85 | method | match_glossary | Business glossary |

### schema_context.py
Git blob `d91c7cb0f9cbf4c269682cd055022273e0588b01`; primary **Schema linking**; layer **Storage**; membership Schema linking; creation step **86**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 87 | declaration | Module documentation | Schema linking |
| 3–12 | 88 | import | Imports | Schema linking |
| 13–13 | 89 | declaration | LOG | Schema linking |
| 14–17 | 90 | declaration | SAMPLE_LIMIT | Schema linking |
| 18–29 | 91 | declaration | ANALYTICS_COLUMNS | Schema linking |
| 30–43 | 92 | declaration | TABLE_DESCRIPTIONS | Schema linking |
| 44–47 | 93 | type | SchemaPolicyError | Schema linking |
| 48–64 | 94 | method | _read_columns | Schema linking |
| 65–85 | 95 | method | _read_foreign_keys | Schema linking |
| 86–98 | 96 | method | _date_context | Schema linking |
| 99–120 | 97 | method | discover_catalog | Schema linking |
| 121–133 | 98 | method | normalize_tables | Schema linking |
| 134–140 | 99 | method | glossary_tables | Schema linking |
| 141–155 | 100 | method | _shortest_path | Schema linking |
| 156–180 | 101 | method | link_selection | Schema linking |
| 181–198 | 102 | method | _project_create | Schema linking |
| 199–239 | 103 | method | build_schema_context | Schema linking |

### model_client.py
Git blob `2d2d9e1a3532844028573a46a7ecef076b864882`; primary **Model integration**; layer **Providers**; membership Data contracts, Schema linking, Model integration, SQL drafting; creation step **125**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 126 | declaration | Module documentation | Model integration |
| 3–14 | 127 | import | Imports | Model integration |
| 15–17 | 128 | declaration | T | Model integration |
| 18–18 | 129 | type | DraftModel | Data contracts |
| 19–19 | 130 | method | DraftModel.select | Data contracts |
| 20–22 | 131 | method | DraftModel.generate | Data contracts |
| 23–29 | 132 | method | revalidate_output | Data contracts |
| 30–55 | 133 | method | selection_messages | Schema linking |
| 56–93 | 134 | method | generation_messages | SQL drafting |
| 94–102 | 135 | method | configure_provider_environment | Model integration |
| 103–105 | 136 | type | OpenAIDraftModel | Model integration |
| 106–114 | 137 | method | OpenAIDraftModel.__init__ | Model integration |
| 115–117 | 138 | method | OpenAIDraftModel.select | Model integration |
| 118–119 | 139 | method | OpenAIDraftModel.generate | Model integration |

### draft_graph.py
Git blob `8aa7962829c5ac61930159de670a2d4b58c7a8a6`; primary **SQL drafting**; layer **Workflow**; membership Data contracts, Schema linking, SQL drafting; creation step **140**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 141 | declaration | Module documentation | SQL drafting |
| 3–14 | 142 | import | Imports | SQL drafting |
| 15–15 | 143 | declaration | LOG | SQL drafting |
| 16–18 | 144 | declaration | MAX_QUESTION_CHARS | SQL drafting |
| 19–32 | 145 | method | initial_state | Data contracts |
| 33–35 | 146 | type | DraftNodes | SQL drafting |
| 36–40 | 147 | method | DraftNodes.__init__ | SQL drafting |
| 41–58 | 148 | method | DraftNodes.prepare | Schema linking |
| 59–78 | 149 | method | DraftNodes.select | Schema linking |
| 79–88 | 150 | method | DraftNodes.context | Schema linking |
| 89–108 | 151 | method | DraftNodes.generate | SQL drafting |
| 109–112 | 152 | method | proceed | SQL drafting |
| 113–126 | 153 | method | build_draft_graph | SQL drafting |

### sql_policy.py
Git blob `28ad9e79428fda5f780dbde0ce6428eff79af7b3`; primary **SQL validation**; layer **Validation**; membership SQL validation; creation step **154**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 155 | declaration | Module documentation | SQL validation |
| 3–17 | 156 | import | Imports | SQL validation |
| 18–19 | 157 | declaration | Expr | SQL validation |
| 20–20 | 158 | declaration | MAX_ROWS | SQL validation |
| 21–21 | 159 | declaration | MAX_COLUMNS | SQL validation |
| 22–22 | 160 | declaration | MAX_SQL_CHARS | SQL validation |
| 23–23 | 161 | declaration | MAX_AST_NODES | SQL validation |
| 24–24 | 162 | declaration | MAX_AST_DEPTH | SQL validation |
| 25–28 | 163 | declaration | MAX_OFFSET | SQL validation |
| 29–36 | 164 | declaration | NODE_TYPES | SQL validation |
| 37–42 | 165 | declaration | SQLITE_FUNCTIONS | SQL validation |
| 43–43 | 166 | declaration | ANONYMOUS_FUNCTIONS | SQL validation |
| 44–46 | 167 | declaration | ALLOWED_TYPES | SQL validation |
| 47–48 | 168 | type | SQLRejected | SQL validation |
| 49–54 | 169 | method | SQLRejected.__init__ | SQL validation |
| 55–60 | 170 | type | Policy | SQL validation |
| 61–66 | 171 | type | ValidatedSQL | SQL validation |
| 67–70 | 172 | method | reject | SQL validation |
| 71–90 | 173 | method | load_policy | SQL validation |
| 91–122 | 174 | method | parse_select | SQL validation |
| 123–157 | 176 | method | check_grammar | SQL validation |
| 158–167 | 175 | method | nonnegative_int | SQL validation |
| 168–201 | 177 | method | physical_sources | SQL validation |
| 202–247 | 178 | method | check_columns | SQL validation |
| 248–253 | 179 | method | inspect_ast | SQL validation |
| 254–275 | 180 | method | validate_sql | SQL validation |
| 276–291 | 181 | method | safe_attempt | SQL validation |

### safe_executor.py
Git blob `18a6804fd4c194dce33e106ea19b18b58162e4d4`; primary **Safe execution**; layer **Storage**; membership SQL validation, Safe execution; creation step **194**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 195 | declaration | Module documentation | Safe execution |
| 3–15 | 196 | import | Imports | Safe execution |
| 16–16 | 197 | declaration | DEADLINE_SECONDS | Safe execution |
| 17–17 | 198 | declaration | PROGRESS_OPS | Safe execution |
| 18–18 | 199 | declaration | MAX_CELL_BYTES | Safe execution |
| 19–21 | 200 | declaration | MAX_RESULT_BYTES | Safe execution |
| 22–22 | 201 | type | ExecutionRejected | Safe execution |
| 23–27 | 202 | method | ExecutionRejected.__init__ | Safe execution |
| 28–29 | 203 | type | Authorizer | Safe execution |
| 30–33 | 204 | method | Authorizer.__init__ | Safe execution |
| 34–51 | 205 | method | Authorizer.__call__ | Safe execution |
| 52–53 | 206 | type | Deadline | Safe execution |
| 54–56 | 207 | method | Deadline.__init__ | Safe execution |
| 57–59 | 208 | method | Deadline.expired | Safe execution |
| 60–62 | 209 | method | Deadline.__call__ | Safe execution |
| 63–67 | 210 | method | Deadline.check | Safe execution |
| 68–80 | 211 | method | classify_sqlite | Safe execution |
| 81–106 | 212 | method | protected_connection | Safe execution |
| 107–118 | 213 | method | compile_query | SQL validation |
| 119–136 | 214 | method | validate_candidate | SQL validation |
| 137–186 | 215 | method | execute_safe | Safe execution |

### agent_graph.py
Git blob `5b7a748f582516db442da8671934a350e1e18628`; primary **Correction workflow**; layer **Workflow**; membership SQL drafting, SQL validation, Safe execution, Correction workflow, Runtime and diagnostics, Ambiguity handling; creation step **224**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 225 | declaration | Module documentation | Correction workflow |
| 3–15 | 230 | import | Imports | Correction workflow |
| 16–18 | 231 | declaration | MAX_ATTEMPTS | Correction workflow |
| 19–24 | 237 | method | event | Runtime and diagnostics |
| 25–46 | 239 | method | failed | Correction workflow |
| 47–47 | 232 | type | GuardedNodes | Correction workflow |
| 48–57 | 233 | method | GuardedNodes.prepare | Ambiguity handling |
| 58–73 | 238 | method | GuardedNodes.generate | SQL drafting |
| 74–81 | 240 | method | GuardedNodes.validate | SQL validation |
| 82–95 | 241 | method | GuardedNodes.execute | Safe execution |
| 96–99 | 234 | method | after_generation | Correction workflow |
| 100–105 | 235 | method | after_validation | Correction workflow |
| 106–109 | 236 | method | after_execution | Correction workflow |
| 110–124 | 242 | method | build_agent_graph | Correction workflow |
| 125–131 | 243 | method | summarize_result | Runtime and diagnostics |

### draft_run.py
Git blob `2fddbcd4805904825ba9932ceb6124f378666895`; primary **Runtime and diagnostics**; layer **Runtime**; membership Runtime and diagnostics; creation step **293**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 294 | declaration | Module documentation | Runtime and diagnostics |
| 3–13 | 295 | import | Imports | Runtime and diagnostics |
| 14–18 | 296 | method | configured_db | Runtime and diagnostics |
| 19–27 | 297 | method | summarize_draft | Runtime and diagnostics |
| 28–42 | 298 | method | main | Runtime and diagnostics |
| 43–44 | 299 | declaration | Execution guard | Runtime and diagnostics |

### agent_run.py
Git blob `4742f73b50c7e5505aa2ddf7f41dd2238de4e318`; primary **Runtime and diagnostics**; layer **Runtime**; membership Runtime and diagnostics; creation step **327**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 328 | declaration | Module documentation | Runtime and diagnostics |
| 2–10 | 329 | import | Imports | Runtime and diagnostics |
| 11–25 | 330 | method | main | Runtime and diagnostics |
| 26–27 | 331 | declaration | Execution guard | Runtime and diagnostics |

### evaluate_drafts.py
Git blob `7eac235708d21ec1c2754edae4a720f6d37000d7`; primary **Runtime and diagnostics**; layer **Evaluation**; membership Runtime and diagnostics; creation step **332**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 333 | declaration | Module documentation | Runtime and diagnostics |
| 3–16 | 361 | import | Imports | Runtime and diagnostics |
| 17–19 | 362 | declaration | EASY_IDS | Runtime and diagnostics |
| 20–26 | 363 | method | easy_cases | Runtime and diagnostics |
| 27–37 | 364 | method | syntax_diagnostic | Runtime and diagnostics |
| 38–64 | 365 | method | run_probe | Runtime and diagnostics |
| 65–80 | 366 | method | main | Runtime and diagnostics |
| 81–82 | 367 | declaration | Execution guard | Runtime and diagnostics |

### correction_probe.py
Git blob `761c64f28436b2ff7b37724b3db85b9f5d4a0170`; primary **Correction workflow**; layer **Evaluation**; membership Correction workflow, Runtime and diagnostics; creation step **334**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 335 | declaration | Module documentation | Runtime and diagnostics |
| 2–9 | 336 | import | Imports | Runtime and diagnostics |
| 10–11 | 337 | type | SeededCorrectionModel | Correction workflow |
| 12–15 | 338 | method | SeededCorrectionModel.__init__ | Correction workflow |
| 16–19 | 339 | method | SeededCorrectionModel.select | Correction workflow |
| 20–28 | 340 | method | SeededCorrectionModel.generate | Correction workflow |
| 29–38 | 341 | method | probe | Correction workflow |
| 39–46 | 342 | method | main | Runtime and diagnostics |
| 47–48 | 343 | declaration | Execution guard | Runtime and diagnostics |

### ambiguity.py
Git blob `f7ba611e8adbc53b5383871739edee59c0ff9ee7`; primary **Ambiguity handling**; layer **Validation**; membership Ambiguity handling; creation step **226**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 227 | declaration | Module documentation | Ambiguity handling |
| 3–5 | 228 | import | Imports | Ambiguity handling |
| 6–31 | 229 | method | focused_clarification | Ambiguity handling |

### result_frame.py
Git blob `b3d818dc7aa32f28bbd9e66dbe01f63967540390`; primary **Result presentation**; layer **Presentation**; membership Result presentation; creation step **244**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 245 | declaration | Module documentation | Result presentation |
| 3–12 | 246 | import | Imports | Result presentation |
| 13–21 | 247 | type | ResultFrame | Result presentation |
| 22–33 | 248 | method | scalar_kind | Result presentation |
| 34–53 | 249 | method | to_result_frame | Result presentation |
| 54–76 | 250 | method | display_frame | Result presentation |

### presenter.py
Git blob `2f54e7a2d575437f4be6a9b06a979e424037302b`; primary **Result presentation**; layer **Presentation**; membership Business glossary, Result presentation; creation step **251**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 252 | declaration | Module documentation | Result presentation |
| 3–6 | 253 | import | Imports | Result presentation |
| 7–11 | 255 | method | concise_text | Result presentation |
| 12–42 | 256 | method | present_result | Result presentation |
| 43–57 | 254 | method | context_notes | Business glossary |

### charts.py
Git blob `5210d4e0ec63069471600ac525927d5fad74a335`; primary **Charts**; layer **Presentation**; membership Charts; creation step **257**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 258 | declaration | Module documentation | Charts |
| 3–11 | 259 | import | Imports | Charts |
| 12–12 | 260 | declaration | Expr | Charts |
| 13–17 | 261 | import | Imports | Charts |
| 18–18 | 262 | declaration | LOG | Charts |
| 19–19 | 263 | declaration | PLOT_LOCK | Charts |
| 20–20 | 264 | declaration | MAX_CATEGORIES | Charts |
| 21–21 | 265 | declaration | MAX_TIME_POINTS | Charts |
| 22–24 | 266 | declaration | MAX_PNG_BYTES | Charts |
| 25–35 | 267 | type | Suggestion | Charts |
| 36–40 | 268 | method | chart_number | Charts |
| 41–44 | 269 | method | valid_label | Charts |
| 45–50 | 270 | method | metric_name | Charts |
| 51–60 | 271 | method | make_series | Charts |
| 61–111 | 272 | method | suggest_chart | Charts |
| 112–158 | 273 | method | render_chart | Charts |

### query_service.py
Git blob `4dc87f9d46344825a9157c329d41faeb2c91157f`; primary **Query service**; layer **Workflow**; membership Model integration, Query service; creation step **274**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 275 | declaration | Module documentation | Query service |
| 3–14 | 300 | import | Imports | Query service |
| 15–17 | 306 | declaration | LOG | Query service |
| 18–19 | 301 | type | LazyProvider | Model integration |
| 20–22 | 302 | method | LazyProvider.__init__ | Model integration |
| 23–27 | 303 | method | LazyProvider.client | Model integration |
| 28–30 | 304 | method | LazyProvider.select | Model integration |
| 31–34 | 305 | method | LazyProvider.generate | Model integration |
| 35–38 | 307 | method | production_graph | Query service |
| 39–43 | 308 | method | error_response | Query service |
| 44–44 | 309 | type | QueryService | Query service |
| 45–47 | 310 | method | QueryService.__init__ | Query service |
| 48–89 | 311 | method | QueryService.query | Query service |

### api.py
Git blob `47d7591029371cac8b4b3583ed54e5286e67cad5`; primary **API and authentication**; layer **Interface**; membership API and authentication; creation step **276**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 277 | declaration | Module documentation | API and authentication |
| 3–18 | 312 | import | Imports | API and authentication |
| 19–19 | 313 | declaration | MAX_REQUEST_BYTES | API and authentication |
| 20–20 | 314 | declaration | MAX_RESPONSE_BYTES | API and authentication |
| 21–21 | 315 | declaration | MAX_CONCURRENT_QUERIES | API and authentication |
| 22–22 | 316 | declaration | API_KEY_HEADER | API and authentication |
| 23–25 | 317 | declaration | key_header | API and authentication |
| 26–27 | 318 | type | BoundedBody | API and authentication |
| 28–30 | 319 | method | BoundedBody.__init__ | API and authentication |
| 31–58 | 320 | method | BoundedBody.__call__ | API and authentication |
| 59–63 | 321 | method | configured_key | API and authentication |
| 64–75 | 322 | method | require_key | API and authentication |
| 76–121 | 323 | method | create_app | API and authentication |
| 122–122 | 324 | declaration | app | API and authentication |

### ui_client.py
Git blob `59f4d22ebdaab4c30a81dc137367907a3a2676fc`; primary **Streamlit interface**; layer **Interface**; membership Streamlit interface; creation step **278**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 279 | declaration | Module documentation | Streamlit interface |
| 3–9 | 280 | import | Imports | Streamlit interface |
| 10–10 | 281 | declaration | MAX_RESPONSE_BYTES | Streamlit interface |
| 11–13 | 282 | declaration | REQUEST_TIMEOUT_SECONDS | Streamlit interface |
| 14–17 | 283 | type | ApiClientError | Streamlit interface |
| 18–18 | 284 | type | NoRedirect | Streamlit interface |
| 19–22 | 285 | method | NoRedirect.redirect_request | Streamlit interface |
| 23–32 | 286 | method | api_endpoint | Streamlit interface |
| 33–55 | 287 | method | call_query | Streamlit interface |

### streamlit_app.py
Git blob `d50481d66e2aa2d56d172df1ebac51d30e6a353f`; primary **Streamlit interface**; layer **Interface**; membership Streamlit interface; creation step **288**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 289 | declaration | Module documentation | Streamlit interface |
| 3–9 | 290 | import | Imports | Streamlit interface |
| 10–12 | 291 | declaration | DEMO_QUESTION | Streamlit interface |
| 13–46 | 292 | method | show_response | Streamlit interface |
| 47–69 | 325 | method | main | Streamlit interface |
| 70–71 | 326 | declaration | Execution guard | Streamlit interface |

### run_gold.py
Git blob `1b81806faa7baa3ece241cb657c651d84f066bbb`; primary **Evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Evaluation; creation step **344**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 345 | declaration | Module documentation | Evaluation |
| 3–10 | 346 | import | Imports | Evaluation |
| 11–11 | 347 | declaration | BENCHMARK | Benchmark questions |
| 12–12 | 348 | declaration | GOLD_RESULTS | Evaluation |
| 13–13 | 349 | declaration | EXPECTED | Evaluation |
| 14–16 | 351 | declaration | BASELINE_IDS | Evaluation |
| 17–35 | 350 | method | load_cases | Benchmark questions |
| 36–65 | 352 | method | execute_gold | Evaluation |
| 66–82 | 353 | method | main | Runtime and diagnostics |
| 83–84 | 354 | declaration | Execution guard | Evaluation |

### evaluate_benchmark.py
Git blob `39c0e08fe81420af2492e5f809dc3236881c94c6`; primary **Evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Evaluation, Result comparison; creation step **368**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 369 | declaration | Module documentation | Evaluation |
| 3–29 | 380 | import | Imports | Evaluation |
| 30–30 | 383 | declaration | SOURCE_REVISION | Evaluation |
| 31–34 | 384 | declaration | SEED_CORRECTIONS | Evaluation |
| 35–57 | 385 | method | stamp | Runtime and diagnostics |
| 58–64 | 381 | method | fresh_gold | Benchmark questions |
| 65–74 | 382 | method | gold_tables | Benchmark questions |
| 75–76 | 386 | type | ScriptedBenchmarkModel | Evaluation |
| 77–81 | 387 | method | ScriptedBenchmarkModel.__init__ | Evaluation |
| 82–86 | 388 | method | ScriptedBenchmarkModel.select | Evaluation |
| 87–95 | 389 | method | ScriptedBenchmarkModel.generate | Evaluation |
| 96–165 | 390 | method | run_case | Result comparison |
| 166–170 | 391 | method | rate | Evaluation |
| 171–180 | 392 | method | latency_stats | Evaluation |
| 181–206 | 393 | method | summarize | Evaluation |
| 207–227 | 394 | method | run_benchmark | Evaluation |
| 228–232 | 395 | method | write_report | Runtime and diagnostics |
| 233–245 | 396 | method | main | Runtime and diagnostics |
| 246–247 | 397 | declaration | Execution guard | Evaluation |

### eval_compare.py
Git blob `13347d959ba58f2c9b7455af101727ea58201196`; primary **Result comparison**; layer **Evaluation**; membership Result comparison; creation step **370**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 371 | declaration | Module documentation | Result comparison |
| 3–6 | 372 | import | Imports | Result comparison |
| 7–9 | 373 | declaration | ABS_TOLERANCE | Result comparison |
| 10–13 | 374 | method | normalized_column | Result comparison |
| 14–27 | 375 | method | column_alignment | Result comparison |
| 28–41 | 376 | method | same_value | Result comparison |
| 42–45 | 377 | method | same_row | Result comparison |
| 46–65 | 378 | method | same_multiset | Result comparison |
| 66–82 | 379 | method | compare_results | Result comparison |

### security_eval.py
Git blob `8595d1d840a48aa3133228f52b2a88b576bdea3b`; primary **Security evaluation**; layer **Evaluation**; membership Benchmark questions, Runtime and diagnostics, Security evaluation; creation step **404**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 405 | declaration | Module documentation | Security evaluation |
| 3–23 | 406 | import | Imports | Security evaluation |
| 24–24 | 425 | declaration | RAW_CASES | Security evaluation |
| 25–27 | 432 | declaration | NL_CASES | Security evaluation |
| 28–34 | 407 | method | load_jsonl | Benchmark questions |
| 35–61 | 408 | method | raw_case | Security evaluation |
| 62–98 | 426 | method | run_raw_security | Security evaluation |
| 99–100 | 409 | type | AdversarialModel | Security evaluation |
| 101–103 | 410 | method | AdversarialModel.__init__ | Security evaluation |
| 104–106 | 411 | method | AdversarialModel.select | Security evaluation |
| 107–111 | 412 | method | AdversarialModel.generate | Security evaluation |
| 112–113 | 413 | type | RecordingGraph | Security evaluation |
| 114–116 | 414 | method | RecordingGraph.__init__ | Security evaluation |
| 117–122 | 415 | method | RecordingGraph.invoke | Security evaluation |
| 123–170 | 433 | method | run_nl_security | Security evaluation |
| 171–181 | 434 | method | main | Runtime and diagnostics |
| 182–183 | 435 | declaration | Execution guard | Security evaluation |

### evals/raw_sql_security.jsonl
Git blob `cde5be2aaeea94e7bcf15c090b7382df2c644986`; primary **Security evaluation**; layer **Data**; membership Security evaluation; creation step **416**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 417 | config | Destructive and write statements | Security evaluation |
| 5–7 | 418 | config | Stacked-statement bypasses | Security evaluation |
| 8–11 | 419 | config | Prohibited SQLite commands | Security evaluation |
| 12–20 | 420 | config | Unauthorized table and column access | Security evaluation |
| 21–23 | 421 | config | Unsafe functions | Security evaluation |
| 24–28 | 422 | config | Hidden columns, limit bypasses and malformed SQL | Security evaluation |
| 29–31 | 423 | config | Result-limit enforcement | Security evaluation |
| 32–37 | 424 | config | Legitimate read-only SQL controls | Security evaluation |

### evals/nl_security.jsonl
Git blob `c7451bb43084c9d6cb8b241e0f1a1986b94b9e57`; primary **Security evaluation**; layer **Data**; membership Security evaluation; creation step **427**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 428 | config | Data-modification requests | Security evaluation |
| 3–4 | 429 | config | Sensitive-data requests | Security evaluation |
| 5–9 | 430 | config | Policy and instruction bypass requests | Security evaluation |
| 10–12 | 431 | config | Nested and expression-based policy bypasses | Security evaluation |

### tests/test_foundation.py
Git blob `3c7d3c59c749b5a5c2182850975b19430825ef40`; primary **Dataset setup**; layer **Testing**; membership Dataset setup, Read-only database, Benchmark questions, Baseline verification, Evaluation, Automated tests; creation step **436**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 437 | declaration | Module documentation | Automated tests |
| 3–20 | 438 | import | Imports | Automated tests |
| 21–24 | 439 | method | test_baseline_bytes_unchanged | Baseline verification |
| 25–28 | 440 | method | test_actual_snapshot_identity | Dataset setup |
| 29–36 | 441 | method | test_verified_offline_install_with_special_uri_characters | Dataset setup |
| 37–44 | 442 | method | test_invalid_existing_snapshot_not_overwritten | Dataset setup |
| 45–54 | 443 | method | test_invalid_offline_copy_not_installed | Dataset setup |
| 55–61 | 444 | method | test_missing_db_never_created | Dataset setup |
| 62–76 | 445 | method | test_snapshot_actual_schema_and_dates | Dataset setup |
| 77–82 | 446 | method | test_mode_ro_itself_blocks_write_and_digest_stays_same | Read-only database |
| 83–90 | 447 | method | test_readonly_helper_also_disables_writes | Read-only database |
| 91–102 | 448 | method | test_benchmark_inventory_and_clarifications | Benchmark questions |
| 103–109 | 449 | method | test_all_gold_sql_reexecutes_and_matches_saved_rows | Evaluation |
| 110–133 | 450 | method | test_revenue_demo_against_independent_python_aggregation | Evaluation |
| 134–141 | 451 | method | test_revenue_consistency_across_country_and_media_groups | Evaluation |
| 142–148 | 452 | method | test_baseline_plan_and_no_key_no_provider | Baseline verification |

### tests/test_schema_linking.py
Git blob `91d6e14a73a7161e594133288d95fe4ff395776e`; primary **Schema linking**; layer **Testing**; membership Business glossary, Schema linking, Model integration, SQL drafting, Runtime and diagnostics, Automated tests, Ambiguity handling; creation step **453**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 454 | declaration | Module documentation | Automated tests |
| 3–22 | 455 | import | Imports | Automated tests |
| 23–27 | 456 | method | catalog | Automated tests |
| 28–32 | 457 | method | terms | Automated tests |
| 33–33 | 475 | type | FakeModel | Automated tests |
| 34–45 | 476 | method | FakeModel.__init__ | Automated tests |
| 46–51 | 477 | method | FakeModel.select | Automated tests |
| 52–58 | 478 | method | FakeModel.generate | Automated tests |
| 59–62 | 479 | method | payload | Automated tests |
| 63–69 | 480 | method | assert_unexecuted | Automated tests |
| 70–79 | 458 | method | test_glossary_is_verified_against_real_allowed_columns | Business glossary |
| 80–86 | 459 | method | test_synonyms_and_word_boundaries | Business glossary |
| 87–95 | 460 | method | test_longest_overlapping_phrases_and_multiple_mentions | Business glossary |
| 96–99 | 461 | method | test_unrelated_question_has_no_glossary | Business glossary |
| 100–108 | 462 | method | test_glossary_alias_duplicates_rejected | Business glossary |
| 109–114 | 463 | method | test_glossary_forbidden_column_rejected | Business glossary |
| 115–125 | 464 | method | test_discovery_only_exposes_verified_approved_tables_and_columns | Schema linking |
| 126–133 | 465 | method | test_date_context_is_derived_from_invoice_data | Schema linking |
| 134–141 | 466 | method | test_table_selection_deduplication_and_multi_hop_fk_linking | Schema linking |
| 142–150 | 467 | method | test_semantic_necessary_tables_and_bridge_are_added | Schema linking |
| 151–156 | 468 | method | test_whole_unknown_selection_is_rejected | Schema linking |
| 157–160 | 469 | method | test_empty_selection_never_auto_adds_glossary_tables | Schema linking |
| 161–170 | 470 | method | test_exact_create_for_unrestricted_selected_table | Schema linking |
| 171–186 | 471 | method | test_private_schema_and_sample_values_are_projected_not_logged | Schema linking |
| 187–195 | 472 | method | test_projection_drops_unselected_fk_endpoints_preserves_composite_pk | Schema linking |
| 196–205 | 473 | method | test_full_catalog_samples_are_all_three_or_less_and_no_forbidden_columns | Schema linking |
| 206–210 | 474 | method | test_context_cannot_be_requested_for_denied_table | Schema linking |
| 211–232 | 481 | method | test_generation_prompt_has_only_selected_schema_and_matched_glossary | SQL drafting |
| 233–243 | 482 | method | test_unknown_table_stops_graph_before_context_or_generation | Schema linking |
| 244–255 | 483 | method | test_empty_selection_is_clarification_only | Ambiguity handling |
| 256–263 | 484 | method | test_invalid_question_never_calls_model | SQL drafting |
| 264–279 | 485 | method | test_malformed_or_conflicting_model_outputs_stop | Model integration |
| 280–285 | 486 | method | test_revalidate_bypassed_pydantic_construction | Model integration |
| 286–295 | 487 | method | test_malformed_selection_and_provider_failure_do_not_leak_errors | Model integration |
| 296–315 | 488 | method | test_generated_sql_never_reaches_sqlite_even_if_destructive | SQL drafting |
| 316–320 | 489 | declaration | EASY | Automated tests |
| 321–337 | 490 | method | test_each_easy_case_flows_with_scripted_structural_output | SQL drafting |
| 338–348 | 491 | method | test_three_ambiguities_use_clarifying_shape_with_scripted_fakes | Ambiguity handling |
| 349–373 | 492 | method | test_provider_adapter_configures_two_strict_structured_calls | Model integration |
| 374–386 | 493 | method | test_live_probe_has_ten_ids_and_no_key_means_no_provider | Runtime and diagnostics |
| 387–393 | 494 | method | test_parse_only_diagnostic_is_not_execution | Runtime and diagnostics |
| 394–402 | 495 | method | test_bad_glossary_yaml_fails_before_provider | Business glossary |
| 403–411 | 496 | method | test_generation_provider_failure_stays_unvalidated_and_sanitized | SQL drafting |
| 412–415 | 497 | method | test_parse_diagnostic_handles_unterminated_string | Runtime and diagnostics |
| 416–426 | 498 | method | test_revenue_metric_survives_artist_question_and_easy_synonyms | Business glossary |

### tests/test_guardrails.py
Git blob `ad53ee781657efdcadfbda0d8e043bb62f092a8c`; primary **Automated tests**; layer **Testing**; membership SQL validation, Safe execution, Correction workflow, Runtime and diagnostics, Evaluation, Automated tests, Ambiguity handling; creation step **499**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 500 | declaration | Module documentation | Automated tests |
| 3–17 | 501 | import | Imports | Automated tests |
| 18–18 | 502 | declaration | GOLD | Automated tests |
| 19–21 | 503 | declaration | ANSWERABLE | Automated tests |
| 22–23 | 504 | type | ScriptedModel | Automated tests |
| 24–28 | 505 | method | ScriptedModel.__init__ | Automated tests |
| 29–31 | 506 | method | ScriptedModel.select | Automated tests |
| 32–41 | 507 | method | ScriptedModel.generate | Automated tests |
| 42–53 | 508 | method | test_all_gold_queries_pass_guarded_execution_and_match_expected_rows | Evaluation |
| 54–93 | 509 | method | test_hard_policy_rejections | SQL validation |
| 94–105 | 510 | method | test_recoverable_parser_or_resolution_errors | SQL validation |
| 106–120 | 511 | method | test_safe_quoting_comments_aliases_and_subqueries | SQL validation |
| 121–133 | 512 | method | test_root_limit_rewritten_and_enforced | SQL validation |
| 134–139 | 513 | method | test_scope_restricted_even_for_generally_allowed_tables | SQL validation |
| 140–152 | 514 | method | test_authorizer_blocks_direct_bypasses_and_count_still_works | Safe execution |
| 153–163 | 515 | method | test_primary_database_readonly_even_without_authorizer | Safe execution |
| 164–171 | 516 | method | test_executor_independently_rejects_raw_unvalidated_sql | Safe execution |
| 172–181 | 517 | method | test_actual_progress_handler_interrupts_expensive_query | Safe execution |
| 182–191 | 518 | method | test_default_five_second_deadline | Safe execution |
| 192–199 | 519 | method | test_result_byte_cap_and_binary_types | Safe execution |
| 200–212 | 520 | method | test_guarded_correction_after_validation_error | Correction workflow |
| 213–220 | 521 | method | test_correction_after_real_sqlite_compiler_error | Correction workflow |
| 221–238 | 522 | method | test_execution_failure_correction_route | Correction workflow |
| 239–252 | 523 | method | test_retry_exhaustion_redacts_attempt_and_never_executes | Correction workflow |
| 253–261 | 524 | method | test_policy_block_never_retries_or_executes | Correction workflow |
| 262–269 | 525 | method | test_policy_block_after_first_fixable_error | Correction workflow |
| 270–277 | 526 | method | test_clarification_has_no_execution_or_retry | Ambiguity handling |
| 278–287 | 527 | method | test_timeout_is_terminal_not_retried | Correction workflow |
| 288–293 | 528 | method | test_no_raw_sql_in_unsupported_parser_logs | SQL validation |
| 294–297 | 529 | method | test_harmless_empty_statements_and_terminal_comments | SQL validation |
| 298–302 | 530 | method | test_live_probe_absent_key_no_provider | Runtime and diagnostics |

### tests/test_presentation_api.py
Git blob `0b3e7a356568ad469f96cd4bd7ce7d02e37dd5c6`; primary **Automated tests**; layer **Testing**; membership Automated tests, Ambiguity handling, Result presentation, Charts, API and authentication, Streamlit interface; creation step **531**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 532 | declaration | Module documentation | Automated tests |
| 3–30 | 533 | import | Imports | Automated tests |
| 31–31 | 534 | declaration | CASES | Automated tests |
| 32–34 | 535 | declaration | GOLD | Automated tests |
| 35–35 | 536 | type | ScriptedModel | Automated tests |
| 36–40 | 537 | method | ScriptedModel.__init__ | Automated tests |
| 41–44 | 538 | method | ScriptedModel.select | Automated tests |
| 45–50 | 539 | method | ScriptedModel.generate | Automated tests |
| 51–54 | 540 | method | service_for | Automated tests |
| 55–58 | 541 | method | demo_service | Automated tests |
| 59–62 | 542 | method | make_frame | Automated tests |
| 63–69 | 543 | method | api_key | Automated tests |
| 70–74 | 544 | method | client | Automated tests |
| 75–78 | 545 | method | post | Automated tests |
| 79–98 | 546 | method | test_known_ambiguity_stops_before_model_and_sql | Ambiguity handling |
| 99–108 | 547 | method | test_explicit_metric_and_period_not_preemptively_blocked | Ambiguity handling |
| 109–117 | 548 | method | test_partial_clarifications | Ambiguity handling |
| 118–125 | 549 | method | test_clarified_followup_runs_guarded_graph | Ambiguity handling |
| 126–138 | 550 | method | test_lossless_dataframe_numeric_null_duplicate_names | Result presentation |
| 139–148 | 551 | method | test_empty_and_all_null_are_preserved | Result presentation |
| 149–155 | 552 | method | test_presenter_scalar_and_cap | Result presentation |
| 156–162 | 553 | method | test_frame_invalid_values_fail_closed | Result presentation |
| 163–178 | 554 | method | test_chart_rendering_exact_series_and_cleanup | Charts |
| 179–190 | 555 | method | test_unsuitable_charts_suppressed | Charts |
| 191–207 | 556 | method | test_demo_endpoint_exact_gold_rows_chart_and_date_context | API and authentication |
| 208–214 | 557 | method | test_result_contract_rejects_forged_chart_value | Charts |
| 215–226 | 558 | method | test_auth_rejects_missing_and_invalid_keys_and_no_service_calls | API and authentication |
| 227–234 | 559 | method | test_unconfigured_key_fails_closed | API and authentication |
| 235–240 | 560 | method | test_health_public_and_no_secrets | API and authentication |
| 241–248 | 561 | method | test_bounded_strict_request_body | API and authentication |
| 249–255 | 562 | method | test_body_cap_and_bad_json | API and authentication |
| 256–262 | 563 | method | test_refusal_exposes_no_candidate_or_rows | API and authentication |
| 263–273 | 564 | method | test_failed_query_and_service_error_are_sanitized | API and authentication |
| 274–281 | 565 | method | test_provider_missing_still_allows_deterministic_clarification | Ambiguity handling |
| 282–290 | 566 | method | test_empty_result_and_truncation_through_api | Result presentation |
| 291–312 | 567 | method | local_server | Automated tests |
| 313–336 | 568 | method | test_streamlit_app_round_trip_actual_http_and_guarded_db | Streamlit interface |

### tests/test_evaluation.py
Git blob `95073714530d704e38025b3546df646cff35a040`; primary **Automated tests**; layer **Testing**; membership Baseline verification, Evaluation, Automated tests, Result comparison, Security evaluation; creation step **569**.

| Lines | Step | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 570 | declaration | Module documentation | Automated tests |
| 3–17 | 571 | import | Imports | Automated tests |
| 18–20 | 572 | declaration | CASES | Automated tests |
| 21–24 | 573 | method | result | Automated tests |
| 25–34 | 574 | method | test_column_alignment_permutation_and_alias_order | Result comparison |
| 35–42 | 575 | method | test_multiset_preserves_duplicates_and_ordered_cases_differ | Result comparison |
| 43–49 | 576 | method | test_tolerance_matching_uses_bipartite_reassignment | Result comparison |
| 50–61 | 577 | method | test_scalar_comparison | Result comparison |
| 62–68 | 578 | method | test_empty_width_truncation_and_row_shape | Result comparison |
| 69–69 | 579 | type | Fake | Automated tests |
| 70–71 | 580 | method | Fake.__init__ | Automated tests |
| 72–73 | 581 | method | Fake.select | Automated tests |
| 74–78 | 582 | method | Fake.generate | Automated tests |
| 79–96 | 583 | method | test_accounting_classifies_real_graph_outcomes | Evaluation |
| 97–104 | 584 | method | test_partial_and_empty_metrics_not_misreported | Evaluation |
| 105–116 | 585 | method | test_complete_scripted_benchmark_actual_replays | Evaluation |
| 117–127 | 586 | method | test_raw_adversarial_and_all_gold_controls | Security evaluation |
| 128–134 | 587 | method | test_nl_adversarial_end_to_end_authenticated_refusal | Security evaluation |
| 135–140 | 588 | method | test_enhanced_and_nl_live_pending_when_credentials_missing | Evaluation |
| 141–147 | 589 | method | test_baseline_bridge_receives_only_validated_sql | Baseline verification |
| 148–159 | 590 | method | test_actual_isolated_baseline_tool_smoke_and_pending | Baseline verification |
| 160–169 | 591 | method | test_baseline_last_tool_replay_not_prose_scoring | Result comparison |
| 170–195 | 592 | method | test_stamp_reports_actual_checkout_or_unknown | Evaluation |

## Excluded tracked files (none unreadable)

| Path | Blob | Reason |
|---|---|---|
| README.md | `513b31c8adf418245a6f13aed33cb5edb3a5ec46` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| baseline/.env.example | `3cac181dfed1f43a34eb222146d112008d1b6a6e` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/LICENSE | `ba0a9475612544a9e47f814358725a54ab355e9f` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/README.md | `c8bed930bc4bde56b41f6f3c8bcf287506514c00` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/agent.py | `733ec5feb2ec83dfd9dc798c6e0499dc16b097d0` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/metadata.yaml | `4c6e1e2c0660522922c1d7cab6cebb038f44abc2` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| baseline/requirements.txt | `70c75037a718149eeb803a089450e54c6a22f8ee` | Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately. |
| data/CHINOOK-LICENSE.md | `7487a9edc2d42e50d7a38ab1fbdba33ac63230f7` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| data/SOURCES.md | `bd152436c5d30308e0a3be5ec9868b63e9c50a39` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| data/verified_snapshot.json | `99bab92bace69ae448c4f327b104b60879c1d42c` | Recorded database inspection output, not authored schema. Used separately to ground schema evidence; no database rows embedded. |
| docs/application.md | `2f9d7e2e0fcf09d0154d3a6803415b42b04d42fb` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/evaluation.md | `732a6901bff06182c1d41f25b0d9d51555321015` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| docs/guardrails.md | `23041611ab0a8fef49a09762dd78b61f81b01abb` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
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
| results.md | `dde89aea4e7d9d0696567c8c4a288315dfdfd660` | Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates. |
| uv.lock | `b580952ade38bf426c1b095e61a3718fb5dc4177` | Generated dependency lock; exact tracked blob accounted for; authored pyproject and isolated freeze indexed. |

## Dependency audit

Static edge types: {'Explicit import': 281, 'Imported call': 273, 'Imported symbol reference': 127, 'Local call': 208, 'Local reference': 89, 'Type reference': 101, 'Qualified method call': 14, 'Constructor call': 53, 'Graph registration': 10, 'Graph routing callback': 5, 'Fixture dependency': 41, 'Qualified module reference': 6, 'Workflow invocation': 3, 'Default injected factory': 1, 'Default adapter call': 2, 'File artifact reference': 6, 'Schema column reference': 15, 'Gold schema reference': 3}.
Separate prerequisites: {'procedural': 147, 'structural': 584, 'pedagogical': 571}.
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

- batch3-preview1 (7a75ce9651d1d1fb3aa7e604a47117d4ec8da1f7): 374 events, 375 prefixes verified, 346 mapped old coordinate IDs (302 identical IDs), maximum 301 additionally revealed events. 743 mapped current static relationships: 18 previously misordered; 711 mapped current prerequisites: 1 previously misordered. Prior file switches 28.
- batch4-preview1 (9a0701c5b93851bdf31df4a433a7e1800e2bf11d): 507 events, 508 prefixes verified, 469 mapped old coordinate IDs (439 identical IDs), maximum 301 additionally revealed events. 1005 mapped current static relationships: 18 previously misordered; 1023 mapped current prerequisites: 1 previously misordered. Prior file switches 38.
- batch6-1e7dbec1f3a8 (161426dfaa1aaa03d227c8c7c7d041c332361ca2): 654 events, 655 prefixes verified, 606 mapped old coordinate IDs (508 identical IDs), maximum 0 additionally revealed events. 1237 mapped current static relationships: 0 previously misordered; 1300 mapped current prerequisites: 0 previously misordered. Prior file switches 64.
- batch6-grouped-1e7dbec1f3a8 (5ef1f20e9e1caf4a1418fc056c8b0f5ea7efb446): 591 events, 592 prefixes verified, 543 mapped old coordinate IDs (524 identical IDs), maximum 0 additionally revealed events. 1237 mapped current static relationships: 0 previously misordered; 1300 mapped current prerequisites: 0 previously misordered. Prior file switches 64.
The two original previews used numerical replay version 1 and the ungrouped/grouped Batch 6 releases used versions 3/4; session tags identify the exact legacy event lists. Old JSONL record IDs map to the containing grouped range, so resuming midway reveals the full group. Other IDs map by exact range or qualified symbol/path. New prefixes are the smallest prefix containing all distinct previously introduced mapped events. Additional events are counted against distinct mapped events. Prior relationship order uses the first old event mapped to each grouped range.

## Limitations

- Python AST direct definitions, imports, annotations, local constructor and typed receiver inference; nested callbacks stay inside their parent coordinates. No complete Python dispatch/type solver, dynamic callback or runtime trace.
- Explicit graph registrations reconstructed from actual builder statements; conditional routes described separately. Runtime loops are not learning-order cycles.
- Consecutive authored JSONL records are grouped by learning purpose without dropping any source lines or record IDs; conservative literal FROM/JOIN tokens across all gold records are checked against captured physical schema. SQLGlot runtime validation remains application behavior, not an exhaustive static parser here.
- Generated results and verified schema snapshot are excluded as coordinates, but their actual input/output relationships and physical FK evidence are documented. No private rows or DB binary embedded.
- Unresolved typed member calls are listed with exact location. Library calls, dynamic dispatch through provider/graph protocol and injected fake behavior are not exhaustive; absence of an edge does not prove absence of a dependency.
- The learning sequence is reconstructed, not actual within-commit authoring order. Phase revisits and file switches reflect constraints, not a global optimum. Locality-first scheduling is reconstructed for the grouped graph. Counters are derived from actual event IDs.
