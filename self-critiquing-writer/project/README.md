# Self-Critiquing Technical Writer — Day 06

**Batches 01–03 foundation, provider contracts and actual offline writer graph complete. Persistent memory, independent evaluation, live benchmarks, Streamlit UI and Code Coordinate IDE are not yet released.**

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
