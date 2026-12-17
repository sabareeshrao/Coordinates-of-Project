# Evaluation — provider trials not yet run

Batch 1 setup checks and blocked baseline status are versioned separately.
Batch 2 contains a reproducible fictional fixture manifest and 20 independent
expected-answer checks, plus strict schema tests. See [fixture documentation](../fixtures/README.md)
and [Batch 2 test evidence](batch2-test-summary.json). These are not provider/model
accuracy, production performance, financial advice or architecture comparison.
The original two-ticker trial, enhanced agent and plain ReAct evaluation remain
Pending until the appropriate implementation, permissions and credentials exist.

Batch 3 adds [offline invocation audits](batch3-offline-audit.json),
[no-fetch live preflight](batch3-live-preflight.json), and
[actual test output](batch3-test-summary.json). SDK behavior tests are
controlled fakes plus actual local subprocess/SQLite tests, not provider
measurements. The offline smoke makes zero SDK HTTP requests.

Batch 4 adds [historical fixture normalization](batch4-historical-smoke.json)
and [test evidence](batch4-test-summary.json). All figures are actual results
from local fictional source artifacts, subprocess fetches, SQLite caching,
and controlled SDK test doubles. No real market data or provider performance.

Batch 5 adds [peer/news offline smoke](batch5-peer-news-smoke.json)
and [actual test summary](batch5-test-summary.json), using exact pinned
fictional source inputs, actual cache/process runs and controlled SDK
fakes. No model or live provider calls, no market return or analyst
performance measurements.

Batch 6 adds the [actual five-tool fictional ledger](batch6-numeric-probe.json)
and [full suite evidence](batch6-test-summary.json). The probe invokes the
actual fixture subprocess gateway and SQLite cache, includes normalized
requests, exact capture IDs, observation/calc IDs, terminal failures, typed
outputs and the directed graph; all source material is authored fictional
data. The independent verifier reads the pinned generated raw fixture, not a
live source. Replay the exact recorded bytes via
`uv run --locked --offline python tools/numeric_probe.py --verify evals/batch6-numeric-probe.json`.
New executions have new invocation IDs/timestamps. This is correctness
evidence, not financial-market, LLM or provider performance.

Batch 7: [actual component probe](batch7-component-probe.json) and
[full suite evidence](batch7-test-summary.json). The selected independent
steps and additional adversarial fan-out run use scripted model responses,
actual fixture tools and separately verified numeric/source ledgers.
No external model calls. Inspect/reverify the recorded typed trace with
`uv run --locked --offline python tools/agent_probe.py --verify evals/batch7-component-probe.json`.
The probe is deliberately not a completed adaptive research run or a
provider/model benchmark.

## Batch 8 — observed graph traces

- `batch8-event-index.json`: readable actual graph lifecycle, model/step/tool
  attempt inventory, amendment evidence IDs, source/DAG verification counts,
  coverage and exact hash manifest. Six separate runs.
- `batch8-graph-{alpha,beta,gamma,fanout,no-progress,cancelled}.json.gz`:
  compressed canonical typed RunTrace JSON; readable with gzip -dc. Each
  contains fictional source records and real local fixture gateway and
  scripted model audit, no restricted provider data. These are actual
  research graph transitions, NOT the source-code development replay.
- `batch8-test-summary.json`: full automated suite outcome and per-case
  results. No real LLM or provider benchmark inferred.

Verify:
```bash
uv run --locked --offline python tools/orchestration_events.py evals --check
uv run --locked --offline python tools/orchestration_probe.py --verify evals/batch8-graph-alpha.json.gz
```
Reproduce the three primary and three boundary cases with the commands
in docs/orchestration.md; use a disposable local directory for fresh
artifacts. Fresh calls generate new audit IDs/timestamps.
