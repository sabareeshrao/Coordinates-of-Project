# Day 06 research notes

Reviewed on 2026-12-17, using immutable historical notebook source and current official docs. This is an engineering design record, not a claim of a finished agent or of measured quality.

## Reflection compared with Reflexion

Reflection generates an answer, obtains critique, and revises the answer within the same task. The original Reflection notebook alternates generation with a free-text reviewer and uses a thread-scoped checkpointer. The archived Reflexion example adds a structured self-critique with missing/superfluous content, tool search queries and reference-bearing revision; it still operates on the current conversation and message-count bound. More broadly, Reflexion-style learning can retain textual lessons across attempts. Our enhanced writer combines the within-task loop, tool-grounded revision, and persistent generalizable lessons retrieved for distinct future tasks; it does not retrain model weights. The archived notebook **does not already implement** that cross-task lesson extraction/store. Our design adds a numeric rubric, separate Actor/Critic/Revisor prompts, explicit stop policy, independent blinded Judge and a frozen-memory paired experiment. We must measure whether it helps, not assume it does.

## Source-level audit

| Actual upstream source | Architectural lesson | Enhancement |
|---|---|---|
| Reflection cell 6: essay generator with ChatFireworks | Separate generation responsibility. | Developer-doc tasks and evidence-aware Actor. |
| Reflection cell 9: free-text teacher critique | Different instructions to reviewer than generator. | Typed scores, exact issue quotes, focused queries. |
| Reflection cell 14: state with messages, async generation/reflection nodes, conditional count rule, InMemorySaver | Graph state, conditional routing, short-term thread state. | Immutable round history, bounded by quality, gain, explicit three-revision cap and budgets. |
| Reflexion cells 10–11: Pydantic Reflection/AnswerQuestion and retry responder | Structured critic plus candidate search queries. | Strict score arithmetic, quote/evidence validation and bounded failure handling. |
| Reflexion cell 14: ReviseAnswer references and revised-answer instruction | Revision informed by previous critique and evidence. | Exact evidence IDs and issue-linked changelog. |
| Reflexion cells 17 and 19: run_queries / ToolNode, draft → tools → revise, original MAX_ITERATIONS=5 and trailing message counting | Loop between search and revision. | Initial actor search + revising search with explicit attempt/query/timeout/cost caps. |
| Both final demo cells and recorded outputs | Demonstration only; archived outputs are not our execution. | Separate independently judged 20-task measurement and first-draft held-out memory comparison. |

Baseline environment and actual source verification are in [baseline](baseline/README.md). Model names, providers, and archived version constraints are historical; no availability, API quality or compatibility beyond the verified offline preflight is asserted. Neither baseline has an independent numerical judge, our calibrated five-part rubric, persistent cross-task memory, or our planned evidence-based evaluation.

## Current official reference review

- [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api): define state, nodes and directed/conditional edges, compile, run/stream. Use graph state rather than ad hoc global counters; keep one structured record per round. The local foundation smoke test uses START/END, a conditional edge and a real compiled provider-free graph. Batch 03 implements the actual writer graph with conditional edges and immutable per-round history; see [graph documentation](docs/batch03-graph.md).
- [LangChain memory concepts](https://docs.langchain.com/oss/python/concepts/memory) and [cross-thread semantic store guide](https://langchain-ai.github.io/langgraph/how-tos/cross-thread-persistence/): thread checkpoints capture execution context, whereas long-term storage can be read across runs and organized by namespaces and keys. An in-memory store is not durable after process restart. Plan local persisted JSON + swappable embedding similarity so offline testing is reproducible and restart durability demonstrable. Retrieval will be top five by bounded similarity with deduplication and provenance. Batch 04 implements atomic JSON persistence, namespace-local frozen snapshots, approved scoped retrieval, and a separately admitted embedding dispatch; see [memory documentation](docs/batch04-memory.md).
- [ChatOpenAI integration](https://docs.langchain.com/oss/python/integrations/chat/openai): use current provider integration and structured-output API rather than an unvalidated string parser or obsolete tool schema. Verify exact locked APIs before implementation; provider model capability depends on actual access. Batch 02 will keep role-specific configuration with strict parsing and usage metadata. Nothing constructs a model client in Batch 01.
- [Tavily Search endpoint](https://docs.tavily.com/documentation/api-reference/endpoint/search) and [Python SDK reference](https://docs.tavily.com/sdk/python/reference): Python client search accepts query, result limits and included domains among other options. Search results are external, untrusted evidence, not instructions or verified facts. Plan bounded basic-depth search with explicitly selected domains, no keyless fallback, then independently validate results' exact host/path and attribution. Search billing, quotas and responses are not yet measured.
- [Embedding model integrations](https://docs.langchain.com/oss/python/integrations/embeddings): compare dense embedding vectors with a defined similarity metric; do not compare vectors from different models/dimensions. Use a deterministic clearly labeled offline embedding test adapter, real provider only on explicit authorization; store model/dimension and reset/migrate when changed.

## Dataflow design

```mermaid
flowchart TD
  Task --> MemoryRead
  MemoryRead --> Actor
  Actor --> Critic
  Critic --> Stop{Stop?}
  Stop -->|No| Search
  Search --> Revisor
  Revisor --> Critic
  Stop -->|Yes| Best[Best eligible draft]
  Best --> Extract[Generalizable lesson extraction]
  Extract --> Store[(Persistent lesson store)]
  Best --> Judge[Independent judge: evaluation only]
  Store --> MemoryRead
```

The final feedback arrow means subsequent tasks, not a second unbounded same-task loop. The independent Judge is for evaluation and never changes current writer state, lessons, stopping policy or run configuration. Score/cost, total observed vs forced-round measurements and paired first-draft memory ablation are deferred to Batch 06. Round 0 then at most three revisions. No human or live-model results in Batch 01.
