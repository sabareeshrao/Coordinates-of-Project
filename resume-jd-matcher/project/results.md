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
