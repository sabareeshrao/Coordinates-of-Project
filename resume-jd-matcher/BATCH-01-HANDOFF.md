# Day 05 — Batch 1 handoff (Foundations, Baseline and Schemas)

**Status:** Batch 1 foundation implemented and offline verified. Original baseline live-provider trials Pending because no OpenAI API key was available. Batch 2 not started; no completed-project catalog entry, coordinates, CI release or Pages deployment.

| Task | Result |
|---|---|
| 1. Inspect baseline and archived example | Complete: exact upstream agent pin, MIT license, initial/change history, archived pointer and historical LangGraph notebook verified. Scope documented in project/docs/references.md. |
| 2. Preserve original baseline | Complete: six original source/license blobs verified byte-for-byte; original requirements installed separately; actual original JSON helper and PDF reader smoke passed. No changes to archived code. |
| 3. Structure and dependencies | Complete: project structure, safe environment template and ignore rules, Python 3.12 / uv lock with 76 packages, locked sync; API documentation and installed dependency imports checked. |
| 4. Synthetic corpus | Complete: 30 entirely fictional resumes (15 PDF, 15 DOCX) plus two fictional TXT JDs, with difficult tables/columns, image-only and sparse fixtures, mixed date precision and overlap scenarios. Stable IDs, authored known text and 32 artifact hashes; generated binaries are ignored/reproducible. |
| 5. Candidate and JD schemas | Complete: strict Pydantic contracts for partial dates, roles, education, independent local ContactInfo, candidate and stable unique requirements/job specification. Missing/unknown explicitly represented. |
| 6. Rubric and Scorecard | Complete: proposed rubric and source-bound evidence, verification status and credit, coverage/experience, processing, components/gaps and nullable score; no decision field or automatic hiring recommendation. Actual evidence verification/scoring is reserved for later batches. |
| 7. Samples, tests and policy | Complete: synthetic candidate, two JD records and pending scorecard, fixed date 2026-12-16, source precision/uncertainty and local-only data boundary documented; 23 tests passed. |
| 8. Original baseline trials | **Pending 0/3 live trials:** OPENAI_API_KEY is absent. Original parser's local import, JSON helper and actual synthetic PDF read verified offline. Three parse-only PDF cases prepared; opt-in runner preserves locally filtered output, never invents benchmark metrics. |

## Source and exact environment

- Repository starting commit: 1831824c43677d41a2f9f8e040b415ddfd8b6783 (Day 05 batch prompts), original source baseline [e48f78ccf182746d4f01e2093fe2ccd884269656](https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/09-resume-parser-agent); MIT license.
- Initial agent commit 14c8fed0fe69f1851a6ac6b8d7c362d7943b5c36; subsequent review 7de56703e59528ae076a0d2ce73a4beb9d654792. Exact file hashes recorded in project/baseline-provenance.json.
- Archived reference LangGraph pointer pin 7e673f6171dc7550f0b357f24ac5dcb645ed4c62; redirected notebook 23961cff61a42b52525f3b20b4094d8d2fba1744. MIT license; referenced not archived as executable baseline. See project/docs/references.md for verified URLs and reviewed history scope.
- Local CPython 3.12.16 and uv 0.13.15; uv.lock (76 packages) actual sync passed. Original deps installed separately and actual freeze in baseline-resolved.txt. See project/results.md for observed versions and tests.

## Changed files

- Configuration: project/pyproject.toml, uv.lock, .python-version, .gitignore, .env.example.
- Original preserved: project/baseline/agent.py, README.md, requirements.txt, metadata.yaml, .env.example and LICENSE. Archive integrity: baseline-provenance.json, baseline-resolved.txt, verify_baseline.py; opt-in baseline_run.py.
- Contracts: project/schemas.py; fixtures/sample_candidate.json, sample_job_specs.json and sample_scorecard.json.
- Corpus/setup: project/fixtures/make_corpus.py, corpus.json, README.md, project/generate_fixtures.py and evals/fixture_manifest.json.
- Tests: project/tests/test_foundation.py.
- Documentation: project/README.md, docs/references.md, docs/contracts.md, results.md and this handoff.

Only Day 05 files are in scope. All generated binary PDFs/DOCXs/TXTs, environments, credentials, private uploads and local result files are excluded. No catalog or previous projects modified.

## Actual verification

From project/ (no provider calls):

    uv lock: Resolved 76 packages
    uv sync --locked --group dev: exit 0
    uv lock --check --offline: exit 0
    uv pip install --python baseline/.venv/bin/python -r baseline/requirements.txt: exit 0
    original parse_json_response and read_resume_text on R001.pdf: passed
    uv run --locked python verify_baseline.py: 6 original Git blobs verified
    uv run --locked python generate_fixtures.py --check: 32 synthetic fixtures generated and hashed
    uv run --locked pytest -q: 23 passed (includes generating twice and independently reading known text)
    uv run --locked python baseline_run.py --run: exit 2; Pending 0/3, OPENAI_API_KEY absent

No benchmark accuracy, scoring performance, fairness, latency or actual token usage is inferred from offline checks. The corpus and sample contracts are authored references, not independently annotated gold data or measured model output. The original baseline was parsed locally only; 0 model calls.

## Next batch prerequisites and boundaries

Read the current AGENTS.md, this handoff, project/schemas.py, docs/contracts.md and canonical fixture source. Reproduce the lock and corpus hashes. Implement the local file/document extraction path, unsupported/image-only/sparse flagging, contact separation/redaction and verified source view before provider requests. Then implement actual date parsing/normalization validators, typed Candidate/JobSpec extraction and bounded retries; distinguish missing dates from ongoing roles. Verify provider API retry semantics with the installed lock and deterministic tests, and actual provider calls only with explicit authorized keys and synthetic data. Do not use the archived fit recommendation path. Matching, scoring, application UI, benchmarking and coordinate IDE are later batches. Do not add the project to the completed catalog yet.
