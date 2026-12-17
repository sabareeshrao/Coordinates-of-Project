# Self-Critiquing Technical Writer — Day 06

**Batches 01–07 foundation, provider contracts, actual offline writer graph, durable lesson memory, independent judge/calibration pipeline, evaluation harness and locally verified Streamlit UI complete offline. Genuine human calibration, live benchmarks and the Code Coordinate IDE remain Pending/later batches.**

A LangGraph technical writer that drafts with evidence, receives rubric-based critique, searches to fix problems, revises, and retains deduplicated generalizable lessons across independent tasks. Evaluation uses a separate judge and held-out memory experiment. See [the nine-batch plan](../BATCH-PLAN.md).

## Reproduce the foundation

Requires Python 3.12 and uv (tested 0.13.15). Actual dependencies are pinned in `uv.lock` (enhanced application) and `baseline/uv.lock` (separate historical notebook preflight). Do not mix their environments.

```bash
cd self-critiquing-writer/project
uv sync --locked
uv lock --check --offline
uv run --locked pytest -q
PYTHONPATH=src uv run --locked python -m technical_writer.preflight
PYTHONPATH=src uv run --locked python -m technical_writer.preflight --list-tasks
PYTHONPATH=src uv run --locked python -m technical_writer.preflight --mode live
# Expected pending / exit code 2; no invocation. The flag alone cannot authorize it.
cd baseline
uv sync --locked
uv lock --check --offline
uv run --locked python preflight.py
```

Run the independent artifact checker from project/: `python tools/audit_foundation.py`. To generate new evidence without modifying the committed captures, write baseline and CLI JSON and JUnit XML to a fresh directory, then supply `--results-dir /path/to/new-results`. The workflow does so automatically.

## Files

| Location | Purpose |
|---|---|
| [NOTES.md](NOTES.md) | Historical source comparison, current references and planned architecture |
| [baseline/](baseline/README.md) | Preserved licensed notebook bytes, provenance, isolated lock and safe preflight |
| [evals/](evals/README.md) | 20 synthetic technical questions, matched 10/10 split and pinned fingerprints |
| [rubric.md](rubric.md) | Five scoring dimensions, 3/6/9 anchors, calibration and stop protocol |
| [docs/provider-policy.md](docs/provider-policy.md) | Offline/live admission, data scope and proposed hard caps |
| [src/technical_writer/](src/technical_writer/) | Typed validated registry, local configuration preflight and exact rubric mean |
| [tests/](tests/) | Validation tests, failure probes and actual provider-free stack smoke tests |
| [results/](results/) | Actual local preflight, pytest XML, package/run summary and independent audit |

The Batch 01 tests forbid Python socket egress and instantiate no provider adapters. Batch 02 additionally exercises real locked SDKs with dummy keys plus mocked transport and the complete deterministic role-contract probe. They use a small actual compiled LangGraph with synthetic state, verify imported SDK interfaces, and produce a PNG in memory using matplotlib. That verifies the foundation, not the full writer. No actual model/search request was executed, no fabricated judge scores or costs, no calibration labels. With valid local settings the preflight only reports configuration readiness; external execution requires the separate Batch 02 exact-task/operation approval, model/price review, budget and credential checks; real provider execution remains unauthorized. Live upstream notebook runs have separate provider and compatibility prerequisites.

The project catalog remains unchanged until full Day 06 release acceptance.


## Batch 02 — contracts and providers

See [complete contracts and provider details](docs/batch02-contracts.md) and [Batch 02 handoff](../BATCH-02-HANDOFF.md). New deterministic corpus, five role prompts and typed validation, candidate evidence, bounded search and budgeted model adapters. Run `uv run --locked python tools/probe_batch02.py` for the offline scripted probe and `python tools/audit_batch02.py` to reconcile committed results. No new dependencies or lock changes. All results are fixtures/mock tests, not measured writer performance.

## Batch 03 — actual writer loop

Implemented and verified the compiled LangGraph from initial search through Actor, Critic,
targeted search, Revisor and best-draft finalization. The offline graph runs all 20 pinned
tasks; it uses scripted scores and separately pinned authored supplemental evidence, not
live research or measured quality. See [architecture and operations](docs/batch03-graph.md)
and [task-by-task handoff](../BATCH-03-HANDOFF.md).

```bash
uv run --locked pytest -q tests/test_batch03_graph.py
uv run --locked python tools/probe_batch03.py --results-dir /tmp/day06-batch03
# Single task, full typed result including actual local ledger timings:
PYTHONPATH=src uv run --locked python -c 'from technical_writer.graph import run_offline; print(run_offline("T01").model_dump_json(indent=2))'
# Audit committed results:
python tools/audit_batch03.py
```

