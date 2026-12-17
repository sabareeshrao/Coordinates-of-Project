# Resume ↔ Job Description Matcher — Project 5 / 20

**Batches 1–5 — foundations, extraction, evidence-based scoring, local application and reproducible evaluation.** The original upstream resume-parser is preserved unchanged. Bounded local document extraction, anonymized synthetic provider views, typed Candidate/JobSpec extraction and validation-driven re-asking are implemented. Deterministic skill matches, interval bounds, verified rubric and explainable scorecards are now available for approved synthetic fixtures. The local multi-document Streamlit interface and privacy-safe exports are available. Versioned synthetic gold and deterministic evaluation are implemented; actual live-provider metrics remain Pending. Code Coordinate IDE and final audit/deployment remain later batches.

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

## Batch 4 local application and batch exports

    uv run --locked python generate_fixtures.py --check
    uv run --locked streamlit run app.py

Open the printed localhost URL and choose the built-in offline synthetic demo or local uploads. Private/unregistered inputs remain review-only; real model calls require explicit opt-in and verified shipped synthetic artifacts.

    uv run --locked python batch_run.py --demo --output results/demo
    uv run --locked python identity_probe.py --check
    uv run --locked python batch4_probe.py --check

See [local application and safe use](docs/application.md), [sample demo report](evals/batch4_demo_report.json), [sample CSV](evals/batch4_demo_comparison.csv) and [Batch 4 handoff](../BATCH-04-HANDOFF.md). Live provider and visual browser verification remain Pending; Streamlit application tests and HTTP startup were exercised. No public Python deployment.

## Batch 5 evaluation and robustness

    uv run --locked python gold_build.py --check
    uv run --locked python benchmark_run.py --check
    uv run --locked python reference_eval.py --check
    uv run --locked python identity_eval.py --check
    uv run --locked python adversarial_eval.py --check
    uv run --locked python workload_eval.py --check
    uv run --locked pytest -q --junitxml=results/batch5-pytest.xml
    uv run --locked python test_summary.py results/batch5-pytest.xml

See [evaluation protocol](docs/evaluation.md), [versioned gold](evals/gold_v1.json), [actual results](results.md) and [Batch 5 handoff](../BATCH-05-HANDOFF.md). Scripted results are *not* live-model metrics or evidence of hiring validity. Authorized synthetic-only live comparison and agreement commands are in the protocol; without credentials they stay Pending.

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
- batch_pipeline.py, batch_metrics.py, review.py, exports.py: bounded batch, per-call records, gap questions and safe exports.
- app.py, batch_run.py, demo_services.py: same local pipeline via Streamlit/CLI, offline synthetic service.
- identity_probe.py, batch4_probe.py: synthetic invariance and reproducible demo evidence.
- tests/test_foundation.py: offline schema, dependency, artifact/known-text and baseline integrity verification.

No autonomous hiring decisions, no private resume uploads to providers, no production API or hosted Python runtime. Only approved synthetic artifacts are eligible for the provider adapter. Read [Batch 1 handoff](../BATCH-01-HANDOFF.md) and [Batch 2 handoff](../BATCH-02-HANDOFF.md) and [Batch 3 handoff](../BATCH-03-HANDOFF.md) and [Batch 4 handoff](../BATCH-04-HANDOFF.md) and [Batch 5 handoff](../BATCH-05-HANDOFF.md) before proceeding with Batch 6.
