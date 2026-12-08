# Independent implementation audit — Day 03

Reviewed pinned source, actual V2 CI and dependency replay. V2 [CI](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/47983534710): 16 Python tests and Chrome smoke passed; [Pages](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/47983533471) successful.

## Findings and fixes

| Finding | Resolution |
|---|---|
| Runtime exceptions and exhausted structured output could look like correct refusals | Distinguish runtime errors, exclude them from successful refusal denominators, report failed and judged counts; regression tests |
| Relevance evaluation used single-chunk prompts unlike production | Preserve complete retrieval batch, reuse production prompt and ID checks, report ungraded count |
| UI cache could retain stale vectors after corpus/model changes | Include corpus identity and embedding digest in cache key |
| CLI latency omitted setup/index load | Start timer before model/index construction; warm preloaded index measurements remain distinct |

## Remaining acceptance gaps

Real local chat/embedding tests, external-egress-blocked Ollama execution, 723-page corpus indexing, all 90 comparative runs, human review of 40 relevance pairs and ten judge decisions, actual hardware/token/cost measurements, exact tokenizer and lockfile. The grader pairs are collected from development questions, not independent held-out validation; labels remain unset until human review. Real provider SDK behavior, model quality, and Streamlit runtime smoke have not been verified. App-level policy is not OS network isolation. Narrow sensitive-pattern filtering is not comprehensive redaction. Optional Qdrant and LangGraph Studio are not implemented. Direct route is deliberately limited to non-factual requests. The Day 02 subprocess requires a separately calibrated index and valid environment; its actual execution is unverified. Cold/warm timing is not yet independently measured. Runtime web failures with web enabled are not part of the offline comparison.

Dependency optimization: 596 mapped requirements, zero violations, 22 switches. 328 legacy prefixes preserved. See coverage.md for exact source evidence.
