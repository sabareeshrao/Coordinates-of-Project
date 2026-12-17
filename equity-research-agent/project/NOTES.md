# Planning patterns — historical source review

The notebook sources below were fetched from the explicitly linked historical LangGraph revision, not run. Their saved outputs are not measurements for this project. See [references](docs/references.md) and [source inventory](docs/reference-inventory.json) for the exact commits, blob IDs and archival status.

| Pattern | Mechanism in the inspected notebook | Implications for this project |
|---|---|---|
| Plan-and-Execute | A typed plan lists tasks; a LangGraph planner node leads to an executor node, then a replanner routes to the executor or END using past step results. | Sequential adaptive execution makes plan changes and terminal decisions inspectable; enforce actual tool, step and whole-run limits independently of model prompts. |
| ReWOO | Plan text assigns tool outputs to evidence placeholders such as #E1, substitutes stored evidence into later inputs, then a separate solver uses the collected results. | Useful when dependencies are known ahead of time; fewer opportunities to change the plan during evidence collection. Typed references and appropriate validation remain necessary. |
| LLMCompiler | Streams a plan of indexed tasks into a scheduler; eligible tasks execute after required observations exist, independent work may execute concurrently; a join node either completes or asks for another plan. | Parallel dependency scheduling can reduce waits for independent tools but introduces concurrency, resource and ordering constraints. No speed or cost advantage asserted without measurement. |
| Plain ReAct | One agent loop chooses tools, observes results and iterates. The new comparator will use LangChain v1 create_agent and the same underlying inputs, tools, budgets and report validation. | This is a separate required implementation, not the archived stock agent. Compare under controlled conditions rather than assuming an improvement. |

**Selected implementation (future Batches 7–9):** bounded Plan-and-Execute with a ReAct executor and a structured Replanner, plus the independent plain ReAct comparator. Batch 1 contains environment and research notes only; no agent graph, financial tools, calculation engine, report or comparison has been implemented.

Agno's finance reasoning example uses a separate reasoning model and an OpenAI response agent with a finance toolkit. It is an optional reference, not a dependency or evidence that the LangGraph architecture executes identically. Stored example model names may be retired; don't change the archived baseline or infer runtime support from documentation alone.

Design consequences: source facts, calculations, model judgments and cited evidence must be typed and separate; a missing observation is not a zero; prompts cannot authorize provider use or tool execution; every proposed numerical figure must be validated against its actual source identity and arithmetic before publication. These controls will be implemented and tested in their designated later batches, not presumed present now.
