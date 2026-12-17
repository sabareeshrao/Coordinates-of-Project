# Blinded human calibration worksheet — technical writing rubric v1

Score each of the ten drafts independently before viewing judge results or the private mapping. Read the shared rubric.md. Enter five integer scores (1–10), a reason and a verbatim draft quote or exact missing requirement per criterion. Reference only the supplied evidence IDs. Treat scripted excerpts as candidate fixtures, not fetched documentation. Do not infer the round, author or memory condition. Fill the JSON label template with pseudonymous reviewer ID, timezone-aware review timestamp, and independent-review attestation. Do not add personal data.

Rubric SHA-256: `0a214e0bf7977f53f256027ac7c6417a213f206e270780ccecf84d7ba1f47056`

## Draft 1
Case: `B-ee039e10368731d87908b58c8c0ba7f38840bcbc168d9f9deeb38b6441713d34`

Fingerprint: `2ddd1856f9ff4389f61a6f2bd1f3b3388978de70c189db4635f669b027dfc420`

**Task:** Explain circuit breakers and deadline propagation for a request path with three sequential dependent services.

**Audience:** Backend engineer investigating cascading failures.

**Word budget:** 700

**Must cover:**
- Shared end-to-end deadline and per-hop budgeting
- Closed, open and half-open circuit states
- Retry interaction and amplification
- Fallback and idempotency considerations
- Operational metrics and failure injection

### Scripted technical writing example

Propagate the remaining request deadline between services and bound retries; circuit breakers can limit repeated calls to a failing dependency while recovery is probed.
- Citation `E-544738efb332d485145b41d83f0d9f14449fe9286f823d210fc9225591152a37`: “Propagate the remaining request deadline between services and bound retries; circuit breakers can limit repeated calls to a failing dependency while recovery is probed.”

Use a shared deadline through all hops; in half-open state limit trial requests and monitor circuit transitions, retry counts and fallback errors.
- Citation `E-65f63a6c8aa246d35c66631cb0c6b6a09d2d59ea1e8364e7276962a87e392276`: “Use a shared deadline through all hops; in half-open state limit trial requests and monitor circuit transitions, retry counts and fallback errors.”

**Candidate evidence:**
- `E-544738efb332d485145b41d83f0d9f14449fe9286f823d210fc9225591152a37` · Scripted deadline fixture · scripted_fixture · https://grpc.io/docs/guides/deadlines/
  - Propagate the remaining request deadline between services and bound retries; circuit breakers can limit repeated calls to a failing dependency while recovery is probed.
- `E-65f63a6c8aa246d35c66631cb0c6b6a09d2d59ea1e8364e7276962a87e392276` · Scripted supplemental revision fixture · scripted_fixture · https://grpc.io/docs/guides/deadlines/
  - Use a shared deadline through all hops; in half-open state limit trial requests and monitor circuit transitions, retry counts and fallback errors.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 2
Case: `B-5c50cfa0bdf83955c6e11e3fc833d74b17375b4d7682338f0b1acfc2fe93b4e9`

Fingerprint: `d36a279f036364256152ecc1aaa8fe772e764087c219424d6a5e8b78b1b9468a`

**Task:** Explain how to design cache expiration and refresh for an API with hot keys and strict stale-data limits.

**Audience:** Service owner troubleshooting latency spikes during cache expiry.

**Word budget:** 700

**Must cover:**
- Staleness window and expiration policy
- Refresh-ahead versus lazy refill
- Concurrent refill suppression and jitter
- Source-of-truth failure behavior
- Measurements for stampede, freshness and hit rate

### Scripted technical writing example

Jitter expiration schedules and suppress concurrent cache refills to reduce stampedes, while measuring refresh behavior against the service's freshness requirement.
- Citation `E-1de644360cd3bf5af175cf24cb8a699ac503ec8475754e8c6283ac2dc179ffd2`: “Jitter expiration schedules and suppress concurrent cache refills to reduce stampedes, while measuring refresh behavior against the service's freshness requirement.”

