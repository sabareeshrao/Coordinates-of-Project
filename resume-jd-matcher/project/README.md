# Resume ↔ Job Description Matcher — Project 5 / 20

**Batches 1–3 — foundations, extraction and evidence-based scoring.** The original upstream resume-parser is preserved unchanged. Bounded local document extraction, anonymized synthetic provider views, typed Candidate/JobSpec extraction and validation-driven re-asking are implemented. Deterministic skill matches, interval bounds, verified rubric and explainable scorecards are now available for approved synthetic fixtures. UI, benchmark evaluation and Code Coordinate IDE remain later batches.

## Reproduce the foundation

Python 3.12, uv. From this directory:

    uv sync --locked --group dev
    uv lock --check --offline
    uv run --locked python generate_fixtures.py --check
    uv run --locked python verify_baseline.py
    uv run --locked pytest -q

The tracked corpus contains 30 fictional resume records and two fictional JDs. The generator recreates byte-verified PDFs/DOCXs/TXTs locally in fixtures/generated/. There is no actual person's resume in the enhanced dataset. See [fixture provenance](fixtures/README.md), [data contracts](docs/contracts.md) and [upstream/API references](docs/references.md).

## Batch 2 document extraction

    uv run --locked python batch2_probe.py --check
    uv run --locked python extract_run.py R001

The second command only verifies the local registered synthetic document; it makes no model requests.
For an explicitly authorized live probe on the same registered synthetic fixture only, privately set
OPENAI_API_KEY and run:

    uv run --locked python extract_run.py R001 --live

The adapter refuses unregistered/private documents even if local heuristics remove visible contact information. The local parser can inspect them, but they remain review-required and cannot reach the provider in Batch 2. No failed or unverified extraction is scored. See [Batch 2 extraction and privacy design](docs/extraction.md), [measured local and scripted results](evals/batch2_validation_report.json) and [Batch 2 handoff](../BATCH-02-HANDOFF.md). No OpenAI credentials were configured during the recorded run; live extraction is Pending.

## Batch 3 matching and scoring

    uv run --locked python batch3_probe.py --check

Recreates two synthetic scorecards with real local parsing and scripted extraction/rubric: one fully supported requirements case with verified partial rubric credit, one withheld because required evidence is unknown. See [scoring policy and formula](docs/scoring.md), [sanitized scripted examples](evals/batch3_scorecards.json), [actual results](results.md) and [Batch 3 handoff](../BATCH-03-HANDOFF.md). For an explicitly authorized live synthetic R001/JD001 probe only: `uv run --locked python batch3_probe.py --live`. Actual provider rubric remains Pending.

## Original baseline (only on authorized synthetic fixtures)

    uv venv --python 3.12 baseline/.venv
    uv pip install --python baseline/.venv/bin/python -r baseline/requirements.txt
    uv run --locked python baseline_run.py

Windows: use baseline/.venv/Scripts/python.exe. The original agent and its MIT notice are preserved; source/manifest verify original Git blobs. The optional original recommendation path is not exercised. Only to run explicitly opted-in parse-only synthetic probes, privately provide OPENAI_API_KEY in the process environment and invoke:

    uv run --locked python baseline_run.py --run

Do not commit keys or results. The probe checks generated fixture identity; it records restricted professional fields in ignored local results/. These are model-produced, unverified, and for fictional data only. Without a key it exits Pending. See [actual results](results.md).

## Structure

- schemas.py: strict Pydantic v2 candidate, role, contact, job criteria, evidence, rubric, coverage, experience and processing/scorecard contracts.
- fixtures/make_corpus.py and corpus.json: reproducible authored source; sample JSON contracts.
- generate_fixtures.py and evals/fixture_manifest.json: deterministic generated document identities.
- baseline/, baseline-provenance.json, verify_baseline.py, baseline-resolved.txt and baseline_run.py: archival integrity and isolated opt-in trial.
- skill_matching.py, skills_map.yaml, experience.py: exact/alias/fuzzy suggestions, coverage and interval unions.
- rubric.py, scorecard.py: typed proposals, exact source relevance and scorecard assembly; batch3_probe.py reproduces the examples.
- tests/test_foundation.py: offline schema, dependency, artifact/known-text and baseline integrity verification.

No autonomous hiring decisions, no private resume uploads to providers, no production API or hosted Python runtime. Only approved synthetic artifacts are eligible for this batch's provider adapter. Read [Batch 1 handoff](../BATCH-01-HANDOFF.md) and [Batch 2 handoff](../BATCH-02-HANDOFF.md) and [Batch 3 handoff](../BATCH-03-HANDOFF.md) before proceeding with Batch 4.
