# Benchmark tasks — authored synthetic corpus, v1

Twenty distinct developer-documentation prompts. These are original benchmark questions and public technical topics, not reference answers, private notes, proprietary workload data, or human labels. Each has audience, five must-cover requirements, a topic family, and narrowly scoped public-source domains. A source domain is a retrieval boundary, not a verified citation or a benchmark evidence snapshot. Actual evidence retrieval and grounding are Batch 02/03. The `github.com` source scope is further restricted to the official `facebookresearch/faiss` and `pgvector/pgvector` repositories for vector-index tasks; no arbitrary repository content. Redirects and paths must be validated in later provider adapters. A domain that has stale/unavailable references is reported; never replace with invented evidence.

Acquisition T01–T10 obtains lessons. Held-out T11–T20 contains different tasks matched by topic family, so transfer can be tested rather than memorizing answers. Same-family relatedness is intentional; this is a stratified paired benchmark, not proof of generalization to arbitrary domains. The entire task bank is public, so this is procedural held-out isolation, not a secret test set. Evaluation setup must never let held-out critiques write into the frozen acquisition memory or use held-out scores for tuning. No task contains expected score, solution or human ratings.

| Acquisition | Held-out | Family |
|---|---|---|
| T01 HNSW/IVF | T11 ANN tuning and recall | Vector indexes |
| T02 B-tree query plans | T12 multicolumn/covering indexes | SQL indexes |
| T03 isolation | T13 MVCC/reservations | Transactions |
| T04 cache-aside | T14 expiration/refresh | Caching |
| T05 message redelivery | T15 transactional outbox | Messaging |
| T06 retries and deadlines | T16 circuit breakers | Resilience |
| T07 probes | T17 rolling deployment | Containers |
| T08 precision/recall/F1 | T18 threshold/calibration | Model eval |
| T09 hybrid retrieval | T19 candidate reranking | RAG |
| T10 telemetry signals | T20 latency SLO | Observability |

`manifest.json` records SHA-256 of the exact JSONL bytes and canonical sorted-key compact UTF-8 JSON for each validated task. The manifest's own SHA-256 is pinned in `src/technical_writer/registry.py`. A changed dataset or manifest requires a deliberate new review and pin (not regenerated automatically at runtime). It is source control integrity, not a cryptographic signature or a substitute for operator authorization.

Batch 01 fixtures validate structure, split, domain membership and tamper rejection. No quality, retrieval, latency, cost or calibration metrics are measured here.

Batch 03 adds `graph-corpus.jsonl`: 20 separately pinned supplemental excerpts (one per
reviewed task), authored for offline graph regressions and **not fetched documentation**.
The original Batch 02 corpus and task pins are unchanged. Offline graph search returns
initial evidence at round 0 and a supplemental excerpt on targeted revision search;
subsequent repeat results are duplicates, not fabricated novel evidence. Real search
continues to use the authorized gateway, not these fixtures. Scripted critic trajectories
exercise threshold, plateau and decline; their values do not establish writing quality.
