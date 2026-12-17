# Day 06 Batch 06 — Evaluation and measurement

**Local implementation acceptance: PASS for Tasks 41–48 (offline gate).**
70 real LangGraph writer invocations with deterministic provider doubles, 160
separately judged draft cases, frozen memory ablation, saved raw evidence,
independent audit, charts and live admission implementation. Genuine human
calibration and actual provider execution/quality/cost remain **Pending**.

| Task | Status | Implementation and acceptance |
|---|---|---|
| 41 Reproducible runner, immutable manifests and raw evidence | Pass | [experiment.py](project/src/technical_writer/experiment.py), [probe](project/tools/probe_batch06.py), [manifest](project/results/batch06-manifest.json), [JSON schemas](project/results/batch06-schemas.json): pinned source/task/rubric/lock/config hashes, seeded schedule 70 distinct slots, immutable typed plan/raw run, per-run identity, raw graph drafts/critique/revisions/search/evidence/nodes, separate blind judge assessment and usage, memory provenance. Actual timing retained; stable hash removes only timing fields. |
| 42 Normal and forced experiment across all 20 tasks | Pass | [graph.py](project/src/technical_writer/graph.py) adds opt-in forced policy, distinct from production default. Same [fixture](project/src/technical_writer/experiment_fixtures.py) for both arms, identical first two rounds verified. Normal 40 drafts across 20 tasks (7 threshold, 13 diminishing returns); forced 80 drafts (all 20 reach round 3). Failed/empty/budget paths and no actionable issues stop visibly even under forced mode. |
| 43 Lift, per-round gain, variability, negative revisions and acceptance | Pass | [experiment_metrics.py](project/src/technical_writer/experiment_metrics.py): observed cohort n by round/scorer, mean/sample SD/min/max, paired gains, negative counts/rate, first-to-last/selected lift, separate criterion agreement and threshold acceptance flags; no imputation or independent-judge control. |
| 44 Usage, pricing, latencies and cost comparison | Pass offline and live-shaped mock; actual provider values Pending | Writer/independent judge, search/model/embedding attempt and units, per-round allocation by node attempt, non-round retrieval/extraction, separate actual local wall/attempt latency. Provider-reported units, configured/billed prices and cost per accepted answer null when unavailable. Reviewed live price book, configured cost estimates and cost denominators exercised with exact-grant mocked dispatch (not API calls). |
| 45 Acquisition/freeze and paired held-out ablation | Pass | Ten T01–T10 actual persisted acquisition runs, 13 reviewed fixture rules. Frozen snapshot read-only, paired T11–T20 OFF/ON counterbalanced, same task/transport/budget/policy and independent judge. Actor ON receives actual grounded rules; OFF bypasses memory. Original store bytes verified after every held-out run. |
| 46 First-draft paired lift and uncertainty | Pass | Ten paired rows per scorer, OFF and ON scores, differences, sample SD, mean, positive/negative/zero counts, missingness; deterministic 4,000-resample paired percentile bootstrap with 95% descriptive interval. All ten fixture pairs equal, zero lift; no claim of live efficacy. |
| 47 Matplotlib charts, machine-readable results and report | Pass | [score and resource profile](project/results/batch06-score-cost.png), [memory ablation](project/results/batch06-memory-ablation.png), [results.md](project/results.md), [full report](project/results/batch06-results.md), [results JSON](project/results/batch06-results.json), [raw gzip JSONL](project/results/batch06-raw.jsonl.gz), [per-run index](project/results/batch06-run-index.jsonl.gz). Observed cohort sizes, actual null costs, separate scripted-resource proxy, per-task paired plot. Charts generated and visually reviewed. |
| 48 Regression/adversarial probes, live preflight/authorization and independent audit | Pass | [77 new tests](project/tests/test_batch06_experiment.py), [491 full passing](project/results/batch06-pytest.xml), [independent stdlib audit](project/results/batch06-audit.json). [Live admission](project/src/technical_writer/experiment_live.py) checks exact plan/slot, reviewed pricing, per-writer and separate per-judge exact request grants, explicit aggregate cap, frozen acquisition namespace, unsafe environment checks and fails closed. Missing/invalid approvals never dispatch. Live preflight no authorization returns Pending and zero provider calls. |

## Executed results (scripted regression only)

- 70 writer runs: normal 20, forced 20, acquisition 10, held-out memory OFF 10
  and ON 10. 180 drafts in total, including 20 acquisition drafts not sent
  to the evaluation judge. 160 primary independent scripted judge assessments.
- Normal vs forced independent judge selected-draft lift: +0.21 vs +0.60;
  judge acceptance 0/20 in both. Critic selected acceptance 7/20 vs 14/20.
  Normal saved 80 scripted writer model attempts (80 vs 160); both used 80
  scripted search attempts. The fixture trajectories intentionally exercise
  declining, threshold and plateau paths. No claim of monetary savings or
  real performance improvement.
- Frozen 13-rule snapshot acquired only on T01–T10. Ten held-out pairs, mean
  judge first-draft lift 0.00, descriptive bootstrap interval [0.00, 0.00].
  The fixture ignores injected lesson text in its generated content; no
  measured efficacy. ON does inject lessons into the actual actor request.
- 491 pytest passes (414 inherited + 77 new), no failures/errors/skips.
  All five previous batch audits remain valid; independently regenerate
  and compare deterministic Batch 06 manifests, frozen state, results and
  normalized raw run digests. Actual timing and PNG rendering may vary
  across runs/platforms and are not claimed byte-identical.

## Limits and decisions

No model/search/embedding provider calls, human scores or provider invoices
were available or authorized. Actual provider metrics remain null/Pending;
configured live arithmetic is implemented and exercised against mock-reported
units only. Live operator execution requires reviewed exact grants and one
bounded trusted-process session; dynamic unapproved operations are rejected.
Human calibration requires the Batch 05 genuine independent scoring protocol.
Do not interpret scripted bootstrap intervals or mean scores as model evidence.
The raw records use standard gzip JSONL for size and retain real local timing.

See [experiment design, formulas and operations](project/docs/batch06-evaluation.md).
No changes to the task registry, baseline, rubric, locks, earlier artifact bytes,
project catalog or unrelated projects. Next: **Batch 07 Tasks 49–56 — Local
Streamlit app and end-to-end hardening.**
