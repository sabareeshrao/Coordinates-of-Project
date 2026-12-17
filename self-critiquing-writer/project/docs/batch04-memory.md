# Batch 04 — persistent Reflexion lesson memory

The writer's within-task history remains separate from long-term memory. The new
orchestrator reads a reviewed namespace snapshot before the Actor and, only in
acquisition learning mode, extracts candidate rules after the validated writer graph.
It uses no graph checkpoint as durable memory. No independent Judge runs here.

```mermaid
flowchart TD
  run[Exact public pinned task] --> mode{Memory enabled?}
  mode -->|Off| graph[Writer graph]
  mode -->|On| snapshot[Read approved scope from snapshot]
  snapshot --> embed[Embed pinned task query]
  embed --> top[Rank and keep up to five]
  top -->|Actor only| graph
  graph --> learn{Acquisition and learn enabled?}
  learn -->|No| done[Read-only run report]
  learn -->|Yes| repeated[Find recurring grounded critic issues]
  repeated --> extract[Separate lesson-extractor role]
  extract --> validate[Reject invalid or task-specific rules]
  validate --> vector[Embed validated rules]
  vector --> review[Pending or explicit review]
  review --> dedupe[Exact / cosine merge or bounded add]
  dedupe --> store[(Atomic namespace JSON)]
  store --> freeze[Frozen content-addressed snapshot]
```

## Contracts and extraction

- `IssueSource`: exact pinned acquisition task ID/fingerprint, round, draft
  fingerprint, critique digest, issue ID/digest and criterion. Occurrences are
  distinct by task/round/issue. This avoids confusing I-01 from two tasks or rounds.
- `Candidate`: concise general writing-method rule, source family, origin
  (scripted fixture or live model), at least two validated occurrences across
  different rounds of the same acquisition run. Every cited criterion must recur.
- `StoredLesson`: canonical stable ID (rule, scope, family), a normalized vector
  under one embedding spec, immutable contribution history, review state/rationale,
  and support counted by **unique acquisition tasks**, not model calls or issue count.
  The actor projection uses the existing Lesson contract; full provenance remains
  inspectable. No full answer, task-specific quote, raw critique, credential, or
  personal data is intentionally stored in the lesson file.
- `MemorySnapshot`: version, immutable config, revision and bounded lessons.
  `fingerprint` is canonical SHA-256 over the snapshot. Envelope digest, schema,
  vector dimensions/normalization, identities, scope and provenance are validated.

`extract_lessons` accepts only the exact GraphResult produced by that gateway and
only acquisition tasks T01–T10. Failure/budget/unscored runs produce no learning.
Group validated issues by criterion and normalized proposed-fix wording; require
the pattern in at least two rounds. Choose the latest critique containing a
recurring issue, use the distinct existing lesson_extractor role with its actual
draft/critique/evidence, and require all returned issue IDs to belong to recurring
groups. If nothing recurs, skip the model call. Each extraction is bounded to
three candidates, one extraction per run. Match against task questions, must-cover
requirements, draft claims and excerpts to reject copied task answers. Conservative
word length, writing-method verb, unsafe command/URL/injection/credential/PII
heuristics reject common unsafe forms. It is **not** a complete semantic or PII
detector: live rules require operator review and trusted local access.

## Storage, atomic updates and review

Default runtime root is a caller-provided ignored local directory, e.g.
`runtime/lesson-memory`. Namespace names match a restricted slug. Each namespace
has a single `memory.json`, last valid `memory.json.bak`, advisory lock and
`snapshots/<sha256>.json`. The store uses strict JSON, checks a bounded size,
refuses unknown schema/config/digest, serializes writers with an OS lock (POSIX
fcntl or Windows msvcrt), writes a same-directory temporary file, flushes/fsyncs
and atomically replaces the destination; POSIX directory fsync follows. It
never silently clears corrupt state. Explicit `recover()` restores the last
validated previous revision only if the current primary is invalid or missing.
Frozen snapshots remain unchanged across writes and resets; `read_frozen`
verifies their content ID before read. Locking is local-filesystem advisory, not
a distributed database protocol. The Windows branch is implemented but tested
only on Linux in this batch.

Default cap 64 lessons, configurable 1–100, at most 40 contributions per rule.
Exact normalized rule consolidation occurs within the same scope/family, keeps
canonical identity and dedupes repeated contribution fingerprints. Count unique
source tasks even if one task shows the issue repeatedly. For approximate
duplicates, compare cosine only in the same scope/family and review state; use
configured threshold (default 0.90, range 0.70–1.0) and stable ID tie break.
Keep all provenance and original variant rules; do not silently merge pending
paraphrases into approved guidance. Exact canonical wording already approved can
add new validated provenance; a rejected exact rule stays rejected. At capacity,
return a visible rejection rather than evicting existing rules.

