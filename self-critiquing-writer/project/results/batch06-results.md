# Day 06 Batch 06 — Experiment results

**OFFLINE SCRIPTED REGRESSION — not measured model quality.**
Actual LangGraph runs and independent judge calls use deterministic test doubles. No live API expenditure; human calibration, provider token counts and actual billed costs remain Pending.

Plan digest: `3d5f292744e5ce8b136861bc135657d4400fd6a22844fc47ec3e64c0251a37df`

## Experiment 1 — normal vs forced revision policy

| Arm | Tasks | Drafts | Critic-selected accepted / attempted | Judge accepted on writer-selected / attempted |
|---|---:|---:|---:|---:|
| normal | 20 | 40 | 7/20 | 0/20 |
| forced | 20 | 80 | 14/20 | 0/20 |

| Arm / scorer | Round 0 mean (n) | Round 1 mean (n) | Round 2 mean (n) | Round 3 mean (n) | Negative / observed adjacent revisions |
|---|---:|---:|---:|---:|---:|
| normal / critic | 6.00 (20) | 6.40 (20) | — (0) | — (0) | 6/20 |
| normal / judge | 6.40 (20) | 7.00 (20) | — (0) | — (0) | 0/20 |
| forced / critic | 6.00 (20) | 6.40 (20) | 6.70 (20) | 7.70 (20) | 13/60 |
| forced / judge | 6.40 (20) | 7.00 (20) | 7.00 (20) | 7.00 (20) | 0/60 |

Observed counts only; missing rounds are not imputed. Standard deviations, paired round gains, first-to-last and first-to-selected lift, and separate acceptance/discrepancy metrics are in [machine-readable results](batch06-results.json).

Normal stopping saved **80 scripted writer model attempts** versus forced; all actual monetary comparisons are null.

![Score and resource profile](batch06-score-cost.png)

## Experiment 2 — frozen memory OFF/ON

Acquired rules on T01–T10 only; froze 13 rules. Held-out T11–T20 were run in counterbalanced OFF/ON order with the same fixture and budget. No test-time writes.

| Task | OFF judge | ON judge | Paired delta | Retrieved lessons |
|---|---:|---:|---:|---:|
| T11 | 6.4 | 6.4 | 0.0 | 3 |
| T12 | 6.4 | 6.4 | 0.0 | 3 |
| T13 | 6.4 | 6.4 | 0.0 | 3 |
| T14 | 6.4 | 6.4 | 0.0 | 2 |
| T15 | 6.4 | 6.4 | 0.0 | 1 |
| T16 | 6.4 | 6.4 | 0.0 | 4 |
| T17 | 6.4 | 6.4 | 0.0 | 3 |
| T18 | 6.4 | 6.4 | 0.0 | 3 |
| T19 | 6.4 | 6.4 | 0.0 | 2 |
| T20 | 6.4 | 6.4 | 0.0 | 2 |

Mean first-draft judge lift: **+0.00**; paired descriptive percentile bootstrap interval [+0.00, +0.00] (4000 resamples, seed 20261217).
The deterministic actor fixture does not change its content based on retrieved lessons, so zero lift is expected; no efficacy claim. The actual actor prompt includes validated rules in ON; the independent judge cannot see memory condition.

![Memory ablation](batch06-memory-ablation.png)

## Usage and latency

| Arm | Writer model attempts | Search attempts | Embedding attempts | Independent judge attempts |
|---|---:|---:|---:|---:|
| normal | 80 | 80 | 0 | 40 |
| forced | 160 | 80 | 0 | 80 |
| acquisition | 50 | 40 | 19 | 0 |
| memory_off | 40 | 40 | 0 | 20 |
| memory_on | 40 | 40 | 10 | 20 |

Scripted token and search units are distinct from provider-reported usage. Configured and billed cost, live latency and real calibration remain Pending; there is no price assumption in the offline run. Observed local client/attempt timings are recorded separately in [timings](batch06-timings.json) and raw captures; they are not model service latency.

## Evidence

- [Immutable experiment manifest](batch06-manifest.json)
- [Raw graph, memory, independent judge and usage records (gzip JSONL)](batch06-raw.jsonl.gz)
- [Per-run / per-round machine-readable index (gzip JSONL)](batch06-run-index.jsonl.gz)
- [Frozen lesson snapshot](batch06-frozen.json)
- [Live preflight](batch06-live-preflight.json)
- [JSON schemas](batch06-schemas.json)
- [Independent audit](batch06-audit.json)
