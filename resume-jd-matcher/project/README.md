# Resume ↔ Job Description Matcher — Project 5 / 20

**Batch 1 only — foundation.** A planned evidence-oriented individual self-assessment and human evidence-review application. The original upstream resume-parser is preserved unchanged. Enhanced extraction, validation-driven retries, matching, UI, evaluation and the Code Coordinate IDE are explicitly later batches.

## Reproduce the foundation

Python 3.12, uv. From this directory:

    uv sync --locked --group dev
    uv lock --check --offline
    uv run --locked python generate_fixtures.py --check
    uv run --locked python verify_baseline.py
    uv run --locked pytest -q

The tracked corpus contains 30 fictional resume records and two fictional JDs. The generator recreates byte-verified PDFs/DOCXs/TXTs locally in fixtures/generated/. There is no actual person's resume in the enhanced dataset. See [fixture provenance](fixtures/README.md), [data contracts](docs/contracts.md) and [upstream/API references](docs/references.md).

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
- tests/test_foundation.py: offline schema, dependency, artifact/known-text and baseline integrity verification.

No autonomous hiring decisions, no raw private resumes in provider requests, no production API or hosted Python runtime. In Batch 1 only synthetic input is permitted. Read [Batch 1 handoff](../BATCH-01-HANDOFF.md) before proceeding with Batch 2.
