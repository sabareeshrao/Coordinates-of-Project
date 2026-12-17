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

# Batch 3 measured deterministic matching and evidence verification

| Check | Actual result |
|---|---|
| Previous Batch 1–2 tests | 80 passed before changes |
| New Batch 3 tests | 108 passed (51 canonical-string cases, 16 matching controls, manually calculated unions, bounds, coverage, evidence verification, real local parsing and offline SDK transport) |
| Entire suite | 188 passed in 11.74s |
| Integrity and reproduction | 76-package lock verified; 6/6 original Git blobs; 32/32 fixture hashes; 26 approved + 6 review; Batch 2 report reproduced |
| Scripted scorecards | R001/JD001: 3/3 must-have supported, 2.5/3 verified rubric credit, 93.3333…; nice-to-have 1/2 observed; R001/JD002: 1/2 must-have observed and score null |
| Date arithmetic | Exact union examples reproduce 31, 46, 31, 22, 20, 29 and 91 days; month/year bounds and unknown endpoints; R008 real parsed overlap 977–1007 total days and 903-day documented relevant role window; R005 missing end → unknown |
| Verification controls | Fabricated/blank/wrong-document/wrong-view/altered/unrelated/ambiguous or offset-mismatched quotes rejected; no raw invalid quote retained. Custom synthetic injection and tampered view blocked from actual adapter. |
| Real Instructor/OpenAI SDK, offline HTTP | Typed rubric parsed in one mock HTTP call; mock usage 81 input/12 output, not actual provider metrics |
| Live extraction and rubric | **Pending — 0 calls**, OPENAI_API_KEY absent; explicit live probe returned provider_auth (exit 2) |

These are local/scripted verification results, not model efficacy, real-world skill matching accuracy, hiring suitability, fairness, cost, latency or a complete evaluation. Formula and limits in docs/scoring.md; sanitized reproducible examples in evals/batch3_scorecards.json.
