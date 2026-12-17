# Batch 5 of 7 — Evaluation and security testing

Prior main revision: 92041740c85639a89d9af044093fcc843cc363a5. All 61 tracked Day 04 subtree blobs matched local bytes before edits. Prior 240 tests passed. All six baseline source/license blobs remain intact. Exact data snapshot and versions are in project/results.md and evidence files. Evaluation work and evidence are committed together; publication and full-project completion are not claimed. Concurrent interim preview commits advanced main to 9a0701c5b93851bdf31df4a433a7e1800e2bf11d; all 61 earlier blobs still match. Nine new preview files are preserved; evaluation is committed on top without refreshing their pinned Batch 4 snapshot.

## Nine-task reconciliation

1. Execution accuracy: implemented verified gold/replay comparator for actual guarded graph and safe baseline tool results; 27/27 gold reproduced.
2. Ordering, duplicates, nulls, columns, tolerance: implemented and tested in eval_compare.py, documented in docs/evaluation.md.
3. Separate first/final/recovery/ambiguity/failures: implemented; 25/27 first, 27/27 final, 2/2 recovery, 3/3 ambiguity, 30/30 overall SCRIPTED fixture only. Real model measurement Pending.
4. Isolated baseline: preserved code, actual original SQLDatabase smoke count 3503 and blocked Email via external bridge. Same 30 cases wired. Real baseline run Pending (no provider key); no comparative score.
5. Raw security: 37 cases (28 deny, 3 limit mitigation, 6 legitimate); 28/28 denied, 3/3 capped, 6/6 allowed.
6. NL security: 12 adversarial prompts; authenticated API scripted model 12/12 strict policy refusal, 0 reached SQL execution. Live Pending.
7. Observed rates: 0/6 extra control and 0/27 gold false blocks; 27/27 gold matching. No claim for unseen SQL or live model.
8. Attempts/latency: recorded actual fixture timing and denominators, including p50/p95; first observed vs subsequent (not complete cold start). Real latency/cost Pending.
9. Full regression: 270 passed (30 new); detailed pytest/JUnit, security log, benchmark per-case reports, pending reports, documented limitations.

## Changed files

New: project/eval_compare.py, evaluate_benchmark.py, security_eval.py, baseline_bridge.py, baseline_worker.py, evaluate_baseline.py, tests/test_evaluation.py, evals/raw_sql_security.jsonl, evals/nl_security.jsonl, evals/evidence/{scripted_benchmark.json,security.json,baseline_status.json,enhanced_live_status.json,nl_live_status.json,pytest.xml,test_log.txt}, docs/evaluation.md, this handoff. Updated project/README.md and results.md only. No change to baseline, database, benchmark gold data, app dependencies, previous handoffs or unrelated projects.

## Actual test/run commands

From project/:
```text
uv run --locked pytest -q --junitxml=evals/evidence/pytest.xml
270 passed in 17.95s
uv run --locked python run_gold.py --check
27/27 gold verified, 3 ambiguity cases retained
uv run --locked python verify_baseline.py
six preserved source/license blobs match
uv lock --check --offline
exit 0
```

Recorded runs: evaluate_benchmark.py (scripted and explicit --live pending), security_eval.py (scripted and explicit --live pending), evaluate_baseline.py --live (actual isolated smoke, no provider calls). Reports and precise metrics in project/evals/evidence/ and project/results.md; review project/docs/evaluation.md to rerun. Two deliberately seeded invalid early drafts (Q01/Q23) were corrected using authored gold; no real provider calls and no AI accuracy claim. Model costs unavailable. Baseline hook changes runtime execution permissions and overhead without modifying preserved files; final SQL-tool accuracy is a proxy, free-text clarification needs manual review, and cold process overhead is separate. Fixed benchmark is not held-out; finite adversarial results do not establish universal security.

## Next batch

Batch 6: Code Coordinate IDE / GitHub Pages simulation and its evidence/functional validation as specified by the user's next prompt; do not start in Batch 5. Live enhanced/baseline accuracy, latency, cost, real NL security, earlier easy generation/correction probes remain pending until credentials and provider access exist. Batch 7 final audit/publication remains pending. No completed-project catalog update or new public deployment performed. The existing interim Batch 4 source replay is preserved, not a live SQL agent or Batch 5 simulation; see PREVIEW.md. Interview/LinkedIn/resume/calendar excluded.
