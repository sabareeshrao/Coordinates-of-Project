# Batch 1 measured foundation evidence

| Check | Actual result |
|---|---|
| Python / uv | CPython 3.12.16 / uv 0.13.15 |
| Dependency resolution / locked sync | 76 resolved packages; locked sync succeeded |
| Baseline source verification | 6/6 original Git blob hashes match |
| Baseline isolated install and smoke | Original requirements installed; original JSON helper and PDF reader tested locally, no LLM |
| Synthetic corpus | 30 resume records: 15 PDF, 15 DOCX; two TXT JDs |
| Reproducible document generation | 32/32 artifact hashes checked across two fresh generations |
| Known-text verification | All readable generated fixtures checked by pypdf/python-docx against known source tokens; image-only PDF has no extracted text |
| Foundation tests | 23 passed |
| Original live parser trials | **Pending — 0/3**, no OPENAI_API_KEY in the process environment; no provider calls made |
| Enhanced extraction / matching / fairness / cost / latency | **Not implemented or measured in Batch 1** |

R001, R003, R005 are the three initial baseline parse-only cases, not a benchmark accuracy estimate. The offline checks use real local readers and synthetic documents, not a model. No independent human annotation, extraction accuracy score, matching result, fairness guarantee, provider cost or speed figure is claimed.

Locked runtime versions locally checked: Pydantic 2.14.4, Instructor 1.18.0, OpenAI 2.54.0, pypdf 7.4.0, python-docx 1.2.0, RapidFuzz 3.14.7, PyYAML 6.0.5, pandas 3.1.2, SciPy 1.18.1, Streamlit 1.68.0, python-dotenv 1.2.4, pytest 9.2.0, ReportLab 4.5.1, Pillow 13.0.0. Isolated legacy resolved environment is separately recorded.

# Batch 2 measured document extraction and retry evidence

| Check | Actual result |
|---|---|
| Reverified lock / preserved baseline | 76 packages; 6/6 original Git blobs unchanged |
| Reproducible corpus | 32/32 hashes match |
| Real local parser | 26/32 ready and approved synthetic views; 6 review flags (3 columns, 1 image-only, 2 sparse); 0 corrupt authored fixtures |
| Date handling | 16 supported representative formats plus invalid/future/ambiguous/unknown/overlap cases |
| Scripted extraction | Five scenarios recorded in evals/batch2_validation_report.json; retry recovery 2 calls/1 retry, JobSpec 1 call, exhaustion 4 calls/3 retries, rate limit 1 call, flagged layout 0 calls |
| Real Instructor + OpenAI SDK, offline HTTP | One HTTP request per attempt; malformed tool response then success; exhaustion exactly 4; refusal and rate-limit terminate after 1; token fields retained (81 input / 12 output are scripted mock HTTP values, not actual provider usage) |
| Provider privacy | Tampered/unregistered/private uploads blocked; approved view independently checked by shipped adapter; local redaction limitations documented |
| Live provider extraction | **Pending — 0 calls**. OPENAI_API_KEY absent; explicit live CLI opt-in returned provider_auth |
| Matching/scoring/evaluation | Not implemented or measured in Batch 2 |

The fixture outcomes and script audit are reproducible with batch2_probe.py --check. The fixture-only approval rule is deliberate. This is not measured real-world extraction accuracy, comprehensive anonymization, generalized layout/OCR support, provider cost or fairness evidence. See docs/extraction.md.
