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

# Batch 4 measured local batch and application evidence

| Check | Actual result |
|---|---|
| Previous suite | 188 passed before Batch 4 |
| Batch 4 tests | 26 passed in 7.31s |
| Full suite | 214 passed in 17.17s |
| Integrity | 76 locked packages; 6 original Git blobs; 32 original fixture hashes; Batch 2 and Batch 3 probes reproduce |
| Narrow identity invariance | R001 + 5 authored labeled identity variants; identical anonymized text and qualification evidence/offsets/component arithmetic, distinct source IDs; shipped provider registry rejects variants; not broad fairness |
| Async bounded batch | 20 actual registered documents, observed simultaneous workers >1 and ≤5; 50 invalid-file rows retained in input order; 51 blocked; per-file/aggregate limits; one shared JD; isolated parser/validation failure, rate-limit stop and cooperative cancellation/drain tested |
| Scripted five-document demo | completed, flagged, failed, completed, flagged; one retry; 7 admitted document service calls + 1 shared JD call, zero live. 0.2245s observed local wall time for this capture, not a benchmark |
| Real SDK HTTP mock batch | 4 HTTP mock calls including one shared JD and 3 document calls (2 extraction incl. retry + 1 rubric). Mock candidate token totals 243/36; shared JD 81/12; no cost assigned to mock data |
| AppTest | Actual demo and uploaded fixture bytes, single-candidate mode, table, scorecard selector, unknown/failure flags, private-data isolation and clear verified; no AppTest exception |
| CSV / Markdown / ZIP | Scores, actual components, failures, requirement quotes and offset refs, gap questions, times/calls/usage and null cost; stable ordered pseudonyms, formula-injection prevention, neutral fixed paths |
| Local Streamlit HTTP check | Health endpoint ok; root HTTP 200 |
| Actual visual browser smoke | **Pending**: /usr/bin/chromium launcher exists, but /usr/lib/chromium/chromium missing; Playwright launcher exit 127. Optional script supplied, not claimed executed successfully. |
| Live rubric / extraction | **Pending — 0 live calls**, OPENAI_API_KEY absent; explicit live CLI returned blocked exit 2. No actual live usage/prices/cost/latency measured. |

One-run sanitized [demo report](evals/batch4_demo_report.json), [comparison CSV](evals/batch4_demo_comparison.csv), [per-document Markdown](evals/batch4_demo_scorecards/) and [identity report](evals/batch4_identity_report.json). Recheck stable results with batch4_probe.py --check; exact elapsed times are intentionally excluded from reproducibility equality. AppTest is not a real-browser visual verification. No benchmark evaluation, calibrated scoring, broad fairness claim, hosted deployment, or hiring decision.

# Batch 5 evaluation, invariance and robustness

**Live baseline versus enhanced model accuracy: Pending.** Original pinned isolated environment verified; authorized OPENAI_API_KEY absent. Actual baseline live worker attempts 0, enhanced live calls 0. No live outputs, precision, recall, F1, date accuracy, rubric accuracy, comparative improvement, live tokens, cost or latency measured. Exact preflight: [batch5_live_status.json](evals/batch5_live_status.json). Common native PDF subset 9/15; six DOCX unsupported by original. [Protocol](docs/evaluation.md) specifies schema projection, exact model/settings differences, failure/retry accounting and how to record actual sanitized outputs locally after explicit authorization.

## Offline extraction regression (NOT model accuracy)

15 fixed fictional gold records authored/reviewed by the assistant against original source and checked exact offsets/hashes; no independent human annotation. Real local document parsing + scripted synthetic grammar. Outputs saved and reopened for evaluation. 12 validated, 3 flagged, 13 candidate extraction attempts including 1 retry, zero live. The service is aligned to the authored corpus: these are regression diagnostics only.

| Field | TP | FP | FN | Gold | Predicted | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Title | 14 | 0 | 1 | 15 | 14 | 1.000 | 0.933 | 0.966 |
| Company | 14 | 0 | 1 | 15 | 14 | 1.000 | 0.933 | 0.966 |
| Start | 14 | 0 | 1 | 15 | 14 | 1.000 | 0.933 | 0.966 |
| End (including ongoing) | 10 | 0 | 1 | 11 | 10 | 1.000 | 0.909 | 0.952 |
| Skills | 48 | 0 | 4 | 52 | 48 | 1.000 | 0.923 | 0.960 |
| Micro | 100 | 0 | 8 | 108 | 100 | 1.000 | 0.926 | 0.962 |

Exact calendar date accuracy 22/23 = 95.65% at original precision, 22/22 conditional on claimed dates; 0 incorrect, 1 unobserved. Ongoing 2/3 correctly represented, separately counted. Unknown end slots: 4/4 preserved, 0 guessed, 0 unobserved. Unknown skills/roles inventories: 2/2 each unobserved, not asserted absent. All 8 FN arise from R009's possible multi-column flag; R027 image-only and R030 sparse have unknown inventory and no fabricated labels. No OCR. See [gold](evals/gold_v1.json), [saved outputs](evals/batch5_scripted_outputs.json), [per-field/per-document metrics and failure cases](evals/batch5_scripted_metrics.json).

