# Day 06 — Self-Critiquing Technical Writer results

**Batch 06 offline experiment completed. Genuine human calibration and live
quality/cost measurement remain Pending.** The 70-run harness uses the actual
LangGraph writer, persisted acquisition memory and separate judge gateway, with
explicit scripted provider doubles. These are regression measurements, not
evidence of live model efficacy.

Read the [complete experimental report](results/batch06-results.md), including
the two generated Matplotlib charts and paired per-task table.

| Measure | Normal stopping | Forced three revisions |
|---|---:|---:|
| Attempted benchmark tasks | 20 | 20 |
| Drafts evaluated | 40 | 80 |
| Critic threshold on writer-selected draft | 7/20 | 14/20 |
| Independent scripted judge threshold | 0/20 | 0/20 |
| Writer model attempts | 80 | 160 |
| Actual live cost per accepted answer | Pending | Pending |

Memory evaluation: 10 acquisition tasks, 13 frozen fixture-reviewed lessons,
10 held-out OFF/ON pairs, zero mean paired first-draft lift. The deterministic
actor fixture ignores injected rules when generating content; the actual actor
request includes them only when memory is ON. Neither a positive nor a negative
live efficacy conclusion is justified.

- [Immutable plan](results/batch06-manifest.json)
- [Machine-readable results](results/batch06-results.json)
- [Raw graph, judge and usage records](results/batch06-raw.jsonl.gz)
- [Per-run and per-round index](results/batch06-run-index.jsonl.gz)
- [Independent audit](results/batch06-audit.json)
- [Observed local timing data](results/batch06-timings.json)
- [Operator and reproduction guide](docs/batch06-evaluation.md)