Measure cache hit rate and freshness separately; if the source is unavailable, use an explicit maximum stale-data policy instead of refreshing indefinitely.
- Citation `E-b1713bc797231134980345e84b47f3c0c465d0738d77a9da88a72fc8993764e7`: “Measure cache hit rate and freshness separately; if the source is unavailable, use an explicit maximum stale-data policy instead of refreshing indefinitely.”

**Candidate evidence:**
- `E-1de644360cd3bf5af175cf24cb8a699ac503ec8475754e8c6283ac2dc179ffd2` · Scripted expiry fixture · scripted_fixture · https://redis.io/docs/latest/develop/
  - Jitter expiration schedules and suppress concurrent cache refills to reduce stampedes, while measuring refresh behavior against the service's freshness requirement.
- `E-b1713bc797231134980345e84b47f3c0c465d0738d77a9da88a72fc8993764e7` · Scripted supplemental revision fixture · scripted_fixture · https://redis.io/docs/latest/develop/
  - Measure cache hit rate and freshness separately; if the source is unavailable, use an explicit maximum stale-data policy instead of refreshing indefinitely.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 3
Case: `B-6c35efd6d687aedb2a73d6cae0ac8edde86e1b56d592ca33caf52021bfbeccf5`

Fingerprint: `ef75f35f6dbc360a241a09450b4fbddbfd4a94bf6adbbf19e1ac207e5125d508`

**Task:** Explain selecting a classification threshold and assessing probability calibration for an imbalanced support ticket classifier.

**Audience:** Applied ML engineer translating probabilities into routing decisions.

**Word budget:** 700

**Must cover:**
- Discrimination versus probability calibration
- Precision-recall behavior when threshold changes
- Calibrated probability evaluation and reliability plots
- Cost-sensitive threshold selection without test leakage
- Hold-out reporting and uncertainty

### Scripted technical writing example

A classifier can rank cases well while producing poorly calibrated probabilities; assess calibration separately, then choose thresholds using validation data without test leakage.
- Citation `E-84e9ecb1b5b0c65ffeed0b3d709d4fff99f28b626f6c04b70a46bc9804fb1062`: “A classifier can rank cases well while producing poorly calibrated probabilities; assess calibration separately, then choose thresholds using validation data without test leakage.”

Use held-out reliability bins to compare predicted probabilities and observed frequencies; keep threshold selection independent of final test reporting.
- Citation `E-bf0a3cf08410b7fa8534896449b8f33a5e38cd1fff0f1e487afac210c437bf67`: “Use held-out reliability bins to compare predicted probabilities and observed frequencies; keep threshold selection independent of final test reporting.”

**Candidate evidence:**
- `E-84e9ecb1b5b0c65ffeed0b3d709d4fff99f28b626f6c04b70a46bc9804fb1062` · Scripted calibration fixture · scripted_fixture · https://scikit-learn.org/stable/modules/calibration.html
  - A classifier can rank cases well while producing poorly calibrated probabilities; assess calibration separately, then choose thresholds using validation data without test leakage.
- `E-bf0a3cf08410b7fa8534896449b8f33a5e38cd1fff0f1e487afac210c437bf67` · Scripted supplemental revision fixture · scripted_fixture · https://scikit-learn.org/stable/modules/calibration.html
  - Use held-out reliability bins to compare predicted probabilities and observed frequencies; keep threshold selection independent of final test reporting.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 4
Case: `B-78a30f70b7dec8b9bac9a17f2f2da6a247737f461e1e6cd053650805367ef8bd`

Fingerprint: `9f540d8c0de1ad91ec995e70e2726ebfb1731493a898ee98926761cb5130ed62`

**Task:** Explain building a latency SLO and using OpenTelemetry traces to investigate a tail-latency regression.

