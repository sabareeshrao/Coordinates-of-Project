# Preserved upstream Reflection and Reflexion notebooks

## Provenance

The files under `upstream/` are exact original byte copies from [langchain-ai/langgraph at 23961cff61a42b52525f3b20b4094d8d2fba1744](https://github.com/langchain-ai/langgraph/tree/23961cff61a42b52525f3b20b4094d8d2fba1744/docs/docs/tutorials). That revision is explicitly named by the archived-example update [fbcb8a911b626b4373fd4aff9624124e9532987f](https://github.com/langchain-ai/langgraph/commit/fbcb8a911b626b4373fd4aff9624124e9532987f) of Jan 26, 2026; the pinned source commit date is Jan 9, 2026. The pinned tutorial paths are under docs/docs/tutorials, not the later placeholder files under examples/. The license and original docs dependency declaration are preserved. The local path for the upstream docs TOML is named docs-pyproject.toml only to distinguish it from our isolated setup; content is unchanged.

All four raw file Git blobs matched GitHub's contents metadata. `provenance.json` stores both Git blob IDs and SHA-256 hashes, source path, size and source revision. Original notebook outputs/metadata remain intact and are historical upstream captures, not results generated here. A narrow common key-pattern scan is part of the preflight; it is not a comprehensive secret/privacy audit.

## Baseline environment

Reflection notebook: installs LangGraph and langchain-fireworks/Tavily; constructs ChatFireworks using the upstream Mixtral model name. It uses a generation and free-text reflection loop with an in-memory *thread checkpointer*. No semantic cross-task lessons are present.

Reflexion notebook: uses ChatAnthropic with the upstream Claude 3.5 Sonnet model name, community Tavily tool and structured Pydantic answer/reflection/search-query schemas. Revision uses research and references; MAX_ITERATIONS is checked against trailing AI/tool message count. It does not implement a durable generalized cross-task lessons store or our numerical rubric. The original retry path adds a list to state despite its dict annotation; this is a source-visible potential failure, not a reproduced live exception. Do not silently patch either upstream notebook.

The notebooks' install magics request unconstrained upgrades; the recorded code/kernel metadata does not establish exact original dependency versions. We resolved a *separate* uv lock for explicitly imported libraries with a package upload cutoff equal to the pinned source commit date. This is a reproducible preflight environment, not a claim to reconstruct the historical kernel or model availability. Python 3.12 for the isolated setup; the historical Reflection kernel metadata reports 3.11.9 and Reflexion 3.12.3. License: MIT, see upstream/LICENSE.

```bash
cd self-critiquing-writer/project/baseline
uv sync --locked
uv run --locked python preflight.py
```

The preflight verifies the exact hashes, validates notebook JSON/schema, compiles all Python source cells with top-level await support (skips original pip magics without executing them), imports required libraries/APIs and executes only verified pure original stopping functions with synthetic states under a network-denying audit hook. It does not execute model constructors, credential prompts, search, remote Mermaid diagram generation, or full notebook graph cells. Baseline execution that contacts providers remains **Pending**: requires separate explicit Fireworks, Anthropic and Tavily authorization, credentials, availability of the historical model names, approved costs and an isolated controlled execution/review. Do not run "Run All" or notebook pip-upgrade cells as part of offline QA. Historic models may no longer be served; if model compatibility requires a substitute, create a separate labeled adaptation rather than changing original bytes. No baseline metrics are invented.