Select only evaluated, evidence-valid drafts. Unscored partial drafts remain visible in
history but cannot become the best draft. If a requested revision search yields no novel
candidate evidence, stop with a visible failure and retain the best previous draft; a
critic that requires no search may revise against existing evidence only.

## Batch 04 — persistent Reflexion lesson memory

Actual grounded recurring-issue extraction, reviewed generalizable rules, local atomic
JSON storage, deterministic or explicitly admitted OpenAI embeddings, bounded
deduplication, scored retrieval and immutable snapshot reads. Default memory mode is OFF.
See [architecture and local commands](docs/batch04-memory.md) and
[task-by-task handoff](../BATCH-04-HANDOFF.md).

```bash
uv run --locked pytest -q tests/test_batch04_memory.py
uv run --locked python tools/probe_batch04.py --results-dir /tmp/day06-batch04
python tools/audit_batch04.py
```

The offline proof acquires 20 recurring-issue candidates over T01–T10, consolidates
seven exact duplicates, and retains 13 authored fixture-policy-reviewed rules (10
family + 3 cross-family). It reopens the namespace for each task and executes ten
held-out read-only graph runs from the frozen snapshot; memory OFF reads nothing.
These are scripted learning-path results, not measured improvements, semantic model
quality, or human labels. Real extracted content stays pending operator review; real
provider usage remains unauthorized. Memory runtime paths are ignored in Git; only
explicit public synthetic evidence is committed.


## Batch 05 — independent judge and human calibration

The independent judge runs only after the writer has finalized. It sees a
canonical blinded task, audience, requirements, draft and its cited evidence,
never the critic scores, original round, selected status, lessons, or labels.
Each evaluation has its own gateway, ledger, role contract and configurable model.
See [judge architecture](docs/batch05-judge.md) and the [task-by-task handoff](../BATCH-05-HANDOFF.md).

```bash
uv run --locked pytest -q tests/test_batch05_judge.py
uv run --locked python tools/probe_batch05.py --results-dir /tmp/day06-batch05
python tools/audit_batch05.py
uv run --locked python tools/calibrate_batch05.py
```

The observed offline run includes ten held-out writer tasks and twenty actual
drafts with independent scripted ratings; ten fixed cases have repeated and
reverse-schedule evaluations. The worksheet and blank label template are separate
from ratings and the operator-only source mapping. No human ratings have been
submitted and no real API call has been made. Calibration returns Pending and
null metrics rather than passing off scripted scores as human agreement.


## Batch 06 — evaluation and measurement

Run the complete pinned offline experiment: normal/forced revision policies
over the same 20 tasks, ten acquisition runs and ten paired held-out memory
OFF/ON tasks. The actual graph performs 70 scheduled writer runs; independent
judge runs after completion, never selecting a draft or training memory.
See [results.md](results.md), [full experimental results](results/batch06-results.md),
[operator and reproducibility guide](docs/batch06-evaluation.md), and
[task-by-task handoff](../BATCH-06-HANDOFF.md).

```bash
uv run --locked python tools/probe_batch06.py --results-dir /tmp/day06-batch06
uv run --locked pytest -q tests/test_batch06_experiment.py
python tools/audit_batch06.py
uv run --locked python tools/probe_batch06.py --live-preflight
# Expected Pending, exit 2; this command never calls a provider.
```

The independent judge fixture does not establish real quality or human agreement;
the memory fixture does not manufacture a positive lift. Actual local latency is
recorded; offline provider-reported tokens and live prices/costs are null. Full
raw records are gzip JSONL; see the manifest for the exact source and task hashes.


## Batch 07 — local Streamlit workspace

Run `uv run --locked streamlit run app.py` from this directory and open the printed
loopback URL (default http://127.0.0.1:8501). Offline is the default; no API keys are needed.
The workspace invokes the real pinned writer graph and exposes its progress, drafts,
rubric/issue quotes, search and evidence, revision diff, best draft, stop reason,
separate writer/judge usage, local lesson review/freeze/reset and the Batch 06 report.
Run exports include a canonical digest and safe selected Markdown. Only exact reviewed
tasks/audiences/requirements are admitted; held-out memory is OFF or frozen read-only.
Live writing requires an independently reviewed, exact, one-shot local grant and explicit
confirmation; live memory/judge dispatch is deliberately not enabled in this UI.
See [Batch 07 handoff](../BATCH-07-HANDOFF.md) for all tasks, live authorization,
reproduction commands, evidence and limitations. [Real browser captures and exports](results/batch07-browser/)
document desktop and narrow viewport interactions. The local app is not a static Pages
deployment; the Code Coordinate IDE and publication are Batches 08 and 09.
