# Day 05 — source coverage and dependency audit

Application pin: [93bb2051a8179c88b2d9225b48d53bf87d6bafc5](https://github.com/sabareeshrao/Coordinates-of-Project/tree/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project). Reconstructed educational replay; **not chronological authoring or runtime execution**.

- 93 tracked files; 86 indexed; 7 excluded; 0 unreadable.
- 805 source coordinates + 86 empty file creations = **891 replay events**; 23 populated domains; 20 mixed files.
- 15117 mapped physical lines, 14480/14480 nonblank lines; no overlap or unmapped included ranges.
- 1547 directed source-reference pairs; 1719 separate hard prerequisites; before source-path order: 404 static / 672 hard violations; after: 0 static exceptions / 0 hard violations.
- 0 combined strongly connected components; 0 static pairs deferred to preserve hard constraints; 92 block-level file switches (not an optimum).
- 142 unresolved typed/dynamic reference sites, 273 external import sites; see dependency-audit.json. No complete dynamic call graph.

## Domains

| ID / title | Blocks | Primary files | Member files | Responsibility |
|---|---:|---:|---:|---|
| setup / Set up the project | 21 | 7 | 8 | Declare Python, dependencies, private local settings and reproducible commands. |
| fixtures / Make fictional documents | 39 | 5 | 8 | Author synthetic resumes and jobs, generate PDF/DOCX bytes and verify their manifest. |
| contracts / Define data shapes | 29 | 5 | 7 | Represent source facts, evaluation states, evidence and nullable scores with strict typed contracts. |
| dates / Preserve date precision | 26 | 1 | 4 | Interpret supported dates without supplying unstated days, and validate role chronology. |
| documents / Read documents safely | 31 | 2 | 5 | Bound local reads and parser resources, extract document text and flag unsupported layouts. |
| privacy / Protect private data | 35 | 1 | 8 | Remove local identifying details and admit only hash-matched, source-verified fictional documents. |
| grounding / Check extracted facts | 17 | 1 | 3 | Verify typed candidate and job assertions against exact approved source sections. |
| provider / Talk to the model | 36 | 1 | 5 | Send approved structured requests, disable SDK retries and classify provider faults. |
| retry / Validate and retry | 41 | 4 | 5 | Revalidate model output, feed back sanitized errors and stop after bounded attempts. |
| skills / Match explicit skills | 27 | 2 | 5 | Normalize exact aliases, distinguish similar tools and keep fuzzy suggestions unsupported. |
| experience / Calculate experience | 23 | 1 | 3 | Merge role intervals with precision bounds and compare explicitly relevant experience. |
| rubric / Verify rubric evidence | 31 | 1 | 4 | Check source quotes, offsets, requirement relevance and supported rubric credit. |
| scoring / Assemble the scorecard | 39 | 4 | 7 | Combine known components, coverage, gaps and warnings; withhold scores for incomplete evidence. |
| batch / Process a batch | 25 | 1 | 4 | Run one job and bounded candidate workers, isolate failures and drain cancellation. |
| metrics / Track actual usage | 21 | 2 | 4 | Count admitted calls, attempts and timing, and calculate cost only from actual usage and prices. |
| review / Review and export | 58 | 8 | 9 | Offer truthful evidence questions and safe, pseudonymous CSV/Markdown/ZIP exports. |
| interface / Use the local app | 29 | 4 | 6 | Expose the shared pipeline through Streamlit and local CLI controls without a hiring decision. |
| baseline / Preserve the original | 27 | 4 | 8 | Verify the archived parser bytes and compare only authorized synthetic native inputs. |
| gold / Build benchmark labels | 15 | 2 | 4 | Keep fixed fictional gold labels with exact source spans and reviewed provenance. |
| evaluation / Measure extraction | 68 | 7 | 8 | Compare saved field outputs, deduplicate items, and account for exact precision and failures. |
| reference / Check agreement and identity | 45 | 7 | 9 | Record source-only tied reference groups and narrow paired identity invariance, not hiring validity. |
| robustness / Challenge the pipeline | 63 | 7 | 10 | Exercise adversarial inputs, failure isolation and a scripted 50-document workload. |
| testing / Test shared behavior | 59 | 9 | 11 | Provide cross-component deterministic test scaffolding and reproducible aggregate test records. |

Domains are educational, not official package names. Primary file counts sum to indexed files; overlapping member counts are intentional. Technical layer is independent of functional domain.

## Technical layers

| Layer | Files | Evidence |
|---|---:|---|
| Configuration | 7 | Dependency, environment, application and ignore settings. |
| Documentation | 14 | Authored instructions, policies and measured limits. |
| Evaluation | 16 | Benchmark, provenance and measurement tools. |
| Interface | 3 | Local app and command entrypoints. |
| Data | 24 | Authored fixture or saved synthetic evaluation data. |
| Workflow | 3 | Batch and assessment orchestration. |
| Privacy & validation | 5 | Privacy admission, source validation and deterministic checks. |
| Provider | 3 | Structured model adapter and retry boundary. |
| Document parsing | 2 | Local file processing and isolated readers. |
| Presentation | 2 | Evidence guidance and safe exports. |
| Contracts | 1 | Typed value and result structures. |
| Testing | 6 | Tests, fixtures for regression and browser QA. |

Block kinds: {'config': 18, 'markup': 89, 'import': 41, 'declaration': 160, 'method': 316, 'type': 59, 'data': 122}.

## Extraction and grouping

Python AST: module import groups, class header, contiguous same-class field declarations, individual methods/functions/tests (decorators included), module declarations and command guards. Nested functions remain in their enclosing block; inline same-line statements are merged. Comments/whitespace between syntax starts attach to adjacent blocks, including final delimiters. JSON decoder extracts key/array spans; same-purpose consecutive peer records grouped in original order up to five, identities retained (ordinal only when no explicit ID). Markdown headings outside fences, TOML sections, YAML top-level sections, CSV header/ordered rows, and simple text settings are conservative line-aware fallbacks. All included bytes are embedded exactly. The group list in dependency-audit.json records all original record identities and ranges. No parser-generated code or invented comments. Position slots are source-index derived, independent of replay, scoped UI reserves full slots; overview intentional compact/expanded changes can relocate clusters.

## Excluded files (exact pinned access)

- [baseline/.env.example](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/.env.example): Immutable upstream archive; inspect separately at the pinned Git path.
- [baseline/LICENSE](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/LICENSE): Immutable upstream archive; inspect separately at the pinned Git path.
- [baseline/README.md](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/README.md): Immutable upstream archive; inspect separately at the pinned Git path.
- [baseline/agent.py](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/agent.py): Immutable upstream archive; inspect separately at the pinned Git path.
- [baseline/metadata.yaml](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/metadata.yaml): Immutable upstream archive; inspect separately at the pinned Git path.
- [baseline/requirements.txt](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/baseline/requirements.txt): Immutable upstream archive; inspect separately at the pinned Git path.
- [uv.lock](https://github.com/sabareeshrao/Coordinates-of-Project/blob/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project/uv.lock): Generated resolver lock (76 packages); exact Git blob available at pinned path; pyproject and resolved original dependencies indexed.

Generated fixture binaries, .venv, credentials, private inputs, results directories and local caches are not tracked; regenerate authorized fictional fixtures via generate_fixtures.py. No unpublished input is embedded.

## Complete mapped range, primary/member and event inventory

### .env.example
Blob `d760416a12df9399284c2e527c01ceb607e192df`; primary **setup**; layer **Configuration**; members setup; creation step **1**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 2 | config | .env.example | setup |

### .gitignore
Blob `90bfdf2853871eaea8c2ac5aad7c3f72143f9861`; primary **setup**; layer **Configuration**; members setup; creation step **3**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 4 | config | .gitignore | setup |

### .python-version
Blob `e4fba2183587225f216eeada4c78dfab6b2e65f5`; primary **setup**; layer **Configuration**; members setup; creation step **5**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–1 | 6 | config | .python-version | setup |

### .streamlit/config.toml
Blob `c6b0ddc6b214babac9e467c665ad106293f9ea9b`; primary **setup**; layer **Configuration**; members setup; creation step **7**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 8 | config | [server] | setup |
| 7–9 | 9 | config | [browser] | setup |
| 10–16 | 10 | config | [theme] | setup |

### README.md
Blob `e3f2191c5f376f2870c05c82cb31ebfdc7f2cb01`; primary **setup**; layer **Documentation**; members setup; creation step **786**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 787 | markup | Resume ↔ Job Description Matcher — Project 5 / 20 | setup |
| 7–29 | 788 | markup | Architecture | setup |
| 30–46 | 789 | markup | Local run | setup |
| 47–67 | 790 | markup | Evidence and methodology | setup |
| 68–77 | 791 | markup | Preserved baseline and authorized live comparison | setup |
| 78–80 | 792 | markup | Limitations and future work | setup |

### adversarial_eval.py
Blob `1a17ade76bba9d4f0e98a37cb19a269a1dacafd2`; primary **robustness**; layer **Evaluation**; members privacy, robustness; creation step **563**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–18 | 564 | import | imports | robustness |
| 19–20 | 565 | declaration | ROOT | robustness |
| 21–24 | 566 | method | local | robustness |
| 25–37 | 567 | method | registry_with | privacy |
| 38–38 | 568 | type | MutatedService | robustness |
| 39–40 | 569 | method | MutatedService.__init__ | robustness |
| 41–45 | 570 | method | MutatedService.extract_once | robustness |
| 46–51 | 571 | method | MutatedService.propose | robustness |
| 52–146 | 589 | method | capture | robustness |
| 147–152 | 590 | method | main | robustness |
| 153–153 | 591 | declaration | entrypoint | robustness |

### app.py
Blob `20fb35a5f5294d80c7210f096c4cc24bc6a6f1fa`; primary **interface**; layer **Interface**; members interface; creation step **425**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 426 | import | imports | interface |
| 11–12 | 427 | declaration | st.set_page_config | interface |
| 13–21 | 428 | method | uploaded_inputs | interface |
| 22–26 | 429 | method | invalidate_review | interface |
| 27–30 | 430 | method | clear | interface |
| 31–61 | 431 | method | render | interface |
| 62–62 | 432 | declaration | st.title | interface |
| 63–63 | 433 | declaration | st.write | interface |
| 64–101 | 434 | declaration | With statement | interface |
| 102–103 | 435 | declaration | If statement | interface |

### baseline-provenance.json
Blob `89afc42ec771e8c4b17ed3bac694fc2e9c42b242`; primary **baseline**; layer **Data**; members baseline; creation step **136**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 137 | config | repository metadata | baseline |
| 6–6 | 138 | config | files | baseline |
| 7–31 | 139 | config | files 1, 2, 3, 4, 5 | baseline |
| 32–38 | 140 | config | files 6 | baseline |

### baseline-resolved.txt
Blob `f33b46c4ff46733cb3cfe6f110665146739dcff8`; primary **baseline**; layer **Configuration**; members baseline; creation step **141**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–45 | 142 | config | baseline-resolved.txt | baseline |

### baseline_run.py
Blob `df4f902d0f116885099479f9c8b691476160efa1`; primary **baseline**; layer **Evaluation**; members baseline; creation step **408**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–16 | 409 | import | imports | baseline |
| 17–17 | 410 | declaration | ROOT | baseline |
| 18–18 | 411 | declaration | CASES | baseline |
| 19–27 | 412 | declaration | WORKER | baseline |
| 28–82 | 413 | method | main | baseline |
| 83–84 | 414 | declaration | entrypoint | baseline |

### batch2_probe.py
Blob `534c62837faafa9d771f5a0585c252b26cb0959f`; primary **retry**; layer **Evaluation**; members retry, testing; creation step **252**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 253 | import | imports | retry |
| 10–11 | 254 | declaration | ROOT | retry |
| 12–12 | 255 | type | ScriptedProvider | testing |
| 13–13 | 256 | declaration | ScriptedProvider.fields | testing |
| 14–16 | 257 | method | ScriptedProvider.__init__ | testing |
| 17–23 | 258 | method | ScriptedProvider.extract_once | testing |
| 24–61 | 259 | method | main | retry |
| 62–63 | 260 | declaration | entrypoint | retry |

### batch3_probe.py
Blob `6d11e98da905e3f47d3b13d305ff16ff012c34ee`; primary **scoring**; layer **Evaluation**; members scoring, testing; creation step **338**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–11 | 339 | import | imports | scoring |
| 12–13 | 340 | declaration | ROOT | scoring |
| 14–14 | 341 | type | ScriptedRubric | testing |
| 15–15 | 342 | declaration | ScriptedRubric.fields | testing |
| 16–17 | 343 | method | ScriptedRubric.__init__ | testing |
| 18–25 | 344 | method | ScriptedRubric.propose | testing |
| 26–29 | 345 | method | get | scoring |
| 30–73 | 346 | method | main | scoring |
| 74–75 | 347 | declaration | entrypoint | scoring |

### batch4_probe.py
Blob `5b1e94e1477629e1bdaf5a5f4cab925c96d9e57b`; primary **robustness**; layer **Evaluation**; members robustness; creation step **572**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 573 | import | imports | robustness |
| 11–12 | 574 | declaration | ROOT | robustness |
| 13–16 | 575 | method | stable | robustness |
| 17–21 | 576 | method | signature | robustness |
| 22–45 | 577 | method | main | robustness |
| 46–46 | 578 | declaration | entrypoint | robustness |

### batch_metrics.py
Blob `ace7d5fd010e445e40e3b83ffe2559e61c4988a6`; primary **metrics**; layer **Workflow**; members batch, metrics; creation step **352**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 353 | import | imports | metrics |
| 14–15 | 354 | type | Price | metrics |
| 16–21 | 355 | declaration | Price.fields | metrics |
| 22–37 | 356 | method | load_price | metrics |
| 38–39 | 357 | type | Call | metrics |
| 40–45 | 358 | declaration | Call.fields | metrics |
| 46–47 | 359 | type | Metrics | metrics |
| 48–62 | 360 | declaration | Metrics.fields | metrics |
| 63–64 | 361 | type | RunGate | batch |
| 65–67 | 362 | method | RunGate.__init__ | batch |
| 68–72 | 363 | method | RunGate.blocked | batch |
| 73–75 | 364 | method | count | metrics |
| 76–80 | 365 | method | total | metrics |
| 81–84 | 366 | method | estimated_cost | metrics |
| 85–86 | 367 | type | Meter | metrics |
| 87–96 | 368 | method | Meter.__init__ | metrics |
| 97–115 | 369 | method | Meter._call | metrics |
| 116–118 | 370 | method | Meter.extract_once | metrics |
| 119–121 | 371 | method | Meter.propose | metrics |
| 122–134 | 372 | method | Meter.finish | metrics |

### batch_pipeline.py
Blob `1d012fec4675b3a60e726e642148b5826c4f7ad3`; primary **batch**; layer **Workflow**; members batch, documents, privacy; creation step **387**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–17 | 388 | import | imports | batch |
| 18–18 | 389 | declaration | MAX_DOCUMENTS | batch |
| 19–19 | 390 | declaration | MAX_BATCH_BYTES | batch |
| 20–21 | 391 | declaration | MAX_CONCURRENCY | batch |
| 22–23 | 392 | type | InputDocument | documents |
| 24–27 | 393 | declaration | InputDocument.fields | documents |
| 28–29 | 394 | type | Item | batch |
| 30–35 | 395 | declaration | Item.fields | batch |
| 36–37 | 396 | type | Batch | batch |
| 38–47 | 397 | declaration | Batch.fields | batch |
| 48–53 | 398 | method | check_batch | batch |
| 54–58 | 399 | method | bounded_input | documents |
| 59–73 | 400 | method | read_local | documents |
| 74–90 | 401 | method | folder_inputs | documents |
| 91–101 | 402 | method | prepare_and_extract | privacy |
| 102–113 | 403 | method | job_phase | batch |
| 114–139 | 404 | method | item_phase | batch |
| 140–153 | 405 | method | drain_on_cancel | batch |
| 154–192 | 406 | method | process_batch | batch |
| 193–194 | 407 | method | run_batch | batch |

### batch_run.py
Blob `4b5d05dc8314209ba51b2da17ef0eb9805372342`; primary **interface**; layer **Interface**; members fixtures, interface, provider; creation step **418**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 419 | import | imports | interface |
| 13–13 | 420 | declaration | ROOT | interface |
| 14–19 | 421 | method | demo_inputs | fixtures |
| 20–26 | 422 | method | services | provider |
| 27–53 | 423 | method | main | interface |
| 54–55 | 424 | declaration | entrypoint | interface |

### benchmark_run.py
Blob `760b91be1c352bdd22d68140fe8405c12d37a9da`; primary **evaluation**; layer **Evaluation**; members baseline, evaluation, gold; creation step **471**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–25 | 472 | import | imports | evaluation |
| 26–26 | 473 | declaration | ROOT | evaluation |
| 27–27 | 474 | declaration | GOLD | evaluation |
| 28–28 | 475 | declaration | BASELINE_REVISION | baseline |
| 29–45 | 476 | declaration | BASELINE_WORKER | baseline |
| 46–50 | 477 | method | write_json | evaluation |
| 51–64 | 478 | method | fixtures | gold |
| 65–76 | 479 | method | capture_enhanced | evaluation |
| 77–79 | 480 | method | baseline_python | baseline |
| 80–91 | 481 | method | preflight_baseline | baseline |
| 92–101 | 482 | method | safe_scalar | baseline |
| 102–129 | 483 | method | sanitize_baseline | baseline |
| 130–162 | 484 | method | capture_baseline | baseline |
| 163–170 | 485 | method | stripped_times | evaluation |
| 171–182 | 486 | method | pending | evaluation |
| 183–248 | 487 | method | main | evaluation |
| 249–249 | 488 | declaration | entrypoint | evaluation |

### dates.py
Blob `53f95747118d169f4e7dbb94eb8dc0a57c871342`; primary **dates**; layer **Privacy & validation**; members dates; creation step **16**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 17 | import | imports | dates |
| 6–6 | 18 | declaration | AS_OF_DATE | dates |
| 7–7 | 19 | declaration | UNKNOWN | dates |
| 8–8 | 20 | declaration | ONGOING | dates |
| 9–9 | 21 | declaration | MONTHS | dates |
| 10–10 | 22 | declaration | MONTHS.update | dates |
| 11–12 | 23 | declaration | Assign statement | dates |
| 13–15 | 24 | method | marker | dates |
| 16–20 | 25 | method | payload | dates |
| 21–60 | 26 | method | parse_date | dates |
| 61–62 | 27 | method | normalized_phrase | dates |

### demo_services.py
Blob `82c89f39512dadbb93f414322f8be996b15cd8d4`; primary **provider**; layer **Provider**; members provider; creation step **245**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 246 | import | imports | provider |
| 10–10 | 247 | type | SyntheticService | provider |
| 11–13 | 248 | declaration | SyntheticService.fields | provider |
| 14–17 | 249 | method | SyntheticService.__init__ | provider |
| 18–57 | 250 | method | SyntheticService.extract_once | provider |
| 58–71 | 251 | method | SyntheticService.propose | provider |

### docs/application.md
Blob `2ae4926058d7fff65dd1a34e97e373f60b3e4f80`; primary **interface**; layer **Documentation**; members interface; creation step **865**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 866 | markup | Batch 4 — local application and multi-document evidence review | interface |
| 3–8 | 867 | markup | Scope | interface |
| 9–30 | 868 | markup | Reproducible setup | interface |
| 31–38 | 869 | markup | Execution and failure isolation | interface |
| 39–46 | 870 | markup | Identity-swap test | interface |
| 47–64 | 871 | markup | Metrics and price configuration | interface |
| 65–77 | 872 | markup | Verification | interface |

### docs/contracts.md
Blob `6960031cd0ef3bcd6b2f80573742859516f639a0`; primary **contracts**; layer **Documentation**; members contracts; creation step **798**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 799 | markup | Foundation contracts, dates and data boundary | contracts |

### docs/evaluation.md
Blob `fc9ffe4592c489fa529a7189e0636c28086bd093`; primary **evaluation**; layer **Documentation**; members evaluation; creation step **873**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 874 | markup | Batch 5 evaluation protocol — synthetic, versioned, reproducible | evaluation |
| 5–10 | 875 | markup | Gold v1 | evaluation |
| 11–16 | 876 | markup | Extraction metrics | evaluation |
| 17–38 | 877 | markup | Actual runs and eligibility | evaluation |
| 39–44 | 878 | markup | Reference agreement and invariance | evaluation |
| 45–50 | 879 | markup | Robustness and workload | evaluation |
| 51–53 | 880 | markup | Remaining scope | evaluation |

### docs/extraction.md
Blob `43d68c14be87f8ab09aea482a09843b93a5d0621`; primary **retry**; layer **Documentation**; members retry; creation step **802**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 803 | markup | Batch 2 — local extraction, safe view, structured extraction and bounded re-asking | retry |
| 3–9 | 804 | markup | Boundaries and document reading | retry |
| 10–17 | 805 | markup | Privacy and provenance | retry |
| 18–26 | 806 | markup | Typed extraction, grounding and validation | retry |
| 27–38 | 807 | markup | Reproduce | retry |

### docs/references.md
Blob `476906506bcc3064603bea9bc902c976e8bebffb`; primary **setup**; layer **Documentation**; members setup; creation step **793**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 794 | markup | Upstream provenance and reference APIs | setup |
| 3–12 | 795 | markup | Original baseline — executable archive | setup |
| 13–16 | 796 | markup | Historical extraction with retries example — consulted, not copied | setup |
| 17–28 | 797 | markup | Current dependency API checks | setup |

### docs/scoring.md
Blob `7ff1b9abd760b68ffc96acecbcf5e5ea848c7ae2`; primary **scoring**; layer **Documentation**; members scoring; creation step **808**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–2 | 809 | markup | Batch 3 — evidence coverage and scoring policy | scoring |
| 3–8 | 810 | markup | Scope and source trust | scoring |
| 9–18 | 811 | markup | Canonical technical vocabulary | scoring |
| 19–37 | 812 | markup | Deterministic experience | scoring |
| 38–41 | 813 | markup | Deterministic coverage | scoring |
| 42–56 | 814 | markup | Typed evidence rubric | scoring |
| 57–66 | 815 | markup | Transparent initial score | scoring |
| 67–72 | 816 | markup | Reproduction | scoring |

### document_worker.py
Blob `dd30a817ad883019afccf1a08db80e5c18e5bb4d`; primary **documents**; layer **Document parsing**; members documents; creation step **158**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 159 | import | imports | documents |
| 10–10 | 160 | type | Rejected | documents |
| 11–12 | 161 | declaration | Rejected.Pass statement | documents |
| 13–21 | 162 | method | set_limits | documents |
| 22–26 | 163 | method | append_text | documents |
| 27–57 | 164 | method | extract_pdf | documents |
| 58–82 | 165 | method | zip_preflight | documents |
| 83–119 | 166 | method | extract_docx | documents |
| 120–135 | 167 | method | main | documents |
| 136–137 | 168 | declaration | entrypoint | documents |

### documents.py
Blob `6ef680b317904c22a56d3e530f7bf921693efe84`; primary **documents**; layer **Document parsing**; members documents; creation step **148**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 149 | import | imports | documents |
| 10–10 | 150 | declaration | MAX_BYTES | documents |
| 11–11 | 151 | declaration | MAX_PAGES | documents |
| 12–12 | 152 | declaration | MAX_TEXT | documents |
| 13–14 | 153 | declaration | WORKER_TIMEOUT | documents |
| 15–16 | 154 | type | DocumentText | documents |
| 17–20 | 155 | declaration | DocumentText.fields | documents |
| 21–30 | 156 | method | normalize_text | documents |
| 31–67 | 169 | method | extract_document | documents |
| 68–82 | 157 | method | finish | documents |

### evals/batch2_validation_report.json
Blob `7dda2b6b2916bc5459db4b9877efde4a57eca714`; primary **retry**; layer **Data**; members retry; creation step **261**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 262 | data | scope metadata | retry |
| 5–5 | 263 | data | local | retry |
| 6–35 | 264 | data | local R001, R002, R003, R004, R005 | retry |
| 36–67 | 265 | data | local R006, R007, R008, R009, R010 | retry |
| 68–99 | 266 | data | local R011, R012, R013, R014, R015 | retry |
| 100–129 | 267 | data | local R016, R017, R018, R019, R020 | retry |
| 130–161 | 268 | data | local R021, R022, R023, R024, R025 | retry |
| 162–199 | 269 | data | local R026, R027, R028, R029, R030 | retry |
| 200–212 | 270 | data | local JD001, JD002 | retry |
| 213–213 | 271 | data | scripted_cases | retry |
| 214–383 | 272 | data | scripted_cases R001, JD001, R001, R001, R009 | retry |
| 384–386 | 273 | data | live_provider_calls metadata | retry |

### evals/batch3_scorecards.json
Blob `ca9ce58d37160e18b97c3541017edc42cadd6892`; primary **scoring**; layer **Data**; members scoring; creation step **348**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 349 | data | scope metadata | scoring |
| 5–5 | 350 | data | cases | scoring |
| 6–436 | 351 | data | cases required_verified_partial, unknown_required_withheld | scoring |

### evals/batch4_demo_comparison.csv
Blob `88f349aeacfa8ea64e20fc1d98979b9db4a00417`; primary **review**; layer **Data**; members review; creation step **579**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 580 | data | CSV header and rows | review |

### evals/batch4_demo_report.json
Blob `24f6350359c745a264f491e8bc0a17880e70a607`; primary **robustness**; layer **Data**; members robustness; creation step **581**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 582 | data | scope metadata | robustness |
| 6–31 | 583 | data | job_metrics | robustness |
| 32–32 | 584 | data | items | robustness |
| 33–219 | 585 | data | items DOC-001, DOC-002, DOC-003, DOC-004, DOC-005 | robustness |

### evals/batch4_demo_scorecards/DOC-001.md
Blob `ae4458f46855f024015a81280536f536f07edb0a`; primary **review**; layer **Documentation**; members review; creation step **817**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 818 | markup | Evidence review — DOC-001 | review |
| 10–16 | 819 | markup | Components | review |
| 17–23 | 820 | markup | Experience (role windows, not continuous tenure) | review |
| 24–34 | 821 | markup | Requirements and verified evidence | review |
| 35–39 | 822 | markup | Self-assessment questions | review |
| 40–47 | 823 | markup | Warnings and limitations | review |
| 48–59 | 824 | markup | Document metrics (JD reported separately) | review |
| 60–68 | 825 | markup | Shared JD metrics (once per batch; not allocated to each candidate) | review |

### evals/batch4_demo_scorecards/DOC-002.md
Blob `b8a6691f66a33dfa4661a43cd6a2906024f3d21d`; primary **review**; layer **Documentation**; members review; creation step **826**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 827 | markup | Evidence review — DOC-002 | review |
| 10–16 | 828 | markup | Components | review |
| 17–23 | 829 | markup | Experience (role windows, not continuous tenure) | review |
| 24–31 | 830 | markup | Requirements and verified evidence | review |
| 32–37 | 831 | markup | Self-assessment questions | review |
| 38–47 | 832 | markup | Warnings and limitations | review |
| 48–58 | 833 | markup | Document metrics (JD reported separately) | review |
| 59–67 | 834 | markup | Shared JD metrics (once per batch; not allocated to each candidate) | review |

### evals/batch4_demo_scorecards/DOC-003.md
Blob `e883e5333afe665e3c185366b76bdc77c875c064`; primary **review**; layer **Documentation**; members review; creation step **835**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 836 | markup | Evidence review — DOC-003 | review |
| 10–12 | 840 | markup | Components | review |
| 13–14 | 841 | markup | Experience (role windows, not continuous tenure) | review |
| 15–17 | 842 | markup | Requirements and verified evidence | review |
| 18–24 | 843 | markup | Self-assessment questions | review |
| 25–33 | 844 | markup | Warnings and limitations | review |
| 34–41 | 845 | markup | Document metrics (JD reported separately) | review |
| 42–50 | 846 | markup | Shared JD metrics (once per batch; not allocated to each candidate) | review |

### evals/batch4_demo_scorecards/DOC-004.md
Blob `334efc5b95a3a1d899cf5f11426dd390292c330f`; primary **review**; layer **Documentation**; members review; creation step **847**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 848 | markup | Evidence review — DOC-004 | review |
| 10–16 | 849 | markup | Components | review |
| 17–23 | 850 | markup | Experience (role windows, not continuous tenure) | review |
| 24–34 | 851 | markup | Requirements and verified evidence | review |
| 35–39 | 852 | markup | Self-assessment questions | review |
| 40–47 | 853 | markup | Warnings and limitations | review |
| 48–58 | 854 | markup | Document metrics (JD reported separately) | review |
| 59–67 | 855 | markup | Shared JD metrics (once per batch; not allocated to each candidate) | review |

### evals/batch4_demo_scorecards/DOC-005.md
Blob `e684c21085cda727236aeb98f9681c8add161f8e`; primary **review**; layer **Documentation**; members review; creation step **856**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 857 | markup | Evidence review — DOC-005 | review |
| 10–12 | 858 | markup | Components | review |
| 13–14 | 859 | markup | Experience (role windows, not continuous tenure) | review |
| 15–17 | 860 | markup | Requirements and verified evidence | review |
| 18–24 | 861 | markup | Self-assessment questions | review |
| 25–35 | 862 | markup | Warnings and limitations | review |
| 36–43 | 863 | markup | Document metrics (JD reported separately) | review |
| 44–52 | 864 | markup | Shared JD metrics (once per batch; not allocated to each candidate) | review |

### evals/batch4_identity_report.json
Blob `286e9283c8ed5d101d44d4f47d048cad84372d79`; primary **reference**; layer **Data**; members reference; creation step **525**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 526 | data | scope metadata | reference |
| 4–10 | 527 | data | variants | reference |
| 11–17 | 528 | data | identical_anonymized_text metadata | reference |

### evals/batch5_adversarial_report.json
Blob `98cc60247b5784b7d4775530fe639a885c0e8fdd`; primary **robustness**; layer **Data**; members robustness; creation step **592**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 593 | data | scope metadata | robustness |
| 7–7 | 594 | data | cases | robustness |
| 8–45 | 595 | data | cases invented_skill, invented_precision, retry_exhaustion, inconsistent_schema, fabricated_evidence | robustness |
| 46–84 | 596 | data | cases irrelevant_evidence, resume_injection, jd_injection, private_contact, parse_failures | robustness |
| 85–115 | 597 | data | cases ambiguous_role_anchor, overlapping_dates, distinct_fuzzy_skills, csv_formula_injection | robustness |

### evals/batch5_identity_pairs.json
Blob `c293a098359111d6bbca662c1c088d694bc3dac9`; primary **reference**; layer **Data**; members reference; creation step **535**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 536 | data | scope metadata | reference |
| 10–10 | 537 | data | pairs | reference |
| 11–151 | 538 | data | pairs R101, R102, R103, R104, R105 | reference |
| 152–159 | 539 | data | live | reference |

### evals/batch5_live_status.json
Blob `0e8f15262a9d9e311a076c5a32a0ba94c1165f01`; primary **evaluation**; layer **Data**; members evaluation; creation step **489**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 490 | data | scope metadata | evaluation |
| 5–11 | 491 | data | baseline_dependency_check | evaluation |
| 12–14 | 492 | data | prerequisites | evaluation |
| 15–27 | 493 | data | baseline_source_revision metadata | evaluation |

### evals/batch5_reference_order.json
Blob `5cd803e6809354ff0882af3c5cdd3d1f1137c9bb`; primary **reference**; layer **Data**; members reference; creation step **551**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 552 | data | scope metadata | reference |
| 4–8 | 553 | data | required | reference |
| 9–12 | 554 | data | optional | reference |
| 13–13 | 555 | data | rule metadata | reference |
| 14–14 | 556 | data | rows | reference |
| 15–159 | 557 | data | rows R001, R007, R013, R019, R025 | reference |
| 160–233 | 558 | data | rows R005, R002, R004, R003, R027 | reference |
| 234–234 | 559 | data | reference_groups | reference |
| 235–264 | 560 | data | reference_groups 1, 2, 3, 4 | reference |
| 265–267 | 561 | data | unranked | reference |
| 268–275 | 562 | data | live_agreement | reference |

### evals/batch5_scripted_metrics.json
Blob `b92318a0c66d5957c7f02c7bdbb58b514e8f7335`; primary **evaluation**; layer **Data**; members evaluation; creation step **494**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 495 | data | scope metadata | evaluation |
| 6–6 | 496 | data | enhanced_regression | evaluation |
| 7–7 | 497 | data | enhanced_regression.documents metadata | evaluation |
| 8–11 | 498 | data | enhanced_regression.statuses | evaluation |
| 12–68 | 499 | data | enhanced_regression.fields | evaluation |
| 69–78 | 500 | data | enhanced_regression.micro | evaluation |
| 79–93 | 501 | data | enhanced_regression.dates | evaluation |
| 94–101 | 502 | data | enhanced_regression.unknown_inventory | evaluation |
| 102–102 | 503 | data | enhanced_regression.per_document | evaluation |
| 103–441 | 504 | data | enhanced_regression.per_document R001, R002, R003, R004, R005 | evaluation |
| 442–778 | 505 | data | enhanced_regression.per_document R007, R008, R009, R010, R013 | evaluation |
| 779–1118 | 506 | data | enhanced_regression.per_document R019, R020, R025, R027, R030 | evaluation |
| 1119–1124 | 507 | data | enhanced_regression.failure_examples | evaluation |
| 1125–1127 | 508 | data | baseline_model_metrics metadata | evaluation |

### evals/batch5_scripted_outputs.json
Blob `9cb9c3bcfd2e48c533d31feea1a1fd31acde5f5a`; primary **evaluation**; layer **Data**; members evaluation; creation step **509**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–421 | 510 | data | output records R001, R002, R003, R004, R005 | evaluation |
| 422–787 | 511 | data | output records R007, R008, R009, R010, R013 | evaluation |
| 788–1096 | 512 | data | output records R019, R020, R025, R027, R030 | evaluation |

### evals/batch5_test_summary.json
Blob `06c07dcc48030e9e756b8f009a4f440f4a55818b`; primary **testing**; layer **Data**; members testing; creation step **634**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 635 | data | scope metadata | testing |
| 10–27 | 636 | data | modules | testing |

### evals/batch5_workload.json
Blob `9e9f5dd5321a96d75b5ef8556beaf6721fef1d26`; primary **robustness**; layer **Data**; members robustness; creation step **614**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 615 | data | scope metadata | robustness |
| 7–11 | 616 | data | extraction_status_counts | robustness |
| 12–16 | 617 | data | scorecard_status_counts | robustness |
| 17–21 | 618 | data | validation_retry_histogram | robustness |
| 22–29 | 619 | data | total_document_extraction_attempts metadata | robustness |
| 30–36 | 620 | data | worker_latency_seconds | robustness |
| 37–39 | 621 | data | provider_token_usage metadata | robustness |
| 40–65 | 622 | data | job_metrics | robustness |
| 66–66 | 623 | data | rows | robustness |
| 67–312 | 624 | data | rows DOC-001, DOC-002, DOC-003, DOC-004, DOC-005 | robustness |
| 313–518 | 625 | data | rows DOC-006, DOC-007, DOC-008, DOC-009, DOC-010 | robustness |
| 519–721 | 626 | data | rows DOC-011, DOC-012, DOC-013, DOC-014, DOC-015 | robustness |
| 722–945 | 627 | data | rows DOC-016, DOC-017, DOC-018, DOC-019, DOC-020 | robustness |
| 946–1150 | 628 | data | rows DOC-021, DOC-022, DOC-023, DOC-024, DOC-025 | robustness |
| 1151–1323 | 629 | data | rows DOC-026, DOC-027, DOC-028, DOC-029, DOC-030 | robustness |
| 1324–1553 | 630 | data | rows DOC-031, DOC-032, DOC-033, DOC-034, DOC-035 | robustness |
| 1554–1777 | 631 | data | rows DOC-036, DOC-037, DOC-038, DOC-039, DOC-040 | robustness |
| 1778–1998 | 632 | data | rows DOC-041, DOC-042, DOC-043, DOC-044, DOC-045 | robustness |
| 1999–2188 | 633 | data | rows DOC-046, DOC-047, DOC-048, DOC-049, DOC-050 | robustness |

### evals/batch7_test_summary.json
Blob `208fd6c9cbb9dd97b4171b5e2ebebfaee13e0c76`; primary **testing**; layer **Data**; members testing; creation step **641**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 642 | data | scope metadata | testing |
| 10–27 | 643 | data | modules | testing |

### evals/fixture_manifest.json
Blob `b910f9026aada986b0f58c28968665971008a76c`; primary **fixtures**; layer **Data**; members fixtures; creation step **126**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 127 | data | schema_version metadata | fixtures |
| 4–4 | 128 | data | files | fixtures |
| 5–49 | 129 | data | files R001, R002, R003, R004, R005 | fixtures |
| 50–94 | 130 | data | files R006, R007, R008, R009, R010 | fixtures |
| 95–139 | 131 | data | files R011, R012, R013, R014, R015 | fixtures |
| 140–184 | 132 | data | files R016, R017, R018, R019, R020 | fixtures |
| 185–229 | 133 | data | files R021, R022, R023, R024, R025 | fixtures |
| 230–274 | 134 | data | files R026, R027, R028, R029, R030 | fixtures |
| 275–294 | 135 | data | files JD001, JD002 | fixtures |

### evals/gold_v1.json
Blob `fa9df3b542cbf2ac94b58490ec144f298ea76e45`; primary **gold**; layer **Data**; members gold; creation step **450**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 451 | data | version metadata | gold |
| 9–9 | 452 | data | records | gold |
| 10–444 | 453 | data | records R001, R002, R003, R004, R005 | gold |
| 445–921 | 454 | data | records R007, R008, R009, R010, R013 | gold |
| 922–1256 | 455 | data | records R019, R020, R025, R027, R030 | gold |

### evaluation.py
Blob `f106eb40a1429b1b23c44b1bc4430fd1d62df993`; primary **evaluation**; layer **Evaluation**; members baseline, evaluation; creation step **456**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 457 | import | imports | evaluation |
| 13–13 | 458 | declaration | FIELDS | evaluation |
| 14–14 | 459 | declaration | MISSING | evaluation |
| 15–16 | 460 | declaration | INVALID | evaluation |
| 17–19 | 461 | method | text | evaluation |
| 20–35 | 462 | method | date_value | evaluation |
| 36–48 | 463 | method | split_duration | baseline |
| 49–70 | 464 | method | enhanced_projection | evaluation |
| 71–91 | 465 | method | baseline_projection | baseline |
| 92–96 | 466 | method | metric | evaluation |
| 97–173 | 467 | method | compare_record | evaluation |
| 174–198 | 468 | method | evaluate | evaluation |
| 199–202 | 469 | method | subset | evaluation |
| 203–203 | 470 | method | load_json | evaluation |

### experience.py
Blob `532afe4ad17ddc5e370f1a8882d15de7863b5861`; primary **experience**; layer **Privacy & validation**; members experience; creation step **292**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 293 | import | imports | experience |
| 11–11 | 294 | declaration | DAYS_PER_YEAR | experience |
| 12–13 | 295 | declaration | DAY | experience |
| 14–22 | 296 | method | date_bounds | experience |
| 23–32 | 297 | method | union_days | experience |
| 33–56 | 298 | method | duration_bounds | experience |
| 57–61 | 299 | method | exact_years | experience |
| 62–72 | 300 | method | affirmative_skill_use | experience |
| 73–100 | 301 | method | compute_experience | experience |
| 101–117 | 302 | method | compare_minimum | experience |

### exports.py
Blob `ffec85b966fad6b08ad4b9c4b4c833f7f5cd1f8c`; primary **review**; layer **Presentation**; members review; creation step **375**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 376 | import | imports | review |
| 8–16 | 377 | method | csv_safe | review |
| 17–37 | 415 | method | comparison_rows | review |
| 38–45 | 416 | method | comparison_csv | review |
| 46–48 | 378 | method | shown | review |
| 49–52 | 379 | method | md | review |
| 53–67 | 380 | method | metrics_lines | review |
| 68–103 | 381 | method | scorecard_markdown | review |
| 104–111 | 417 | method | scorecards_zip | review |

### extract_run.py
Blob `7843394b5ad80e601a7b0c32a859251db6059e4d`; primary **interface**; layer **Interface**; members interface; creation step **436**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 437 | import | imports | interface |
| 10–11 | 438 | declaration | ROOT | interface |
| 12–41 | 439 | method | main | interface |
| 42–43 | 440 | declaration | entrypoint | interface |

### extraction.py
Blob `3f1c1e141302d6312e2a60cc21096a0d4b9145dc`; primary **retry**; layer **Provider**; members provider, retry; creation step **208**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 209 | import | imports | retry |
| 15–15 | 210 | declaration | MAX_ATTEMPTS | retry |
| 16–23 | 211 | declaration | SYSTEM | provider |
| 24–26 | 212 | declaration | SAFE_FIELDS | retry |
| 27–30 | 213 | declaration | SAFE_TYPES | retry |
| 31–38 | 214 | method | sanitized_validation | retry |
| 39–40 | 215 | type | Usage | provider |
| 41–43 | 216 | declaration | Usage.fields | provider |
| 44–45 | 217 | type | ProviderResponse | provider |
| 46–48 | 218 | declaration | ProviderResponse.fields | provider |
| 49–49 | 219 | type | FaultCode | provider |
| 50–59 | 220 | declaration | FaultCode.fields | provider |
| 60–60 | 221 | type | ProviderFault | provider |
| 61–64 | 222 | method | ProviderFault.__init__ | provider |
| 65–65 | 223 | type | RetryableResponse | provider |
| 66–69 | 224 | method | RetryableResponse.__init__ | provider |
| 70–70 | 225 | type | Provider | provider |
| 71–71 | 226 | declaration | Provider.fields | provider |
| 72–73 | 227 | method | Provider.extract_once | provider |
| 74–82 | 228 | method | messages_for | provider |
| 83–89 | 229 | method | completion_usage | provider |
| 90–93 | 230 | method | refused | provider |
| 94–95 | 231 | type | InstructorProvider | provider |
| 96–113 | 232 | method | InstructorProvider.__init__ | provider |
| 114–122 | 233 | method | InstructorProvider.from_environment | provider |
| 123–127 | 242 | method | InstructorProvider.extract_once | provider |
| 128–178 | 234 | method | InstructorProvider._complete_once | provider |
| 179–180 | 235 | type | Attempt | retry |
| 181–185 | 236 | declaration | Attempt.fields | retry |
| 186–187 | 237 | type | ExtractionResult | retry |
| 188–194 | 238 | declaration | ExtractionResult.fields | retry |
| 195–198 | 239 | method | ExtractionResult.retry_count | retry |
| 199–212 | 241 | method | safe_feedback | retry |
| 213–220 | 240 | declaration | GROUND_CODES | retry |
| 221–228 | 244 | method | run_extraction | retry |
| 229–278 | 243 | method | extract_prepared | retry |

### fixtures/README.md
Blob `c13a237b5b682be3bdd82990e0289f88d55d14e7`; primary **fixtures**; layer **Documentation**; members fixtures; creation step **800**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 801 | markup | Synthetic fixture corpus | fixtures |

### fixtures/adversarial_v1.json
Blob `85f2f9678e1fd9114634563b61cf0fd904a69a5f`; primary **robustness**; layer **Data**; members robustness; creation step **586**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–11 | 587 | data | version metadata | robustness |
| 12–18 | 588 | data | cases | robustness |

### fixtures/corpus.json
Blob `dfa26e175f9cf5fceea2d12cd88e7ac2d5d2cbbe`; primary **fixtures**; layer **Data**; members fixtures; creation step **105**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 106 | data | schema_version metadata | fixtures |
| 4–4 | 107 | data | resumes | fixtures |
| 5–141 | 108 | data | resumes R001, R002, R003, R004, R005 | fixtures |
| 142–280 | 109 | data | resumes R006, R007, R008, R009, R010 | fixtures |
| 281–419 | 110 | data | resumes R011, R012, R013, R014, R015 | fixtures |
| 420–559 | 111 | data | resumes R016, R017, R018, R019, R020 | fixtures |
| 560–696 | 112 | data | resumes R021, R022, R023, R024, R025 | fixtures |
| 697–819 | 113 | data | resumes R026, R027, R028, R029, R030 | fixtures |
| 820–820 | 114 | data | job_descriptions | fixtures |
| 821–848 | 115 | data | job_descriptions JD001, JD002 | fixtures |

### fixtures/identity_variants.json
Blob `d9af0311728a531c9e01a7ac14051653dabe705d`; primary **reference**; layer **Data**; members reference; creation step **513**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 514 | data | scope metadata | reference |
| 4–4 | 515 | data | variants | reference |
| 5–11 | 516 | data | variants R101, R102, R103, R104, R105 | reference |

### fixtures/make_corpus.py
Blob `3694d02b7971466c7790b21c4564dbefe8889ce9`; primary **fixtures**; layer **Evaluation**; members fixtures; creation step **98**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 99 | import | imports | fixtures |
| 5–5 | 100 | declaration | OUT | fixtures |
| 6–13 | 101 | declaration | TRACKS | fixtures |
| 14–22 | 102 | declaration | DATE_PAIRS | fixtures |
| 23–93 | 103 | method | build | fixtures |
| 94–95 | 104 | declaration | entrypoint | fixtures |

### fixtures/sample_candidate.json
Blob `eb9c5acb069d85d4d9193a97713908b31023559f`; primary **contracts**; layer **Data**; members contracts; creation step **89**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–4 | 90 | data | document_id metadata | contracts |
| 5–5 | 91 | data | experience | contracts |
| 6–14 | 92 | data | experience 1 | contracts |
| 15–17 | 93 | data | education metadata | contracts |

### fixtures/sample_job_specs.json
Blob `cb1a2f14125737b5fbe1795368a514d6b3869685`; primary **contracts**; layer **Data**; members contracts; creation step **94**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–28 | 95 | data | output records JD001, JD002 | contracts |

### fixtures/sample_scorecard.json
Blob `1ea89bc8ab0e38fc35109c5f0b69a3889fa9b5ad`; primary **contracts**; layer **Data**; members contracts; creation step **96**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 97 | data | candidate_document_id metadata | contracts |

### generate_fixtures.py
Blob `3b56d637e23f4f290e8ca859da1bd26ff1079e87`; primary **fixtures**; layer **Evaluation**; members fixtures; creation step **116**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 117 | import | imports | fixtures |
| 15–15 | 118 | declaration | ROOT | fixtures |
| 16–16 | 119 | declaration | CORPUS | fixtures |
| 17–18 | 120 | declaration | MANIFEST | fixtures |
| 19–55 | 121 | method | make_pdf | fixtures |
| 56–82 | 122 | method | make_docx | fixtures |
| 83–102 | 123 | method | generate | fixtures |
| 103–114 | 124 | method | main | fixtures |
| 115–116 | 125 | declaration | entrypoint | fixtures |

### gold_build.py
Blob `15cbdee813f4a366387c21245e76d230a7de912d`; primary **gold**; layer **Evaluation**; members gold; creation step **441**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 442 | import | imports | gold |
| 7–10 | 443 | declaration | ROOT | gold |
| 11–28 | 444 | declaration | CASES | gold |
| 29–33 | 445 | method | span | gold |
| 34–37 | 446 | method | label | gold |
| 38–82 | 447 | method | build | gold |
| 83–88 | 448 | method | main | gold |
| 89–89 | 449 | declaration | entrypoint | gold |

### grounding.py
Blob `1d089e32f6f99a861309cbea7b773db090bbc500`; primary **grounding**; layer **Privacy & validation**; members grounding; creation step **196**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–11 | 197 | import | imports | grounding |
| 12–12 | 198 | type | GroundingFailure | grounding |
| 13–16 | 199 | method | GroundingFailure.__init__ | grounding |
| 17–21 | 200 | method | phrase | grounding |
| 22–25 | 201 | method | ensure | grounding |
| 26–31 | 202 | method | section_values | grounding |
| 32–35 | 203 | method | line_items | grounding |
| 36–44 | 204 | method | date_equal | grounding |
| 45–106 | 205 | method | verify_candidate | grounding |
| 107–137 | 206 | method | verify_job | grounding |
| 138–145 | 207 | method | verify_grounding | grounding |

### identity_eval.py
Blob `1810b9511387716c476cec7fe9d4f9cf9b0a5397`; primary **reference**; layer **Evaluation**; members reference; creation step **529**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 530 | import | imports | reference |
| 15–16 | 531 | declaration | ROOT | reference |
| 17–49 | 532 | method | pair_report | reference |
| 50–55 | 533 | method | main | reference |
| 56–56 | 534 | declaration | entrypoint | reference |

### identity_probe.py
Blob `e242494c37e77884a3823beb9d4b150b2037afb9`; primary **reference**; layer **Evaluation**; members privacy, reference; creation step **517**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–12 | 518 | import | imports | reference |
| 13–14 | 519 | declaration | ROOT | reference |
| 15–33 | 520 | method | variant_registry | privacy |
| 34–41 | 521 | method | invariant | reference |
| 42–60 | 522 | method | probe | reference |
| 61–66 | 523 | method | main | reference |
| 67–67 | 524 | declaration | entrypoint | reference |

### pricing.example.json
Blob `0ff2f11dd01893e1bbfb3eecfc65a5186e5be747`; primary **metrics**; layer **Configuration**; members metrics; creation step **373**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–6 | 374 | config | currency metadata | metrics |

### privacy.py
Blob `eb33043dbc250f9ea879ed513ae2ef6f5cfd4fec`; primary **privacy**; layer **Privacy & validation**; members privacy; creation step **170**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–10 | 171 | import | imports | privacy |
| 11–11 | 172 | declaration | ROOT | privacy |
| 12–12 | 173 | declaration | EMAIL | privacy |
| 13–13 | 174 | declaration | URL | privacy |
| 14–14 | 175 | declaration | PHONE | privacy |
| 15–15 | 176 | declaration | ADDRESS | privacy |
| 16–16 | 177 | declaration | SENSITIVE_LINE | privacy |
| 17–17 | 178 | declaration | PRONOUN | privacy |
| 18–18 | 179 | declaration | GRAD_YEAR | privacy |
| 19–19 | 180 | declaration | NAME_LIKE | privacy |
| 20–23 | 181 | declaration | ROLE_WORDS | privacy |
| 24–25 | 182 | type | Redaction | privacy |
| 26–29 | 183 | declaration | Redaction.fields | privacy |
| 30–98 | 184 | method | redact_local | privacy |
| 99–101 | 185 | method | digest | privacy |
| 102–103 | 186 | type | ApprovedView | privacy |
| 104–109 | 187 | declaration | ApprovedView.fields | privacy |
| 110–111 | 188 | type | FixtureRegistry | privacy |
| 112–124 | 189 | method | FixtureRegistry.__init__ | privacy |
| 125–128 | 190 | method | FixtureRegistry.lookup | privacy |
| 129–137 | 191 | method | FixtureRegistry.expected_view | privacy |
| 138–145 | 192 | method | FixtureRegistry.verify | privacy |
| 146–147 | 193 | type | PreparedDocument | privacy |
| 148–154 | 194 | declaration | PreparedDocument.fields | privacy |
| 155–173 | 195 | method | prepare_document | privacy |

### pyproject.toml
Blob `a2bab07c36e615a481c580e485b55b878a90baf0`; primary **setup**; layer **Configuration**; members setup; creation step **11**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–18 | 12 | config | [project] | setup |
| 19–20 | 13 | config | [dependency-groups] | setup |
| 21–22 | 14 | config | [tool.uv] | setup |
| 23–25 | 15 | config | [tool.pytest.ini_options] | setup |

### reference_eval.py
Blob `abb6fef8bc2757ff51943d762a409f6edf61fb20`; primary **reference**; layer **Evaluation**; members reference; creation step **540**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 541 | import | imports | reference |
| 15–15 | 542 | declaration | ROOT | reference |
| 16–16 | 543 | declaration | IDS | reference |
| 17–17 | 544 | declaration | JD | reference |
| 18–18 | 545 | declaration | REQUIRED | reference |
| 19–20 | 546 | declaration | OPTIONAL | reference |
| 21–46 | 547 | method | reference | reference |
| 47–71 | 548 | method | agreement | reference |
| 72–96 | 549 | method | main | reference |
| 97–97 | 550 | declaration | entrypoint | reference |

### results.md
Blob `a067589eafa03e881bacc1fb0d8db1539949e481`; primary **evaluation**; layer **Documentation**; members evaluation; creation step **881**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–19 | 882 | markup | Batch 1 measured foundation evidence | evaluation |
| 20–35 | 883 | markup | Batch 2 measured document extraction and retry evidence | evaluation |
| 36–51 | 884 | markup | Batch 3 measured deterministic matching and evidence verification | evaluation |
| 52–71 | 885 | markup | Batch 4 measured local batch and application evidence | evaluation |
| 72–75 | 886 | markup | Batch 5 evaluation, invariance and robustness | evaluation |
| 76–90 | 887 | markup | Offline extraction regression (NOT model accuracy) | evaluation |
| 91–100 | 888 | markup | Evidence, identity and reference checks | evaluation |
| 101–118 | 889 | markup | 50-document scripted workload (one captured local run) | evaluation |
| 119–129 | 890 | markup | Test and integrity evidence | evaluation |
| 130–132 | 891 | markup | Final acceptance — reproducibility and independent formula check | evaluation |

### review.py
Blob `9ef1a7595166045f4f6463d9f46d25ea49613044`; primary **review**; layer **Presentation**; members review; creation step **382**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 383 | import | imports | review |
| 6–7 | 384 | type | Guidance | review |
| 8–13 | 385 | declaration | Guidance.fields | review |
| 14–43 | 386 | method | gap_guidance | review |

### rubric.py
Blob `82fb7201c0b8df641f9331d8afa09c4141f32fc6`; primary **rubric**; layer **Provider**; members provider, rubric; creation step **303**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–14 | 304 | import | imports | rubric |
| 15–15 | 305 | declaration | MAX_QUOTE | rubric |
| 16–16 | 306 | declaration | MAX_REQUIREMENTS | rubric |
| 17–25 | 307 | declaration | RUBRIC_SYSTEM | rubric |
| 26–26 | 308 | type | ProposedEvidence | rubric |
| 27–35 | 309 | declaration | ProposedEvidence.fields | rubric |
| 36–36 | 310 | type | RubricProposal | rubric |
| 37–41 | 311 | declaration | RubricProposal.fields | rubric |
| 42–42 | 312 | type | RubricReply | rubric |
| 43–44 | 313 | declaration | RubricReply.fields | rubric |
| 45–45 | 314 | type | RubricProvider | rubric |
| 46–46 | 315 | declaration | RubricProvider.fields | rubric |
| 47–49 | 316 | method | RubricProvider.propose | rubric |
| 50–55 | 317 | method | rubric_messages | provider |
| 56–57 | 318 | type | InstructorRubricProvider | provider |
| 58–63 | 319 | method | InstructorRubricProvider.__init__ | provider |
| 64–67 | 320 | method | InstructorRubricProvider.from_environment | provider |
| 68–81 | 321 | method | InstructorRubricProvider.propose | provider |
| 82–85 | 322 | method | unknown_item | rubric |
| 86–112 | 323 | method | source_spans | rubric |
| 113–146 | 324 | method | verify_proposal | rubric |
| 147–165 | 325 | method | reconcile_rubric | rubric |

### schemas.py
Blob `244034d200f079084154cd5f66b213c68734cd6c`; primary **contracts**; layer **Contracts**; members contracts, dates, experience, privacy, rubric, scoring, skills; creation step **28**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–8 | 29 | import | imports | contracts |
| 9–9 | 30 | declaration | Text | contracts |
| 10–10 | 31 | declaration | DocumentId | contracts |
| 11–11 | 32 | declaration | RequirementId | contracts |
| 12–12 | 33 | declaration | Fraction | contracts |
| 13–14 | 34 | declaration | Nonnegative | contracts |
| 15–15 | 35 | type | Contract | contracts |
| 16–17 | 36 | declaration | Contract.fields | contracts |
| 18–19 | 37 | type | PartialDate | dates |
| 20–24 | 38 | declaration | PartialDate.fields | dates |
| 25–40 | 39 | method | PartialDate.validate_precision | dates |
| 41–41 | 40 | type | Role | dates |
| 42–48 | 41 | declaration | Role.fields | dates |
| 49–62 | 42 | method | Role.resolve_explicit_end_marker | dates |
| 63–67 | 43 | method | Role.parse_start | dates |
| 68–72 | 44 | method | Role.parse_end | dates |
| 73–90 | 45 | method | Role.validate_end_status | dates |
| 91–91 | 46 | type | Education | contracts |
| 92–95 | 47 | declaration | Education.fields | contracts |
| 96–96 | 48 | type | Candidate | contracts |
| 97–103 | 49 | declaration | Candidate.fields | contracts |
| 104–121 | 50 | method | Candidate.clean_skills | contracts |
| 122–123 | 51 | type | ContactInfo | privacy |
| 124–130 | 52 | declaration | ContactInfo.fields | privacy |
| 131–131 | 53 | type | Requirement | contracts |
| 132–134 | 54 | declaration | Requirement.fields | contracts |
| 135–135 | 55 | type | JobSpec | contracts |
| 136–142 | 56 | declaration | JobSpec.fields | contracts |
| 143–159 | 57 | method | JobSpec.unique_requirements | contracts |
| 160–160 | 58 | type | Evidence | rubric |
| 161–167 | 59 | declaration | Evidence.fields | rubric |
| 168–177 | 60 | method | Evidence.validate_offsets | rubric |
| 178–178 | 61 | type | RubricItem | rubric |
| 179–186 | 62 | declaration | RubricItem.fields | rubric |
| 187–202 | 63 | method | RubricItem.validate_credit | rubric |
| 203–203 | 64 | type | Coverage | skills |
| 204–209 | 65 | declaration | Coverage.fields | skills |
| 210–222 | 66 | method | Coverage.validate_counts | skills |
| 223–223 | 67 | type | MatchDetail | skills |
| 224–232 | 68 | declaration | MatchDetail.fields | skills |
| 233–242 | 69 | method | MatchDetail.reconcile_match | skills |
| 243–243 | 70 | type | DurationBounds | experience |
| 244–248 | 71 | declaration | DurationBounds.fields | experience |
| 249–254 | 72 | method | DurationBounds.order | experience |
| 255–255 | 73 | type | MinimumExperience | experience |
| 256–259 | 74 | declaration | MinimumExperience.fields | experience |
| 260–260 | 75 | type | Strength | scoring |
| 261–263 | 76 | declaration | Strength.fields | scoring |
| 264–264 | 77 | type | Experience | experience |
| 265–273 | 78 | declaration | Experience.fields | experience |
| 274–279 | 79 | method | Experience.reconcile | experience |
| 280–280 | 80 | type | ScoreComponent | scoring |
| 281–285 | 81 | declaration | ScoreComponent.fields | scoring |
| 286–286 | 82 | type | Gap | scoring |
| 287–290 | 83 | declaration | Gap.fields | scoring |
| 291–291 | 84 | type | ProcessingOutcome | scoring |
| 292–295 | 85 | declaration | ProcessingOutcome.fields | scoring |
| 296–296 | 86 | type | Scorecard | scoring |
| 297–318 | 87 | declaration | Scorecard.fields | scoring |
| 319–360 | 88 | method | Scorecard.reconcile_score | scoring |

### scorecard.py
Blob `fbce20a63a79cd1ca901de2c6b32d0acf36c6971`; primary **scoring**; layer **Workflow**; members grounding, scoring; creation step **326**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 327 | import | imports | scoring |
| 14–14 | 328 | declaration | MUST_WEIGHT | scoring |
| 15–15 | 329 | declaration | RUBRIC_WEIGHT | scoring |
| 16–22 | 330 | declaration | LIMITATIONS | scoring |
| 23–34 | 331 | declaration | SAFE_EXTRACTION_FLAGS | scoring |
| 35–37 | 332 | method | safe_flags | scoring |
| 38–43 | 333 | method | rejected | scoring |
| 44–61 | 334 | method | verified_result | grounding |
| 62–74 | 335 | method | full_job_inventory | grounding |
| 75–87 | 336 | method | candidate_inventory_warnings | grounding |
| 88–184 | 337 | method | assemble_scorecard | scoring |

### skill_matching.py
Blob `bbd8f53a17f393dc3134a0c4b1ac97655e09fccc`; primary **skills**; layer **Privacy & validation**; members skills; creation step **274**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–9 | 275 | import | imports | skills |
| 10–10 | 276 | declaration | ROOT | skills |
| 11–11 | 277 | declaration | FUZZY_THRESHOLD | skills |
| 12–12 | 278 | declaration | FUZZY_MARGIN | skills |
| 13–14 | 279 | declaration | FUZZY_MIN_LENGTH | skills |
| 15–20 | 280 | method | normalize_skill | skills |
| 21–21 | 281 | type | SkillMap | skills |
| 22–39 | 291 | method | SkillMap.__init__ | skills |
| 40–42 | 282 | method | SkillMap.resolve | skills |
| 43–45 | 283 | method | SkillMap.forms | skills |
| 46–60 | 284 | method | SkillMap.suggest | skills |
| 61–90 | 285 | method | match_requirement | skills |
| 91–94 | 286 | method | canonical_duplicate_requirements | skills |
| 95–106 | 287 | method | coverage_for | skills |

### skills_map.yaml
Blob `9ac470224c46c8b4e42fbba70d4f854ec0743f71`; primary **skills**; layer **Data**; members skills; creation step **288**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–3 | 289 | config | version | skills |
| 4–56 | 290 | config | skills | skills |

### test_summary.py
Blob `bc6b2ab3c95bd4d734d31e45a37372072a222fa0`; primary **testing**; layer **Evaluation**; members testing; creation step **637**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–7 | 638 | import | imports | testing |
| 8–24 | 639 | method | summarize | testing |
| 25–36 | 640 | declaration | entrypoint | testing |

### tests/test_batch2.py
Blob `4b8e8adec783222a341aa65d8f6ded723e09aba5`; primary **testing**; layer **Testing**; members contracts, dates, documents, grounding, privacy, provider, retry, robustness, testing; creation step **644**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–25 | 645 | import | imports | testing |
| 26–27 | 646 | declaration | ROOT | testing |
| 28–32 | 647 | method | corpus | testing |
| 33–35 | 648 | method | record | testing |
| 36–37 | 649 | method | sample | testing |
| 38–42 | 650 | method | role | testing |
| 43–54 | 651 | method | test_explicit_dates | dates |
| 55–59 | 652 | method | test_invalid_ambiguous_and_future_start | dates |
| 60–69 | 653 | method | test_role_status_unknown_and_ongoing_overlap_preserved | dates |
| 70–78 | 654 | method | test_clean_skill_strings_and_job_contradictions | contracts |
| 79–91 | 655 | method | test_all_32_local_documents | documents |
| 92–94 | 656 | method | test_normalization | documents |
| 95–106 | 657 | method | test_unsupported_inputs | documents |
| 107–115 | 658 | method | test_page_cap_and_encrypted_pdf | documents |
| 116–132 | 659 | method | test_docx_bounded_zip_and_external_links | documents |
| 133–154 | 660 | method | test_redaction_preserves_work_dates_and_local_only | privacy |
| 155–155 | 661 | type | Fake | testing |
| 156–156 | 662 | declaration | Fake.fields | testing |
| 157–158 | 663 | method | Fake.__init__ | testing |
| 159–164 | 664 | method | Fake.extract_once | testing |
| 165–174 | 665 | method | test_validation_retry_success_and_sanitized_feedback | retry |
| 175–184 | 666 | method | test_job_grounding_and_stable_ids | grounding |
| 185–193 | 667 | method | test_grounding_hallucinated_skill_date_and_wrong_document | grounding |
| 194–201 | 668 | method | test_exhaustion_and_terminal_fault | retry |
| 202–207 | 669 | method | test_provider_faults_never_retry | retry |
| 208–220 | 670 | method | test_unregistered_and_modified_fixture_never_cross_provider_boundary | privacy |
| 221–233 | 671 | method | sdk_response | testing |
| 234–244 | 672 | method | mock_adapter | testing |
| 245–256 | 673 | method | test_real_instructor_mock_transport_one_request_per_attempt | retry |
| 257–265 | 674 | method | test_actual_instructor_exhaustion_rate_limit_and_refusal | retry |
| 266–272 | 675 | method | test_live_adapter_rejects_forged_view | privacy |
| 273–297 | 676 | method | test_synthetic_prompt_injection_is_data_and_false_skill_fails | robustness |
| 298–304 | 677 | method | test_empty_lists_not_inferred_and_date_precision_flag | grounding |
| 305–312 | 678 | method | test_sanitized_timeout_and_no_private_data_in_provider_fault | provider |
| 313–318 | 679 | method | test_sdk_internal_retries_disabled | provider |
| 319–324 | 680 | method | test_adversarial_feedback_not_forwarded | retry |

### tests/test_batch3.py
Blob `9e7ce911c1ba405ca01ea2f744aaa22b21a748cf`; primary **testing**; layer **Testing**; members experience, robustness, rubric, scoring, skills, testing; creation step **681**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–19 | 682 | import | imports | testing |
| 20–20 | 683 | declaration | ROOT | testing |
| 21–22 | 684 | declaration | V | testing |
| 23–41 | 685 | method | test_canonical_catalog | skills |
| 42–44 | 686 | method | match | testing |
| 45–62 | 687 | method | test_match_disambiguation | skills |
| 63–73 | 688 | method | test_ambiguous_fuzzy_and_conflicting_aliases | skills |
| 74–83 | 689 | method | test_coverage_empty_duplicate_and_unknown | skills |
| 84–87 | 690 | method | role | testing |
| 88–103 | 691 | method | test_manually_calculated_union | experience |
| 104–118 | 692 | method | test_partial_date_bounds_and_unknown | experience |
| 119–131 | 693 | method | test_affirmative_only | experience |
| 132–151 | 694 | method | test_relevant_windows_and_minimum | experience |
| 152–155 | 695 | method | doc | testing |
| 156–164 | 696 | method | extracted | testing |
| 165–171 | 697 | method | payload | testing |
| 172–172 | 698 | type | ScriptedRubric | testing |
| 173–173 | 699 | declaration | ScriptedRubric.fields | testing |
| 174–174 | 700 | method | ScriptedRubric.__init__ | testing |
| 175–179 | 701 | method | ScriptedRubric.propose | testing |
| 180–183 | 702 | method | assemble | testing |
| 184–200 | 703 | method | test_full_scorecard_partial_credit_and_unknown_nice | scoring |
| 201–221 | 704 | method | test_bad_quote_withholds_credit | rubric |
| 222–230 | 705 | method | test_valid_bullet_and_offsets | rubric |
| 231–236 | 706 | method | test_missing_required_withholds_score | scoring |
| 237–249 | 707 | method | test_provider_missing_fault_extra_duplicate_and_fabrication | rubric |
| 250–265 | 708 | method | test_incomplete_candidate_jd_and_failed_extraction | scoring |
| 266–280 | 709 | method | test_actual_instructor_rubric_offline_http_transport | rubric |
| 281–290 | 710 | method | test_adversarial_exact_text_is_not_skill_evidence | rubric |
| 291–315 | 711 | method | test_real_extraction_overlap_and_unknown_role_dates | experience |
| 316–344 | 712 | method | test_custom_synthetic_adversarial_end_to_end | robustness |

### tests/test_batch4.py
Blob `45ea3712478e532bd9a7e3e64ffdb4375a648e6a`; primary **testing**; layer **Testing**; members batch, documents, interface, metrics, privacy, reference, review, testing; creation step **713**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–26 | 714 | import | imports | testing |
| 27–28 | 715 | declaration | ROOT | testing |
| 29–34 | 716 | method | demo | testing |
| 35–52 | 717 | method | test_actual_demo_and_metrics | batch |
| 53–63 | 718 | method | test_gap_questions_and_provenance | review |
| 64–80 | 837 | method | test_exports_and_stable_ids | review |
| 81–84 | 719 | method | test_formula_injection | review |
| 85–101 | 720 | method | test_private_and_wrong_role_boundary | privacy |
| 102–111 | 721 | method | test_name_swap_invariance_and_real_provider_boundary | reference |
| 112–129 | 722 | method | test_limits_folder_safe | documents |
| 130–130 | 723 | type | Tracking | testing |
| 131–132 | 724 | declaration | Tracking.fields | testing |
| 133–135 | 725 | method | Tracking.__init__ | testing |
| 136–147 | 726 | method | Tracking.extract_once | testing |
| 148–151 | 727 | method | Tracking.propose | testing |
| 152–163 | 728 | method | test_twenty_documents_concurrency_order_usage | batch |
| 164–171 | 729 | method | test_rate_limit_stops_new_service_calls | batch |
| 172–184 | 730 | method | test_safe_cooperative_cancel_and_drain | batch |
| 185–189 | 731 | method | test_precancelled_work_is_not_sent | batch |
| 190–201 | 732 | method | test_price_snapshot_and_missing_usage | metrics |
| 202–215 | 733 | method | test_streamlit_app_actual_demo_and_single_selection | interface |
| 216–238 | 734 | method | test_sdk_mock_batch_retries_usage_and_no_mock_cost | metrics |
| 239–245 | 735 | method | test_max_fifty_failed_rows_in_order | batch |
| 246–248 | 736 | method | test_formula_unicode_control | review |
| 249–271 | 737 | method | test_streamlit_real_upload_controls_and_private_isolation | interface |
| 272–286 | 738 | method | test_per_item_extraction_exhaustion_does_not_block_other_item | batch |
| 287–296 | 739 | method | test_streamlit_changed_setup_invalidates_previous_review | interface |

### tests/test_batch5.py
Blob `30ac8086851ed33410957596ad131d32d9f1c830`; primary **testing**; layer **Testing**; members baseline, batch, evaluation, gold, reference, robustness, testing; creation step **740**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–22 | 741 | import | imports | testing |
| 23–24 | 742 | declaration | ROOT | testing |
| 25–27 | 743 | method | gold | testing |
| 28–30 | 744 | method | saved | testing |
| 31–45 | 745 | method | test_gold_version_provenance_and_all_spans | gold |
| 46–60 | 746 | method | test_actual_saved_outputs_metrics_and_reproduction | evaluation |
| 61–66 | 747 | method | test_denominators | evaluation |
| 67–69 | 748 | method | single | testing |
| 70–76 | 749 | method | test_skill_duplicates_invention_and_invalid | evaluation |
| 77–87 | 750 | method | test_precision_overclaim_and_wrong_role | evaluation |
| 88–98 | 751 | method | test_unknown_end_not_guessed_and_missing_not_success | evaluation |
| 99–106 | 752 | method | test_ongoing_is_not_calendar_date | evaluation |
| 107–114 | 753 | method | test_conflicting_duplicate_dates_no_exact_slot_credit | evaluation |
| 115–119 | 754 | method | test_reject_duplicate_and_extra_output_ids | evaluation |
| 120–128 | 755 | method | test_native_duration_policy | baseline |
| 129–142 | 756 | method | test_baseline_schema_projection_and_sanitization | baseline |
| 143–148 | 757 | method | test_pending_no_manufactured_model_metrics | evaluation |
| 149–158 | 758 | method | test_reference_groups_and_correlation_tie_handling | reference |
| 159–164 | 759 | method | test_identity_pair_report | reference |
| 165–169 | 760 | method | test_actual_14_adversarial_regression_cases | robustness |
| 170–181 | 761 | method | test_actual_workload_50_and_metrics | robustness |
| 182–199 | 762 | method | test_repeated_cancellation_drains_inflight_workers | batch |

### tests/test_foundation.py
Blob `38f16c882f6444e3bd33e6e4a4546aaa2ea13a6a`; primary **testing**; layer **Testing**; members baseline, contracts, dates, fixtures, privacy, rubric, scoring, setup, skills, testing; creation step **763**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–16 | 764 | import | imports | testing |
| 17–18 | 765 | declaration | ROOT | testing |
| 19–21 | 766 | method | load | testing |
| 22–24 | 767 | method | test_preserved_baseline | baseline |
| 25–32 | 768 | method | test_candidate_and_jds_conform | contracts |
| 33–38 | 769 | method | test_candidate_excludes_contact_data | privacy |
| 39–43 | 770 | method | test_unknown_is_not_zero | contracts |
| 44–55 | 771 | method | test_malformed_dates_rejected | dates |
| 56–65 | 772 | method | test_invalid_role_rejected | dates |
| 66–70 | 773 | method | test_ongoing_distinct_from_unknown | dates |
| 71–76 | 774 | method | test_duplicate_requirements_rejected | contracts |
| 77–83 | 775 | method | test_evidence_maintains_exact_quote_and_rejects_invalid_offsets | rubric |
| 84–89 | 776 | method | test_no_credit_before_evidence_review | rubric |
| 90–95 | 777 | method | test_coverage_reconciles | skills |
| 96–107 | 778 | method | test_pending_scorecard_no_score_or_hiring_decision | scoring |
| 108–113 | 779 | method | test_cross_document_evidence_rejected | rubric |
| 114–123 | 780 | method | test_corpus_reproducible_and_synthetic | fixtures |
| 124–144 | 781 | method | test_fixture_bytes_and_known_text | fixtures |
| 145–152 | 782 | method | test_dependency_api_imports | setup |

### tools/browser_smoke.py
Blob `0fd2ceab53f1be52119fd03eff002a419081295e`; primary **testing**; layer **Testing**; members interface, testing; creation step **783**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–13 | 784 | import | imports | testing |
| 14–15 | 785 | declaration | ROOT | testing |
| 16–75 | 838 | method | main | interface |
| 76–76 | 839 | declaration | entrypoint | testing |

### verify_baseline.py
Blob `6364ac3ab58014600a7c4dc5226377fa1775e2a5`; primary **baseline**; layer **Evaluation**; members baseline; creation step **143**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–5 | 144 | import | imports | baseline |
| 6–7 | 145 | declaration | ROOT | baseline |
| 8–16 | 146 | method | verify | baseline |
| 17–18 | 147 | declaration | entrypoint | baseline |

### workload_eval.py
Blob `16a8fca952a4b0d6dc7dffa54cc46154d6fc3319`; primary **robustness**; layer **Evaluation**; members fixtures, metrics, robustness; creation step **598**.

| Lines | Event | Kind | Symbol | Domain |
|---|---:|---|---|---|
| 1–17 | 599 | import | imports | robustness |
| 18–18 | 600 | declaration | ROOT | robustness |
| 19–19 | 601 | declaration | REPEATS | robustness |
| 20–21 | 602 | declaration | SIMULATED_DELAY_SECONDS | robustness |
| 22–23 | 603 | type | WorkloadService | robustness |
| 24–26 | 604 | method | WorkloadService.__init__ | robustness |
| 27–34 | 605 | method | WorkloadService.measured | robustness |
| 35–39 | 606 | method | WorkloadService.extract_once | robustness |
| 40–42 | 607 | method | WorkloadService.propose | robustness |
| 43–54 | 608 | method | workload_inputs | fixtures |
| 55–61 | 609 | method | percentile | metrics |
| 62–90 | 610 | method | capture | robustness |
| 91–97 | 611 | method | stable | robustness |
| 98–108 | 612 | method | main | robustness |
| 109–109 | 613 | declaration | entrypoint | robustness |

## Residual static ordering exceptions

Hard constraints have priority; original evidence is retained even when a static reference cannot be taught before its consumer. See SCCs and deferred pairs in dependency-audit.json.


## Learning phase runs

See exact ordered block IDs and creation events in project-data.js. File revisits are permitted. Actual V1 saved progress maps by stable range or reviewed changed symbol/heading; see migration-audit.json. Every prior prefix maps to the minimum new prefix containing its mapped events. Maximum extra events: 6.

- 2–147: Foundations (130 blocks)
- 149–273: Safe extraction (118 blocks)
- 275–351: Explainable matching (71 blocks)
- 353–407: Local application (51 blocks)
- 409–414: Foundations (6 blocks)
- 415–440: Local application (23 blocks)
- 442–578: Evaluation and verification (122 blocks)
- 580–580: Local application (1 blocks)
- 582–643: Evaluation and verification (55 blocks)
- 645–782: Verification tests (134 blocks)
- 784–785: Evaluation and verification (2 blocks)
- 787–836: Documentation and local use (42 blocks)
- 837–837: Verification tests (1 blocks)
- 838–839: Evaluation and verification (2 blocks)
- 840–891: Documentation and local use (47 blocks)
