# Day 05 — Batch 5 handoff (Evaluation, Fairness Checks and Robustness)

**Status:** Evaluation implementation and offline acceptance complete; live-provider evaluation is **Pending**. Batch 6 not started. No coordinate replay/catalog publication, hosted application, automatic hiring decision or fairness certification.

Starting application commit: [9eae5efb8540a5b2eec62da2957cb795f2289c94](https://github.com/sabareeshrao/Coordinates-of-Project/commit/9eae5efb8540a5b2eec62da2957cb795f2289c94). Current application revision is the Git commit containing this handoff, whose tree contains the measured artifacts and fixes. Read full AGENTS.md, catalog, prior handoffs and application source against the Day 05 prompt sequence. AGENTS.md and catalog are unchanged; six baseline original Git blobs, unchanged original synthetic corpus and manifest (32 hashes), 76-package lock and unrelated projects preserved.

| Task | Result |
|---|---|
| 34. Reviewed gold v1 | Complete: 15 fixed fictional documents, 9 PDF/6 DOCX; exact authored source evidence and offsets/hashes, precision and unknown policy. 108 known items, 23 calendar date slots. Assistant authored and source-reviewed; not independently human annotated. |
| 35. Field evaluation | Complete: deterministic item matching/dedup, explicit denominators TP/FP/FN, per-field/micro P/R/F1, exact calendar accuracy, ongoing and unknown measures, invalid/missing/failed output handling; metrics computed by reopening actual saved outputs. Scripted diagnostic 100 TP/0 FP/8 FN, not model accuracy. |
| 36. Baseline comparison | Harness complete, **live Pending**: original revision e48f78ccf182746d4f01e2093fe2ccd884269656 preserved and dependency preflight succeeds. Compare common 9 native PDFs, enhanced all 15; six DOCX unsupported by baseline. Authorized OPENAI_API_KEY absent, 0 actual provider calls; metrics null. Exact model/settings, schema projection and provenance documented. |
| 37. Reference ordering | Complete source-only 10-case reference with explicit tied groups/unknown omission; scipy Spearman and tie-inclusive top-three overlap code/tests. Real agreement Pending, zero comparable live pairs; not independent human judgment or hiring order. |
| 38. Paired identities | Complete offline, 5/5 numeric paired comparisons; max 0.0 points, all scoring views/evidence offsets/components equivalent. One-point target met only in scripted test. Live Pending: separately pinned/reviewed variant registry + authorized key, no adapter bypass. |
| 39. Adversarial fixtures | Complete offline: 14/14 cases passed; fabricated and irrelevant quotes no credit, untrusted resume/JD injection stays data and custom registry blocked from shipped adapter, contact blocked, malformed files isolated, unknown/overlap/fuzzy controls, formula injection and retry exhaustion. |
| 40. 50-document workload | Complete scripted: 41 validated, 6 flagged, 3 failed; 9 complete scorecards/38 flagged/3 failed. 47 extraction calls, 5 retries, 88 total document service calls + 1 JD, peak workers 5. Actual captured local wall 1.9487s and throughput 25.6578 docs/s. Timers use simulated service; real usage/cost/latency unknown. |
| 41. Full suite and boundary review | Complete offline: 241 passed in 21.88s; 27 new tests, previous 214 retained. Repeated cancellation drain and exact verified baseline temp-copy fixes. Aggregate JUnit evidence, prior and new reproducible probes. |
| 42. Results | Complete: [results.md](project/results.md), [evaluation protocol](project/docs/evaluation.md), tracked sanitized synthetic artifacts. Pending live statuses explicit, no fake benchmark accuracy, provider cost, general fairness or validity claims. |

## Changed files

- project/gold_build.py, project/evals/gold_v1.json: versioned gold labels, source offsets and hashes; deterministic integrity check.
- project/evaluation.py, project/benchmark_run.py: lexical field matching, unknown/exact date metrics, saved output computation, isolated original baseline eligibility/projection, explicit synthetic-only live mode.
- project/evals/batch5_scripted_outputs.json, batch5_scripted_metrics.json, batch5_live_status.json: actual offline output, computed regression report and actual live preflight.
- project/reference_eval.py, project/evals/batch5_reference_order.json: ten-case source reference, tie-aware agreement.
- project/identity_eval.py, project/evals/batch5_identity_pairs.json: actual paired pipeline evidence.
- project/fixtures/adversarial_v1.json, project/adversarial_eval.py, project/evals/batch5_adversarial_report.json: fourteen regression cases and outcomes.
- project/workload_eval.py, project/evals/batch5_workload.json: 50 bounded ordered instances, measured local timing/attempts and simulated call overlap.
- project/batch_pipeline.py: peak worker accounting; shield/drain even repeated cancellation before returning. project/baseline_run.py: exact verified bytes passed via temporary copy, pinned official endpoint and disabled traces. Original baseline archive untouched.
- project/tests/test_batch5.py, project/test_summary.py, project/evals/batch5_test_summary.json: 27 tests and sanitized aggregate derived from actual JUnit.
- project/docs/evaluation.md, project/fixtures/README.md, project/README.md, project/results.md and this handoff. No lock changes.

## Actual recorded verification

Environment: CPython 3.12.16, uv 0.13.15, previous dependency lock. Commands from project/:

    uv run --locked pytest -q (prior Batch 4): 214 passed in 16.08s
    uv run --locked pytest -q tests/test_batch5.py: 27 passed in 7.56s
    uv run --locked pytest -q --junitxml=results/batch5-pytest.xml (initial): 1 failed, 240 passed in 20.98s
    uv run --locked pytest -q --junitxml=results/batch5-pytest.xml (after fix): 241 passed in 21.88s
    uv run --locked python test_summary.py results/batch5-pytest.xml: 241 pass, 0 failures/errors/skips
    uv lock --check --offline: Resolved 76 packages
    uv run --locked python verify_baseline.py: 6 original Git blobs verified
    uv run --locked python generate_fixtures.py --check: 32 generated/hash checked
    uv run --locked python batch2_probe.py --check: 32 local, 26 approved, 6 flagged; 5 scripted scenarios
    uv run --locked python batch3_probe.py --check: 93.33333333333333 and null; 0 live
    uv run --locked python identity_probe.py --check: 5 identical text/components/evidence-offset variants; 0 live
    uv run --locked python batch4_probe.py --check: 5 ordered outcomes; 7 document + 1 JD service calls; 0 live
    uv run --locked python gold_build.py --check: 15 fixed gold records, exact authored spans
    uv run --locked python benchmark_run.py --check: 12 validated, 3 flagged, micro counts 100/0/8
    uv run --locked python reference_eval.py --check: 10 source-only cases, 4 groups, 1 unranked; live Pending
    uv run --locked python identity_eval.py --check: 5/5 numeric pairs, max difference 0.0, live Pending
    uv run --locked python adversarial_eval.py --check: 14 pass, 0 live
    uv run --locked python workload_eval.py --check: stable 50 rows, peak 5 workers, same statuses/attempts, 0 live
    uv run --locked python benchmark_run.py --live: exit 2, no key; preflight exact report reproduced
    uv run --locked python reference_eval.py --live: exit 2, no key
    uv run --locked python baseline_run.py --run: exit 2, no key (0/3 original trials)

Initial full run failure was a missing re import introduced during phone-like value sanitizer hardening, corrected and complete suite rerun. JUnit XML is ignored and the aggregate is committed, with no private or raw traceback content. Workload check repeated stable outcomes; observed rerun wall 1.8034s, not asserted identical to captured 1.9487s. Actual recorded report has 47/2/1 documents with 0/1/3 retries, mean/p50/p95 per worker 0.1841/0.1836/0.2634s (n=50, queue excluded). Two malformed inputs and one intended exhaustion fail explicitly; no private data published.

## Requirements reconciliation and Batch 6 prerequisites

- Tasks 1–8 (Batch 1): preserved original and provenance, isolated environment, locked enhanced setup, corpus, schemas/sample validations; original live three-resume parse remains Pending. Source and fixture hashes verified.
- Tasks 9–16 (Batch 2): bounded parser and flags, privacy gate, exact precision/validators, typed extraction and bounded validation retries, actual offline SDK tests; live extraction remains Pending.
- Tasks 17–25 (Batch 3): skills map/matching controls, interval union and coverage, source-grounded rubric, quote verification and explicit conditional score, explainable examples; authorized live rubric Pending.
- Tasks 26–33 (Batch 4): paired anon checks, truthful gap questions, isolated bounded batch, cost/usage accounting, safe exports, Streamlit and shared pipeline, actual AppTest. Earlier real visual browser smoke remains Pending (Chromium executable missing). No hosted runtime.
- Tasks 34–42 (Batch 5): table above. Neither live extraction comparison nor model-dependent invariance/agreement/cost computed from scripted values.
- Tasks 43–52 (Batch 6): Code Coordinate IDE, coordinate order, graph/replay, architecture and associated audits are specifically not begun. Use this exact application source revision and AGENTS.md when user sends Batch 6 prompt. Preserve baseline and unrelated projects; do not claim that the full project is complete.
- Tasks 53–60 (Batch 7): final audit/deployment/catalog are outside scope. No completed catalog entry.

Live extraction comparison requires authorized OPENAI_API_KEY and explicit --live, exact synthetic fixtures, original pinned isolated requirements (verified available in this execution); model access to gpt-4o-mini, provider network, sufficient quota. Reference agreement needs actual completed comparable live scorecards; live swap test additionally requires reviewed/pinned synthetic registry and explicit approval. Live usage/pricing requires actual provider reports and reviewed model price configuration. Baseline native SDK retry/request/usage unobservable without modifying it; remain unknown. Gold authored-only review, known labels not generalizable, non-English/OCR/complex layout and unlabeled identity clues limited. No score/fairness/hiring-effectiveness claim inferred from scripted tests. Stop here.
