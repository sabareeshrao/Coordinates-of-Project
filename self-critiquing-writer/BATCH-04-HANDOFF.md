# Day 06 Batch 04 — Reflexion persistent lesson memory

**Local acceptance: PASS for Tasks 25–32.** Real LangGraph acquisition runs, disk-backed
lesson memory, frozen held-out reads and provider-free verification. Live credentials,
real model calls/costs, independent judge/calibration, comparative quality measurement,
Streamlit and IDE remain **Pending/later batches**.

## Tasks and acceptance evidence

| Task | Status | Implementation |
|---|---|---|
| 25 Persistent schema, provenance, support and scope | Pass | [lesson_schema.py](project/src/technical_writer/lesson_schema.py): frozen Candidate, IssueSource (task/round/draft/critique/issue identities), Review and StoredLesson; acquisition-only provenance, repeated criteria, unique-task support count, family/global scope; snapshot schema/digest and strict vector identity. |
| 26 Generalizable extraction | Pass | [lesson_extraction.py](project/src/technical_writer/lesson_extraction.py): actual validated graph result, recurring criterion + normalized fix across rounds, separate extractor call, one extraction per acquisition run, exact recurring issue IDs, reject copied task answers, unsafe/non-general rules, malformed replies. No extraction on insufficient recurrence, failed runs, memory OFF or held-out tasks. |
| 27 Durable JSON store + recovery | Pass | [memory_store.py](project/src/technical_writer/memory_store.py): namespace-specific bounded JSON, digest and schema validation, local advisory writer locks, fsync/atomic replace, last-valid backup, explicit recovery, reset with CAS digest, saved frozen snapshots; actual subprocess restart test and simulated write interruption/corruption. |
| 28 Swappable embedding interface | Pass offline and live implementation/mock; real Pending | [embeddings.py](project/src/technical_writer/embeddings.py), deterministic lexical hash adapter and real locked OpenAI embeddings SDK adapter via exact reviewed operation digest; mode/dimension/finite-vector checks, token/cost/attempt/deadline accounting in existing gateway; SDK HTTPX mock verifies endpoint, model, body and reported usage, not real calls. |
| 29 Similarity and exact deduplication | Pass | Same-scope exact normalized rule merge; configurable cosine threshold and deterministic tie, reviewed-state isolation, preserve canonical rule and original variant/provenance, count distinct source tasks, bounded total and contribution sizes, explicit capacity rejection. Test similarity merges, same-task retry support, review boundaries, capacity. |
| 30 Relevant top-five retrieval and actor injection | Pass | [memory.py](project/src/technical_writer/memory.py): approved matching family/global rules, exact pinned task query, one embedding, cosine and retrieval floor, top-five maximum, deterministic score/support/ID tie, actual Actor injection. Actual held-out graph runs for all 10 paired families; unrelated families excluded. |
| 31 ON/OFF, freeze, namespace, inspect/review/reset and safety | Pass | OFF bypasses storage completely; ON read-only vs explicit acquisition learning; held-out requires frozen snapshot and forbids writes/extractor/rule embeddings, stored lessons never contain held-out provenance. Operator review with explicit decision/CAS, scope change guard, safe rule checks, frozen content IDs, reset and recovery. |
| 32 Tests and ten-task acquisition trace | Pass | [77 new tests](project/tests/test_batch04_memory.py), [336 total tests](project/results/batch04-pytest.xml), [ten-task learning JSONL](project/results/batch04-learning.jsonl), [frozen snapshot](project/results/batch04-frozen.json), [probe](project/results/batch04-probe.json) and [independent audit](project/results/batch04-audit.json). Restart, dedupe, relevance, cap, corrupt/invalid/malicious rejection, memory-off isolation, exact live-shaped embedding SDK mock and frozen held-out reads. |

## Executed evidence

- `uv lock --check --offline`: 83 locked package records, no new dependencies.
- Full locked pytest: **336 passed, 0 failures/errors/skips** (259 inherited + 77 new).
- Ten actual acquisition graphs, 20 extracted recurring-issue candidates; 13
  distinct reviewed fixture rules retained (10 family, three global). Seven
  exact consolidations demonstrably reduce duplicates; the three global rule
  supports are 3, 3 and 4 unique acquisition tasks. Each family rule has one
  source task and two recurring issue rounds. No padding or human quality claims.
- Ten actual held-out graph runs from one immutable frozen snapshot; all ten
  have a relevant matched-family hit, scope is enforced, five-result maximum,
  no writes. Memory OFF run skips retrieval and extraction entirely.
- Acquisition + held-out probe: **90 scripted model attempts, 80 scripted search
  attempts, 29 scripted embedding attempts, zero real provider attempts**.
  Separate OFF graph has 4 scripted model, 4 scripted search, 0 embedding attempts.
  Actual cost remains null. Not a quality ablation; Batch 06 owns measurements.
- Frozen snapshot SHA-256:
  `313bb0745c522c17da6a252a2be549d77bee694e16c2dc1fa431a755d7c79be2`.
- The stdlib independent checker reconciles all 20 contribution digests to exact
  grounded issue/draft/critique provenance, reviewed rules, support, counts,
  read-only snapshot and test inventory. CI checks prior captures and reproduces
  new capture bytes, alongside isolated baseline preflight.

## Design decisions and limitations

- Conservative recurrence uses the same normalized proposed fix and criterion in
  at least two rounds, not untested semantic issue clustering. Persist rule and
  provenance, not raw task-answer text. Live lessons remain pending until
  independent operator review; lexical/injection/PII checks are defense in depth
  and not complete semantic or private-data detectors. Fixture-policy approval
  is exact author-reviewed allowlist only, not human grading or measured AI learning.
- Offline signed feature hashing is a deterministic lexical test double, not a
  semantic embedding. Real OpenAI embedding dispatch requires explicit prior
  exact-input approval and reviewed price rates. Existing approval digest
  requires renewal if using changed PriceBook. No real API invocation or quality
  claims. Linux restart/atomic/recovery tested; Windows locking branch untested.
- Local trusted caller and filesystem boundary: hashes detect corruption, not
  malicious rewriting with recomputed hashes or cryptographic authorization.
  Updates are atomic per candidate; failures after earlier successful candidates
  retain those updates. Approximate matching is configurable and conservative;
  similarity does not prove equivalence. Pending variants require review.
- No catalog/release changes, no source coordinate IDE/UI work in Batch 04.
  Previous task registry, rubric, baseline notebooks and both locks remain intact.
  Next: **Batch 05 Tasks 33–40 — separate independent judge and human calibration.**

See [detailed memory architecture and commands](project/docs/batch04-memory.md).
