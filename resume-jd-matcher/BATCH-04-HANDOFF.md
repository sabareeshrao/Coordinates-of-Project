# Day 05 — Batch 4 handoff (Anonymization, Gap Analysis, Batch Processing and UI)

**Status:** Batch 4 implemented and offline verified. Actual live extraction/rubric calls and visual Chromium browser smoke Pending; no authorized provider key and browser executable unavailable. Batch 5 not started. No hosted application, coordinate replay/IDE publishing or completed-project catalog entry.

Starting commit: [36bf34035aa1056d17d9550d4c7c2d28d70ac3f9](https://github.com/sabareeshrao/Coordinates-of-Project/commit/36bf34035aa1056d17d9550d4c7c2d28d70ac3f9). Read AGENTS.md, Batch 1–3 handoffs and actual source. Prior 188 tests passed; prior source/view/evidence checks and 93.3333… formula / withheld score reproduced. Repository master rules remain unchanged; original 6 baseline Git blobs, original synthetic corpus and fixture manifest/32 hashes, 76-package lock, unrelated projects and catalog preserved.

| Task | Result |
|---|---|
| 26. Anonymized boundary and name swaps | Complete offline: 5 fictional labeled name, pronoun, identity-line variants plus R001; identical canonical text, exact quote offsets, requirement/coverage/experience/component arithmetic, distinct views. Independently shipped provider registry rejects custom variant views. Narrow test only, not broad fairness. |
| 27. Gap analysis | Complete: criterion-level missing evidence, partial evidence with verified quote reference, unverified extraction/evidence questions. No fabricated wording, employment, achievements, skills, dates or quantities. Failed extraction never implies skill absence. |
| 28. Batch | Complete: folder/multiple uploads, one JD, 1–50 resumes, 8 MB per file/64 MB aggregate, semaphore five, deterministic input order, per-document IDs, isolated failure, 4 extraction attempts + 1 rubric maximum, no retry for rate limit, stop subsequent provider calls and drain on cancellation. 20 actual documents and 50 failure rows tested. |
| 29. Metrics & cost | Complete offline: per-document own extraction attempts/retries/outcomes, admitted service calls/phase/elapsed/usage/provider/requested model and status; shared JD separately. Pricing config exact model, USD per million, date/source; cost only using actual live reported usage and price. Missing usage/pricing unknown, mocks never billed. Live metrics pending. |
| 30. Exports | Complete: ordered comparison CSV, per-document Markdown and ZIP with component arithmetic, evidence offsets, unknown/failed statuses, guidance and metrics. Pseudonymous IDs, fixed paths, formula-resistant CSV text/escaped Markdown; no score ordering or hiring rule. |
| 31. Streamlit | Complete local app: JD + multiple resume picker, single-candidate mode, synthetic demo, warnings/table row and accessible document selection, detail/exports. Local loopback only. AppTest and HTTP verified. |
| 32. Same pipeline & privacy | Complete: UI, CLI, demo, exports share batch_pipeline plus actual Batch 2–3 extraction/scoring functions. Provider server-side env, no raw private results/cache, safe flags and session clearing; no hosted Python or real applicant screening. |
| 33. Actual flow verification | Complete offline: 26 added tests, actual PDF/DOCX/TXT samples and uploaded bytes in Streamlit AppTest, retry, malformed, missing evidence, multiple valid, selection, exports, limits, cost/usage and privacy. Local HTTP health ok/root 200. **Visual browser smoke Pending** due missing Chromium executable; test recipe provided. |

## Changed files

- project/batch_pipeline.py, batch_metrics.py: bounded async execution, shared JD, per-item meters, retry counts and pricing snapshot policy.
- project/review.py, exports.py: truthful requirement-level questions and verified quote links; safe comparison CSV/Markdown/ZIP.
- project/app.py, .streamlit/config.toml, batch_run.py, demo_services.py: one local Streamlit/CLI pipeline with explicit synthetic offline service and opt-in live adapter.
- project/extraction.py: reuse prepared approved view, independently revalidate registry; public run_extraction behavior retained. privacy.py: additional labeled identity-line redaction; rubric.py: requested model metadata; scorecard.py: allowlisted batch-safe flags.
- project/fixtures/identity_variants.json, identity_probe.py, evals/batch4_identity_report.json: five labeled fictional variants and reproducible invariance audit.
- project/batch4_probe.py, evals/batch4_demo_report.json, evals/batch4_demo_comparison.csv, evals/batch4_demo_scorecards/DOC-001.md through DOC-005.md: actual sanitized one-run examples; compare stable fields rather than wall time.
- project/pricing.example.json, .env.example, docs/application.md, README.md, results.md: safe local run, disabled/no-rate price config, formula, limits and actual observations.
- project/tests/test_batch4.py: 26 offline tests; tools/browser_smoke.py: optional real Chromium browser check script, launcher blocked in this workspace.
- This handoff. Original baseline and previous batches' handoffs retained unchanged.

## Actual verification

Python 3.12.16, uv 0.13.15, locked Streamlit 1.68.0, unchanged dependencies.

    uv run --locked pytest -q (before changes): 188 passed in 14.71s
    uv lock --check --offline: exit 0, Resolved 76 packages
    uv run --locked python verify_baseline.py: 6 original Git blobs verified
    uv run --locked python generate_fixtures.py --check: 32 synthetic fixtures generated and hashed
    uv run --locked python batch2_probe.py --check: 32 local; 26 approved; 6 flagged; 5 scripted scenarios
    uv run --locked python batch3_probe.py --check: 93.33333333333333 and null; 0 live calls
    uv run --locked python identity_probe.py --check: 5 variants, identical text/components/offsets; 0 live calls
    uv run --locked pytest -q tests/test_batch4.py: 26 passed in 7.31s
    uv run --locked pytest -q: 214 passed in 17.17s
    uv run --locked python batch4_probe.py --check: completed, flagged, failed, completed, flagged; 7 document service calls + 1 shared JD; 0 live calls
    uv run --locked python batch_run.py --demo --output <new local output dir>: exit 0, 5 ordered reviews
    uv run --locked python batch_run.py --jd fixtures/generated/JD001.txt --folder fixtures/generated --live --output results/live-not-run: exit 2, OPENAI_API_KEY absent; no live calls
    Local Streamlit startup, GET /_stcore/health: ok; GET / HTTP 200
    python tools/browser_smoke.py: blocked, /usr/bin/chromium launcher exit 127, /usr/lib/chromium/chromium not found
    git diff --check: exit 0

Actual one-run demo 0.2245 s (includes local parsing; not benchmark or actual model latency). DOC-001/R001 and DOC-004/R007: 93.3333… same score as Batch 3 formula; DOC-002: unknown evidence score withheld; DOC-003: malformed PDF type mismatch, zero candidate calls; DOC-005: image-only review flag, zero candidate calls. DOC-001 two extraction attempts, one validation retry and one rubric call; DOC-002 and DOC-004 one extraction + one rubric each. Shared JD one extraction. All scripted usage unknown where calls made; no cost. Real SDK HTTP MockTransport separately tested: 4 mock HTTP calls (JD + 2 candidate extraction + rubric), candidate usage 243/36 and JD 81/12 **scripted mock counts**, no live cost. A pricing unit test uses illustrative arithmetic, not actual prices. [Measured report](project/evals/batch4_demo_report.json), [CSV](project/evals/batch4_demo_comparison.csv), [completed Markdown](project/evals/batch4_demo_scorecards/DOC-001.md), [failure Markdown](project/evals/batch4_demo_scorecards/DOC-003.md).

AppTest exercised actual upload files, controls, table values, selection via document selector, single mode, clear, and private-file warnings with no exported names/contacts. Browser row selection code is supplied; physical browser interaction and visual width QA not confirmed because Chromium could not start. The local browser wrapper exists but underlying binary absent; optional tools/browser_smoke.py can rerun on a machine with working Chromium + Playwright. AppTest and HTTP are not visual browser verification.

## Reproduction and limitations

From project/: uv sync --locked --group dev; uv run --locked python generate_fixtures.py --check; uv run --locked streamlit run app.py; open printed localhost URL. For CLI: uv run --locked python batch_run.py --demo --output results/demo (new output path), or --jd / --folder for local fixtures. See [safe local application](project/docs/application.md) for limits, pricing and explicit live opt-in. No app runs on GitHub Pages. Real provider receives only hash-matched shipped synthetic text, even with a configured key and explicit opt-in. Actual private inputs remain local/review-required; heuristic redaction is not certified anonymity. Labeled swaps are a narrow invariant and not a fairness certification. Qualitative rubric remains uncalibrated. Source grammar limited; unknowns are explicit. Timing is local observed wall time, not model latency. Actual live costs, accuracy, fairness, variability, full visual QA and hosted deployment not measured. Cancellation drains admitted synchronous calls (bounded parser/provider timeouts); no in-run UI cancel/job manager or hard kill of a request. Session result is in memory, not a persistent hosted security system. No automatic acceptance/rejection, hiring recommendations, ranking or production use.

## Next batch prerequisites

Read this handoff and current docs. Keep all source/view/offset checks, scope, pricing/usage provenance, private-data boundary and unknown score policy. Distinguish scripted, mock and live results. Live provider trials require authorized environment key and explicit synthetic opt-in. Browser QA needs working local Chromium. Do not use synthetic identity invariance as fairness certification; no automatic ranking/filtering of applicants. Batch 5 not started; no full project entry in catalog until all applicable acceptance work is completed.
