# Benchmark results — pending live execution

The evaluation harness now captures baseline search snippets and provider usage without modifying the original agent, applies common citation and support metrics to both systems, and writes paired outputs, blinded review sheets and evidence pairs for human calibration. Run `uv run python summarize_results.py --out results` to generate a measured results table after runs. No results have been fabricated. Real API keys and operator-supplied rates are required. Missing usage/prices are N/A. A separate first-three-question run can use `--limit 3 --out results/initial`.

| Metric | Baseline | Enhanced |
|---|---|---|
| Citation coverage | Pending | Pending |
| Broken-citation rate | Pending | Pending |
| Supported-citation rate | Pending | Pending |
| Sources per report | Pending | Pending |
| Latency | Pending | Pending |
| Cost | Pending | Pending |
| Blind quality | Pending | Pending |
