# Batch 03 — evidence-grounded writer graph

## Runtime architecture

Actual locked LangGraph `StateGraph(GraphState)`, compiled with named nodes, START/END
and conditional edges. `run_writer` requires a fresh, already-admitted task-scoped
ProviderGateway and optionally up to five previously retrieved Lesson contracts. It
does not load, persist, learn, or score lessons yet. Offline mode is default via
`run_offline(task_id)`; it cannot silently change to live mode.

```mermaid
flowchart TD
  start([START]) --> initial[Initial public research]
  initial -->|evidence| actor[Actor: draft round 0]
  actor -->|valid draft| critic[Critic: score and quote]
  critic -->|continue| search[Targeted revision research]
  search -->|new evidence or no queries needed| revise[Revisor: fix and cite]
  revise -->|valid revision| critic
  critic -->|threshold / gain / cap| finish[Finalize best evaluated draft]
  initial -->|guard or failure| finish
  actor -->|guard or failure| finish
  search -->|guard or failure| finish
  revise -->|guard or failure| finish
  finish --> endnode([END])
```

| State key | Contract and behavior |
|---|---|
| task / lessons | Exact pinned task and immutable tuple of optional injected lessons; only Actor sees lessons. |
| drafts / critiques / revisions | Append-only tuples of frozen Pydantic contracts. Each critique points at the exact draft fingerprint; revision links prior draft and one change per issue. |
| searches / nodes | Frozen SearchTrace and NodeTrace, including phase round, status, retrieved and newly registered IDs, rejection and dedupe counts, safe error category and usage attempt numbers. |
| new_evidence_ids | Only novel snippets registered by the current search phase. Provided explicitly to Revisor. |
| round | 0 initial; 1–3 revisions. In a failed search/revision this is the attempted round, not a fabricated draft. |
| stop_reason / stop_detail | Quality threshold, diminishing returns, revision cap, budget or failure, with narrower stable reason. |
| result | GraphResult: report, rounds, candidate evidence, searches, node timeline, attribution, injected lesson provenance and score provenance. |

## Role and evidence flow

1. Initial search derives at most three bounded queries from the pinned task topic and
   first two must-cover requirements. Each dispatch validates scope and limits in the
   existing gateway. Empty or rejected results remain visible; proceed after all
   requests only with at least one registered source. Every retry counts toward caps.
2. Actor receives topic, audience, must-cover list, word cap, registered evidence and
   up to five optional lessons. The gateway validates structured claims, source IDs,
   and exact quotes against run-owned candidate excerpts. Actor cannot choose tools,
   arbitrary URLs, or claim citations absent from the registry.
3. Critic receives the current draft and evidence but not lessons or prior critiques.
   The distinct prompt specifies rubric anchors (3/6/9), five integer 1–10 scores,
   issue criteria, explanations, proposed fixes, exact draft-body quotations, and
   bounded public-topic search queries. Domain validation rejects invented quotes,
   unknown omitted requirements, invalid criteria, duplicate/unsafe queries, extra
   overall field and malformed scores. Arithmetic is local Decimal mean.
4. When the critic requests queries, revision research records each returned candidate
   and identifies novel excerpt identities relative to the run's existing registry.
   Repeated identical excerpts keep original provenance. Empty/invalid queries
   may still be followed by a successful planned query; a provider failure or
   exhausted budget terminates safely. If no new evidence emerges from the requested
   phase, stop with `no_new_revision_evidence`. If the validated critic requests
   zero queries, explicitly log `no_queries` and permit an evidence-preserving revision
   against existing sources; do not claim newly researched content.
5. Revisor receives the exact prior draft, critique, all run-owned candidate evidence,
   and identifiers of newly retrieved excerpts. Validate length and citations plus
   exact issue IDs (one change record per issue). If novel excerpts exist, require at
   least one new evidence ID in revision citations. Require citations on non-targeted
   prior claims to survive unchanged; claims directly targeted by a verbatim issue
   quote can be rewritten or dropped. A revision failing checks is not appended.
   Citation preservation is an identity/quote guard, not semantic entailment;
   actual sufficiency and usefulness require independent judgment.

## Policy and fallback

After each valid critic output, apply in this priority order:

- overall >= 8: `quality_threshold`
- there is a previous score and current minus previous < 0.3: `diminishing_returns`
  (including unchanged or declining scores; with five integer criteria, observed
  increments are multiples of 0.2, so +0.2 stops while +0.4 continues).
- evaluated draft round >= configured cap (0–3): `revision_cap`
- otherwise continue.

Guard and provider/contract failures route directly to finalization; no implicit model
retry beyond the gateway's configured bounded retry. Ledger blocked/deadline at node
entry prevents dispatch. A recursion limit of 32 is a secondary graph guard. Under the
maximum revision setting the graph has at most four drafts, four critiques, three
revisions and one initial plus three revision-search phases. Select the best evaluated
eligible draft by critic mean, preferring earliest on ties. On a search/revisor/critic
failure, retain earlier evaluated best. An initial search/actor/first-critic failure
has no eligible evaluated draft; report `selected_round=null`, keeping valid but
unscored draft when available. Failure traces never echo provider error bodies.
Unexpected programmer errors are not disguised as successful graph runs.

## Offline evidence and reproduction

```bash
cd self-critiquing-writer/project
uv sync --locked
uv lock --check --offline
uv run --locked pytest -q
uv run --locked python tools/probe_batch03.py --results-dir /tmp/graph-evidence
python tools/audit_batch03.py
PYTHONPATH=src uv run --locked python -c 'from technical_writer.graph import run_offline; print(run_offline("T03").model_dump_json(indent=2))'
```

The separate graph fixture profile leaves Batch 02 role-contract fixture behavior and
byte-pinned corpus intact. The probe executes all 20 tasks with Python socket egress
blocked; saves the 20-row summary and three complete illustrative traces. Only runtime
`elapsed_ms` is omitted from deterministic trace snapshots, and round objects are
represented once in report plus round attribution/search linkage. CI byte-compares
all generated JSON and independently audits source identity, fingerprint, scores,
selection, changelogs, citations and usage. Full JUnit includes adversarial and cap
tests. The live gateway can be handed to the graph only after separate existing
approval; each dynamic exact-request digest still needs prior review. No real calls,
quality claims, human labels, costs, persistent memory or judge evaluation are implied.
Trace context explicitly disables LangSmith network tracing.
