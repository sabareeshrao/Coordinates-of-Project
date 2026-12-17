# Resume ↔ Job Description Matcher — Project 5 / 20

A local, evidence-oriented review tool for individual self-assessment and human inspection of fictional resume/JD pairs. It reads documents, extracts source-grounded facts, calculates explicit technical evidence coverage, verifies rubric quotes and produces explainable scorecards—not automated hiring, rejection, suitability prediction or applicant ranking.

The Python runtime is local Streamlit/CLI. The separate [Code Coordinate IDE](https://sabareeshrao.github.io/Coordinates-of-Project/resume-jd-matcher/) reconstructs the development sequence from an exact pinned application tree; it cannot execute Python, upload resumes or call models. [Release audit and browser screenshots](../BATCH-07-HANDOFF.md) document the actual release checks.

## Architecture

```mermaid
flowchart TD
  A["JD + 1–50 resumes (PDF/DOCX/TXT)"] --> B["documents.py: bounded isolated local parsing"]
  B --> C["privacy.py: redact + exact shipped synthetic registry"]
  C -->|flagged/private/unsupported| X["Withhold score; safe status"]
  C -->|approved view| D["extraction.py: typed Candidate / JobSpec"]
  D --> E["Pydantic + grounding.py: contract and source validation"]
  E -->|retryable, at most 3 retries| D
  E -->|terminal failure| X
  E -->|validated| F["skill_matching.py + experience.py: exact/alias coverage and interval union"]
  E --> G["rubric.py: typed criteria and exact relevant verified quotes"]
  F --> H["scorecard.py: components, review questions, uncertainty"]
  G --> H
  X --> I["batch_pipeline.py: ordered results and call metrics"]
  H --> I
  I --> J["app.py / batch_run.py"]
  I --> K["exports.py: CSV + Markdown ZIP"]
```

One shared JD is extracted once; bounded candidate workers use the same pipeline. Model responses never perform arithmetic. Unknown required criteria or failed extraction withhold the combined score; no acceptance threshold. The real Instructor/OpenAI adapter permits only exact shipped synthetic fixture bytes and verified redacted views. Private/unregistered files remain local and review-required.

## Local run

Python 3.12 and uv; from this directory:

    uv sync --locked --group dev
    uv lock --check --offline
    uv run --locked python verify_baseline.py
    uv run --locked python generate_fixtures.py --check
    uv run --locked streamlit run app.py

Open the printed loopback URL (default http://127.0.0.1:8501). Run the built-in scripted demo, or choose Local uploads with generated JD001.txt and generated resume fixtures. Offline services are deterministic scripted responses, not a live model. Re-run after changing inputs; earlier results are invalidated. CLI:

    uv run --locked python batch_run.py --demo --output results/demo
    uv run --locked pytest -q

See [safe local application guide](docs/application.md) for upload limits, provider authorization, concurrency, metrics, exports and failure handling. Keep the process loopback-only, secrets in environment only, and private files and results out of Git. Do not expose an unauthenticated upload endpoint.

## Evidence and methodology

- [Schema contracts and date precision](docs/contracts.md): typed roles, independent ContactInfo, stable requirement IDs, fixed as-of 2026-12-16, explicit ongoing/unknown dates.
- [Parsing, validation and privacy](docs/extraction.md): bounded PDF/DOCX/TXT, heuristic layout flags, approved canonical view, strict response validation and at most four extraction calls. No OCR or certified anonymization.
- [Scoring policy](docs/scoring.md): canonical alias map; fuzzy candidates are suggestions only. Union of inclusive role intervals with precision bounds and no double-counting. Required coverage 60% + verified required rubric credit 40%, when fully known; optional evidence/experience separate. Exact substring, source ID, offset and relevance checks; no unsupported credit.
- [Synthetic corpus provenance](fixtures/README.md): 30 fictional resumes (15 PDF/15 DOCX), two fictional TXT JDs, 32 deterministic artifact hashes, 15 source-reviewed gold records. No independent human annotator.
- [Evaluation protocol](docs/evaluation.md), [results and actual artifacts](results.md): scripted extraction regression 100 TP/0 FP/8 FN over 108 known items (not model accuracy), exact calendar accuracy 22/23, five paired labeled-identity checks with 0-point difference, 14 adversarial checks, observed 50-document scripted workload. No universal fairness, legal compliance or hiring validity claim. Actual baseline/enhanced model metrics, real cost, live agreement and variability are **Pending**; no authorized provider key or live calls in recorded trials.

Run deterministic checks:

    uv run --locked python batch2_probe.py --check
    uv run --locked python batch3_probe.py --check
    uv run --locked python identity_probe.py --check
    uv run --locked python batch4_probe.py --check
    uv run --locked python gold_build.py --check
    uv run --locked python benchmark_run.py --check
    uv run --locked python reference_eval.py --check
    uv run --locked python identity_eval.py --check
    uv run --locked python adversarial_eval.py --check
    uv run --locked python workload_eval.py --check

## Preserved baseline and authorized live comparison

The original MIT agent is archived unchanged; [upstream provenance](docs/references.md) and baseline-provenance.json specify exact revision and hashes. Isolate its environment:

    uv venv --python 3.12 baseline/.venv
    uv pip install --python baseline/.venv/bin/python -r baseline/requirements.txt
    uv run --locked python baseline_run.py

Windows: use baseline/.venv/Scripts/python.exe. The original parse-only trial supports native PDF/TXT, not DOCX; compare only the common nine native PDFs. Only with authorized OpenAI credentials, model access, quota, provider network and explicit synthetic-only opt-in use baseline_run.py --run, benchmark_run.py --live or reference_eval.py --live. The live swap registry needs separate review/approval. No original fit recommendation is exercised. Keep outputs local; see evaluation protocol for settings, comparability, metrics and precise blockers.

## Limitations and future work

Complex layouts, scanned/image-only PDFs, non-English/ambiguous text, arbitrary private resumes, indirect identifiers and ambiguous evidence remain unsupported or review-required. The parser subprocess is bounded, not a full malware sandbox. Future research may add tested OCR/layout-aware parsing, greater language coverage and independent annotations; production deployment would need separate security, privacy, accessibility and operating review, consent and authorization. No public Streamlit service or automated employment decision is part of this release.
