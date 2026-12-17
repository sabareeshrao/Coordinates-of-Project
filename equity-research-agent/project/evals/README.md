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
