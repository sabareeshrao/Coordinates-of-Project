# Deep Research Agent — authored revision and baseline history

This upgraded application was authored for the Day 01 requirements, not extracted from the upstream agent. The preserved baseline has its own [history audit](../web-research-agent/history-audit.md). The enhanced implementation is pinned to [a99e7569fb067c453226a97ce118c62102dd641b](https://github.com/sabareeshrao/Coordinates-of-Project/tree/a99e7569fb067c453226a97ce118c62102dd641b/deep-research-agent/project).

| Commit | Actual change |
|---|---|
| [b5cae9e](https://github.com/sabareeshrao/Coordinates-of-Project/commit/b5cae9ef43961c4f1e99946572ecc95eff716885) | Added the upgraded implementation, isolated original baseline, documentation and offline tests. |
| [a99e756](https://github.com/sabareeshrao/Coordinates-of-Project/commit/a99e7569fb067c453226a97ce118c62102dd641b) | Hardened citation/length checks, isolated the SDK-only scratch loop, added CI and checkpoint test. |

The learning sequence is dependency-informed, not the actual order of editing within a commit. No upstream source was modified. The first GitHub Actions test run [47972602289](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/47972602289) passed all seven offline tests; no live API requests or portfolio metrics were claimed.

## Revision 2

- [b4cda69](https://github.com/sabareeshrao/Coordinates-of-Project/commit/b4cda69290ecf15a5309ec6346839469445bbfca): added measured baseline instrumentation without editing original source, common evaluation and report aggregation, explicit counter-evidence, prompt delimiters, and new recovery/evaluation tests.
- Re-audited all previous source references, remapped changed ranges, and expanded the graph with additional source and artifact dependencies. The actual source snapshot is pinned to b4cda69290ecf15a5309ec6346839469445bbfca. See [coverage](coverage.md) for counts and migration effects.