**Audience:** Site reliability engineer defining actionable service reliability signals.

**Word budget:** 700

**Must cover:**
- SLI, SLO and error-budget relationship
- Histogram-based percentile measurement and aggregation limitations
- Using trace spans to localize delay
- Sampling and high-cardinality safeguards
- Validation of improvements across comparable workloads

### Scripted technical writing example

Define a measurable latency objective and compare representative request distributions; histogram buckets and trace sampling affect interpretation of tail behavior.
- Citation `E-566da8bb5de4812714a405822f0b6dc507ab7c9072f188d9b867c8e8f57a8c3c`: “Define a measurable latency objective and compare representative request distributions; histogram buckets and trace sampling affect interpretation of tail behavior.”

Define the proportion of eligible requests meeting the latency threshold over a fixed window; use compatible histogram buckets and trace exemplars to investigate regressions.
- Citation `E-8dbf3aa8930de49993b925424f08fcead516a29cb635d479ae72ff7ded392b66`: “Define the proportion of eligible requests meeting the latency threshold over a fixed window; use compatible histogram buckets and trace exemplars to investigate regressions.”

**Candidate evidence:**
- `E-566da8bb5de4812714a405822f0b6dc507ab7c9072f188d9b867c8e8f57a8c3c` · Scripted latency fixture · scripted_fixture · https://opentelemetry.io/docs/concepts/signals/metrics/
  - Define a measurable latency objective and compare representative request distributions; histogram buckets and trace sampling affect interpretation of tail behavior.
- `E-8dbf3aa8930de49993b925424f08fcead516a29cb635d479ae72ff7ded392b66` · Scripted supplemental revision fixture · scripted_fixture · https://opentelemetry.io/docs/concepts/signals/metrics/
  - Define the proportion of eligible requests meeting the latency threshold over a fixed window; use compatible histogram buckets and trace exemplars to investigate regressions.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 5
Case: `B-314fd21fa88cfbe854f68a683b097a6f270ef9a2a60bff97012c2d54864fe2a3`

Fingerprint: `eaeb326f42597eba894495c7068c71f58d6199b8095b8711d944ba86628dbc6b`

**Task:** Explain how to tune approximate vector search for a latency-sensitive recommendation service while measuring recall against exact search.

**Audience:** ML platform engineer responsible for search quality and resource limits.

**Word budget:** 700

**Must cover:**
- Exact search as a reference for recall at k
- Candidate expansion or probe/search depth knobs
- Training and rebuild implications for the chosen index
- Latency and memory measurements across representative workloads
- How to detect quality changes as data evolves

### Scripted technical writing example

Exact nearest-neighbor results can serve as a recall reference; compare approximate candidate-depth settings on identical representative queries while measuring memory and tail latency.
- Citation `E-7b35458f72486913fd4f0f2a36ff5ce0aa5169d916df3bde1b1eb2bf04cf4a50`: “Exact nearest-neighbor results can serve as a recall reference; compare approximate candidate-depth settings on identical representative queries while measuring memory and tail latency.”

**Candidate evidence:**
- `E-7b35458f72486913fd4f0f2a36ff5ce0aa5169d916df3bde1b1eb2bf04cf4a50` · Scripted ANN evaluation fixture · scripted_fixture · https://github.com/facebookresearch/faiss/wiki/Index-IO,-cloning-and-hyper-parameter-tuning
  - Exact nearest-neighbor results can serve as a recall reference; compare approximate candidate-depth settings on identical representative queries while measuring memory and tail latency.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 6
Case: `B-99f16ad336f91ecc70cc8d6d53392fff479dc4eca789fe5f54feb72f4183d29e`

Fingerprint: `4ec7bf826342cf30e20a7f58c0fbc3db86eb45e7ab22e09c74d4412ab0bc2333`

**Task:** Explain a two-stage retrieval and reranking pipeline for developer documentation questions.

**Audience:** AI engineer improving relevance under a fixed latency budget.