## Evidence, identity and reference checks

| Check | Actual recorded evidence |
|---|---|
| Adversarial | 14/14 scripted checks passed; fabricated quote and irrelevant exact quote each unverified, credit and score null (2/2 targeted invalid evidence cases denied credit). Invented skills/precision rejected then corrected, inconsistent schema and retry exhaustion stopped at 4 attempts/3 retries, ambiguous role anchor failed safely, injected custom resume and JD blocked from shipped adapter (0 requests), private contact block with 0 service calls and no contact in export, corrupt/layout flags, 977–1007 day overlap bounds, Java/JavaScript and fuzzy typo controls, 7 CSV cells. |
| Paired identity | 5/5 attempted pairs numerically comparable; maximum absolute score difference 0.0 points; all anonymized inputs/evidence offsets and component values equivalent. One-point target met on scripted pairs only. No claim of absence of bias. |
| Source-only reference | Ten synthetic JD001 records: group 3/3 R001 R007 R013 R019 R025 (tie), 2/3 R005, 1/3 R002 R004 (tie), 0/3 R003, unranked R027 (unknown). Assistant-authored explicit required-skill count, not human judgment/merit. Live comparable pairs 0; Spearman, top-three overlap both Pending. |
| Live identity/model agreement | Pending; no authorized key, and identity variants require reviewed/pinned variant registry for live adapter. |
| Evidence artifacts | [Adversarial report](evals/batch5_adversarial_report.json), [paired report](evals/batch5_identity_pairs.json), [source reference](evals/batch5_reference_order.json). |

## 50-document scripted workload (one captured local run)

| Metric | Observed |
|---|---:|
| Input documents | 50 (30 distinct shipped, 18 repeated instances, 2 malformed) |
| Extraction validated / review-flagged / failed | 41 / 6 / 3 |
| Scorecard completed / flagged / failed | 9 / 38 / 3 |
| Retry distribution (0 / 1 / 3 retries) | 47 / 2 / 1 |
| Candidate extraction attempts / retries | 47 / 5 |
| All admitted document service calls / shared JD calls | 88 / 1 |
| Peak document workers / simulated service concurrency | 5 / 5 |
| Wall time | 1.9487 s |
| Throughput, all / validated docs per second | 25.6578 / 21.0394 |
| Per-worker elapsed mean / p50 / p95 (n=50) | 0.1841 / 0.1836 / 0.2634 s |
| Live provider calls / real tokens / real cost | 0 / unknown / unknown |

Two malformed inputs failed without provider calls, one intentionally exhausted validation retries; all independent items retained in stable order. Service delay fixed at simulated 15 ms/admitted call. Latencies include local parser, scripted extraction/rubric and worker overhead; exclude queue for per-worker timer, include queue/shared JD in wall time. No live latency or cost inference. Full measured per-document statuses, retries, calls, timing and null usage/cost in [workload](evals/batch5_workload.json); checks compare stable fields rather than timestamps.

## Test and integrity evidence

Initial prior suite: 214 passed in 16.08s. Batch 5 targeted suite: 27 passed in 7.56s. After privacy hardening the first full run exposed a missing re import in the baseline-output sanitizer (240 passed, 1 failed in 20.98s); fixed, then final full command:

    uv run --locked pytest -q --junitxml=results/batch5-pytest.xml
    241 passed in 21.88s

0 failures/errors/skips in final run. [Machine-readable final aggregate](evals/batch5_test_summary.json), generated by test_summary.py from actual local ignored JUnit XML. Full suite covers parsing/redaction/schemas/date arithmetic/normalization/grounding/score arithmetic/retries/batch limits/cancellation/exports/Streamlit AppTest/metric accounting. Repeated cancellation drain fixed; baseline wrapper uses the exact approved bytes in an isolated temporary copy, disables tracing and uses official endpoint. Preserved original archive and corpus. See handoff for exact reproduction commands. Prior physical-browser limitation unchanged (missing Chromium executable); no new UI visual claim.

Limitations: non-English, complex layouts, OCR, ambiguous role anchors, non-exhaustive identity cues, gold size and non-independent review, original native-format disparity and model settings. Genuine provider comparison, model-dependent agreement, paired live variance, token use/pricing/cost remain Pending. No hiring-effectiveness or fairness claim inferred from scripted checks. Batch 6 and 7 not started.

# Final acceptance — reproducibility and independent formula check

The historical batch measurements above are preserved as captures, not replaced with new estimates. Final acceptance reopens the fixed gold and saved synthetic outputs, recomputes field counts and metrics, rechecks date slots, scorecard component arithmetic, controlled identity pairs, adversarial outcomes and workload denominators; the release audit records exact commands and results, including real browser checks. [Final audit and CI evidence](../BATCH-07-HANDOFF.md). The original baseline remains unchanged. No live provider key was authorized for this release, so actual baseline/enhanced extraction, comparison, agreement, live identity variance, provider latency, usage and cost remain Pending. Python runtime stays local; Pages is a source-only educational IDE.