New real or unreviewed rules default pending and never enter prompts. An
explicit operator decision (approve/reject, safe rationale, expected snapshot
digest) can change review; a deliberate approved scope change can promote a
family rule to global, with collision and multifamily narrowing guards.
No fake human reviewer. A separate author-reviewed fixture policy recognizes
exactly ten family rules and three cross-family rules, only for scripted
candidates; everything else remains pending. The rule list is inspectable in
`memory_fixtures.py`. This policy is test-fixture review, not human quality
calibration or evidence that AI generated useful novel knowledge.

## Embeddings and budget

`EmbeddingSpec` distinguishes the fixed 128-dimensional `scripted-hash-v1`
signed SHA-256 lexical feature test double from real OpenAI text-embedding-3-small
or text-embedding-3-large. The deterministic test double is not a semantic model.
Validate exact input count, finite nonzero vectors and dimensions, normalize,
and calculate cosine rounded to eight decimals. Store spec and mode must match
gateway; changing embedding models/dimensions requires a separate namespace
or deliberate migration/re-embedding. No mixed-model similarity.

The live adapter uses the locked OpenAI SDK with float encoding, reviewed model
and dimensions, explicit HTTPS endpoint, no environmental proxy/redirect or SDK
retry. See [official Create embeddings API](https://developers.openai.com/api/reference/resources/embeddings/methods/create).
Check returned model, indices, usage and vector shape. A real request requires
the existing task-bound authorization, dated price book with explicit embedding
rate, exact per-request digest including texts/model/dimensions/purpose,
approved total cost, credential and safe environment; the held-out route only
permits the pinned task-query embedding. Hard embedding attempt/token/time/cost
reservations and actual reported tokens reuse the same task ledger including
pre-Actor retrieval and post-graph extraction/embedding. Missing usage blocks;
overrun/deadline/invalid response fail visibly. Configured rates are not invoices.
PriceBook now includes optional embedding rates; previously reviewed price-book
digests must be renewed if using the extended contract. Actual SDK request is
tested with HTTPX MockTransport and dummy keys only, not provider credentials.

## Retrieval and isolation

Retrieve from approved global and matched-family records, skip an empty set without
embedding, embed exact pinned family/topic/audience/requirements query once, rank
by cosine descending, then support descending, then ID ascending. Apply configurable
minimum score (default 0.01) and top-five cap. Return scores and full provenance
and inject only the projected Lesson tuple into Actor. Critic, Revisor and Judge
receive no direct lesson list. The memory-on/OFF graph profile is otherwise the
same scripted model; the fixture Actor does not claim memory improves its output.

- OFF: no store access, namespace creation, query embedding, extraction or writes.
  Contradictory learning/snapshot flags are rejected.
- ON read-only: snapshot at beginning; no learning unless explicitly enabled.
- Acquisition learning: only T01–T10 can extract and write. Pre-Actor retrieval
  can use prior reviewed rules, then embed validated candidates before updates.
  Each candidate update is atomic; a later failure may leave earlier successful
  updates recorded rather than pretend an entire multi-candidate transaction.
- Held-out T11–T20: ON requires a frozen snapshot and forbids learning; the gateway
  independently blocks lesson extraction and rule embedding for held-out tasks.
  Snapshot/schema prevent held-out provenance; no writes occur on retrieval.
- Retrieval errors fail closed before graph invocation, not silently switching
  memory OFF. Post-graph extraction/provider/budget/store errors surface in
  `learning_status`; preserve graph result and any earlier successful updates.

## Reproduce and use locally

```bash
cd self-critiquing-writer/project
uv sync --locked
uv run --locked pytest -q
uv run --locked python tools/probe_batch04.py --results-dir /tmp/day06-memory
python tools/audit_batch04.py
```

Example using the actual graph and persistence (public fixtures only):

```python
from technical_writer.memory_store import JsonLessonStore, MemoryConfig
from technical_writer.memory import run_memory_offline
from technical_writer.lesson_schema import Review

store = JsonLessonStore("runtime/lesson-memory", MemoryConfig(namespace="demo"))
result = run_memory_offline("T01", store=store, enabled=True, learn=True)
# Default pending: inspect all rule variants and actual provenance before review.
current = store.inspect()
decision = Review(status="approved", reviewer="operator",
                  reason="Reviewed reusable writing guidance.")
current = store.review(current.lessons[0].id, decision, expected_digest=current.fingerprint)
frozen = store.freeze()
held_out = run_memory_offline("T11", enabled=True, frozen=frozen)
off = run_memory_offline("T11", enabled=False)
# Explicit reset, never automatic; frozen snapshots survive.
old = store.inspect()
store.reset(namespace="demo", expected_digest=old.fingerprint)
```

The deterministic probe uses a temporary directory, reopens the namespace for
each task, trains on ten acquisition tasks with actual graph and extractor,
freezes the result, then runs ten distinct held-out queries read-only. The JSON
snapshot is a public synthetic evidence capture, not the user's private memory.
The learning JSONL holds exact drafts, critiqued quotes, candidate provenance,
updates and scripted usage; elapsed runtime is omitted rather than invented
for byte-reproducibility. The independent stdlib audit recomputes identities,
recurrence, support, round links, scope, usage and test inventory. No benchmark
lift, measured semantic quality, real provider bill or human scoring is reported.