**Word budget:** 700

**Must cover:**
- First-stage recall and candidate set design
- Bi-encoder versus cross-encoder scoring responsibilities
- Candidate count, reranking latency and relevance trade-offs
- Handling exact identifiers and vocabulary mismatch
- Recall at k and rank-sensitive evaluation on a held-out set

### Scripted technical writing example

A first-stage retriever selects candidates and a second-stage cross-encoder can rescore them; more candidates may improve recall but increase reranking latency.
- Citation `E-d8b6e54d316bf7d23140dbac370fe111f3a6197f4a2fecd92acfa8c2ae851a67`: “A first-stage retriever selects candidates and a second-stage cross-encoder can rescore them; more candidates may improve recall but increase reranking latency.”

**Candidate evidence:**
- `E-d8b6e54d316bf7d23140dbac370fe111f3a6197f4a2fecd92acfa8c2ae851a67` · Scripted rerank fixture · scripted_fixture · https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html
  - A first-stage retriever selects candidates and a second-stage cross-encoder can rescore them; more candidates may improve recall but increase reranking latency.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 7
Case: `B-e450504a6619899ed564f821c26a17b654462a4818ccb15b81f8c9db7f2df8b9`

Fingerprint: `02073c703bdedabe401910c85468cf8ec0a47ebce3e4d45c9b91e53852a62cc4`

**Task:** Explain choosing and measuring PostgreSQL multicolumn and covering indexes for a tenant-filtered time-range query.

**Audience:** Backend engineer optimizing a frequently used reporting endpoint.

**Word budget:** 700

**Must cover:**
- Column order and query predicate patterns
- Range predicates and index scan behavior
- Included columns and index-only scan conditions
- Maintenance and storage trade-offs
- A before/after plan and workload measurement approach

### Scripted technical writing example

Column order and predicate shape affect multicolumn index access; included fields can help index-only scans when the relevant visibility conditions hold.
- Citation `E-4c00643d3a4dfdf682cca22726d66575d6aaa212dd563ad7f002ba565eee8a26`: “Column order and predicate shape affect multicolumn index access; included fields can help index-only scans when the relevant visibility conditions hold.”

Compare plans before and after adding the proposed index on representative tenant and time ranges; account for write overhead and visibility-map-dependent index-only scans.
- Citation `E-d903ca7e6d958ce5177848de1dff35970074d882511cca27577284c54a247426`: “Compare plans before and after adding the proposed index on representative tenant and time ranges; account for write overhead and visibility-map-dependent index-only scans.”

**Candidate evidence:**
- `E-4c00643d3a4dfdf682cca22726d66575d6aaa212dd563ad7f002ba565eee8a26` · Scripted multicolumn fixture · scripted_fixture · https://www.postgresql.org/docs/current/indexes-multicolumn.html
  - Column order and predicate shape affect multicolumn index access; included fields can help index-only scans when the relevant visibility conditions hold.
- `E-d903ca7e6d958ce5177848de1dff35970074d882511cca27577284c54a247426` · Scripted supplemental revision fixture · scripted_fixture · https://www.postgresql.org/docs/current/indexes-multicolumn.html
  - Compare plans before and after adding the proposed index on representative tenant and time ranges; account for write overhead and visibility-map-dependent index-only scans.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 8
Case: `B-d61fccb271dcba12617d2661dc54b4a71179035cdcae44c58cfc008c7b34983e`

Fingerprint: `a49fbf0e3bd6d2cd6861a1048b591f81ed70065e5b6c69d5c74c4c5635b7f2a8`

**Task:** Explain MVCC, row locks and retry behavior for implementing a limited-capacity reservation workflow in PostgreSQL.

**Audience:** Backend engineer preventing double reservations under concurrency.

**Word budget:** 700

**Must cover:**
- Snapshot visibility versus explicit locking
- A concurrent reservation scenario
- Locking or atomic update choices and constraints
- Deadlock or serialization retry scope
- Concurrent test plan and failure trade-offs

### Scripted technical writing example

A snapshot supplies a visibility view but does not by itself reserve capacity; row locks or an atomic conditional update can coordinate concurrent reservation attempts.
- Citation `E-97077bd7efe0b786ecd70a09dfe2ac0de2b0d7cd92604a228d49195f83f84e10`: “A snapshot supplies a visibility view but does not by itself reserve capacity; row locks or an atomic conditional update can coordinate concurrent reservation attempts.”

**Candidate evidence:**
- `E-97077bd7efe0b786ecd70a09dfe2ac0de2b0d7cd92604a228d49195f83f84e10` · Scripted locking fixture · scripted_fixture · https://www.postgresql.org/docs/current/explicit-locking.html
  - A snapshot supplies a visibility view but does not by itself reserve capacity; row locks or an atomic conditional update can coordinate concurrent reservation attempts.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 9
Case: `B-afdb83895b67b2fe34e5da1f3594158996be34a8bf6c03c7822f2c519ba1342b`

Fingerprint: `4f5c94d453c273fb33d3384dd8f40b81cf7b961fbb7c9946de5a467a67f01a6d`

**Task:** Explain how to configure rolling Kubernetes deployments without sending traffic to unready instances.

**Audience:** Platform engineer improving a service release process.

**Word budget:** 700

**Must cover:**
- Deployment replacement and availability settings
- Readiness and endpoint selection
- Startup and liveness interaction during rollout
- Graceful termination and in-flight requests
- Rollout observation, failure and rollback checks

### Scripted technical writing example

Deployment availability settings constrain rolling replacement; readiness gates traffic while graceful termination helps account for requests already in flight.
- Citation `E-82cd08141a34f516c1b017dfcc4a9308c1935996a4ce3c8de0fcd769cd5c0afe`: “Deployment availability settings constrain rolling replacement; readiness gates traffic while graceful termination helps account for requests already in flight.”

**Candidate evidence:**
- `E-82cd08141a34f516c1b017dfcc4a9308c1935996a4ce3c8de0fcd769cd5c0afe` · Scripted rollout fixture · scripted_fixture · https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
  - Deployment availability settings constrain rolling replacement; readiness gates traffic while graceful termination helps account for requests already in flight.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---

## Draft 10
Case: `B-574bb9e05395ef3b1710d8fea2f61af420a0bd7de114487cbc58f48e9a848225`

Fingerprint: `a44929f21ee2d677b7a895399c4885523fc73724f5256fc398d4ce4671b36afb`

**Task:** Explain transactional outbox and idempotent consumers for publishing account events after a database update.

**Audience:** Engineer designing dependable asynchronous integration between services.

**Word budget:** 700

**Must cover:**
- Database commit and publish failure window
- Outbox record and relay flow
- Duplicate delivery and consumer deduplication
- Ordering and replay scope
- Recovery and testing considerations

### Scripted technical writing example

Writing an outbox record in the same transaction as data changes avoids the commit-and-publish gap; a relay can still deliver duplicates, so consumers need deduplication.
- Citation `E-9496cc309146f155e2b9bbb3e2b76090160e971e4ba6f2ef709a8475c791649f`: “Writing an outbox record in the same transaction as data changes avoids the commit-and-publish gap; a relay can still deliver duplicates, so consumers need deduplication.”

**Candidate evidence:**
- `E-9496cc309146f155e2b9bbb3e2b76090160e971e4ba6f2ef709a8475c791649f` · Scripted outbox fixture · scripted_fixture · https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
  - Writing an outbox record in the same transaction as data changes avoids the commit-and-publish gap; a relay can still deliver duplicates, so consumers need deduplication.

| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |
|---|---|---|
| correctness | | |
| completeness | | |
| clarity | | |
| evidence | | |
| concision | | |

---
