# Code Coordinate IDE — Project Catalog

Only the completed implementation builds are listed here. The AI Agents series links open the **enhanced applications**, not their original baseline examples.

## AI Agents Projects — 6 / 20

| # | Project | Latest enhanced IDE | Domains | Coordinates | Files | Steps |
|---:|---|---|---:|---:|---:|---:|
| 1 / 20 | Deep Research Agent with Verified Citations | [Launch V2 — 137 steps](https://sabareeshrao.github.io/Coordinates-of-Project/deep-research-agent/?v=2) | 14 | 119 | 18 | 137 |
| 2 / 20 | Production-Grade Document Q&A | [Launch V4 — 127 steps](https://sabareeshrao.github.io/Coordinates-of-Project/document-qa/?v=4) | 17 | 103 | 24 | 127 |
| 3 / 20 | Self-Correcting RAG Agent (Local) | [Launch V3 — 166 steps](https://sabareeshrao.github.io/Coordinates-of-Project/self-correcting-rag/?v=3) | 21 | 143 | 23 | 166 |
| 4 / 20 | Text-to-SQL Analytics Agent with Guardrails | [Launch V7 — 592 steps](https://sabareeshrao.github.io/Coordinates-of-Project/text-to-sql-agent/?v=7) | 24 | 544 | 48 | 592 |
| 5 / 20 | Resume ↔ Job Description Matcher | [Launch V2 — 891 steps](https://sabareeshrao.github.io/Coordinates-of-Project/resume-jd-matcher/?v=v2-93bb2051a817) | 23 | 805 | 86 | 891 |
| 6 / 20 | Self-Critiquing Technical Writer | [Launch V1 — 1,185 steps](https://sabareeshrao.github.io/Coordinates-of-Project/self-critiquing-writer/?v=v1-03298d98150c) | 23 | 1,097 | 88 | 1,185 |
| **Subtotal** | **6 / 20** | | **122** | **2,811** | **287** | **3,098** |

### AI Agents — application source and audits

| # | Application source | Dependency optimization audit | Implementation / revision audit |
|---:|---|---|---|
| 1 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/main/deep-research-agent/project) | [Dependency audit](deep-research-agent/coverage.md) | [Revision audit](deep-research-agent/history-audit.md) |
| 2 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/main/document-qa/project) | [Dependency audit](document-qa/coverage.md) | [Revision audit](document-qa/history-audit.md) |
| 3 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/main/self-correcting-rag/project) | [Dependency audit](self-correcting-rag/coverage.md) | [Implementation audit](self-correcting-rag/implementation-audit.md) · [Revision audit](self-correcting-rag/history-audit.md) |
| 4 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/main/text-to-sql-agent/project) | [Dependency audit](text-to-sql-agent/coverage.md) | [Implementation audit](text-to-sql-agent/implementation-audit.md) · [Revision audit](text-to-sql-agent/history-audit.md) · [Results](text-to-sql-agent/project/results.md) |
| 5 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/93bb2051a8179c88b2d9225b48d53bf87d6bafc5/resume-jd-matcher/project) | [Coverage / dependency audit](resume-jd-matcher/coverage.md) | [Final audit](resume-jd-matcher/BATCH-07-HANDOFF.md) · [Revision audit](resume-jd-matcher/history-audit.md) · [Results](resume-jd-matcher/project/results.md) |
| 6 / 20 | [Source code](https://github.com/sabareeshrao/Coordinates-of-Project/tree/03298d98150c4eb1f4dd1ce911319819b236a1f8/self-critiquing-writer/project) | [Coverage / dependency audit](self-critiquing-writer/coverage.md) | [Final audit](self-critiquing-writer/BATCH-09-HANDOFF.md) · [Revision audit](self-critiquing-writer/history-audit.md) · [Results](self-critiquing-writer/project/results.md) |

The six enhanced implementations have been built. Live model/API execution and measured benchmarks remain separate verification tasks; see each project's audit for its limitations.

## Standalone projects

| # | Project | Open IDE | Domains | Coordinates | Files | Steps |
|---:|---|---|---:|---:|---:|---:|
| 1 | Spring PetClinic | [Launch](https://sabareeshrao.github.io/Coordinates-of-Project/) | 18 | 641 | 81 | 722 |
| 2 | nanoGPT | [Launch](https://sabareeshrao.github.io/Coordinates-of-Project/nanogpt/) | 17 | 140 | 19 | 159 |
| 3 | GradStudio 2.0 | [Launch](https://sabareeshrao.github.io/Coordinates-of-Project/gradstudio/) | 22 | 237 | 39 | 276 |
| 4 | nanochat | [Launch](https://sabareeshrao.github.io/Coordinates-of-Project/nanochat/) | 40 | 762 | 44 | 806 |
| **Subtotal** | **4 projects** | | **97** | **1,780** | **183** | **1,963** |

### Standalone project audits

| Project | Coverage / domain inventory | Dependency / history audit |
|---|---|---|
| Spring PetClinic | [Domain inventory](petclinic-domains.md) | [Replay audit](petclinic-replay.md) |
| nanoGPT | [Coverage](nanogpt/coverage.md) | [Replay plan](nanogpt/replay-plan.js) |
| GradStudio 2.0 | [Coverage](gradstudio/coverage.md) | [Replay data](gradstudio/project-data.js) |
| nanochat | [Coverage](nanochat/coverage.md) | [History audit](nanochat/history-audit.md) |

## Collection totals

| Projects | Domains | Coordinates | Files | Replay steps |
|---:|---:|---:|---:|---:|
| 10 | 219 | 4,591 | 470 | 5,061 |

[Master specification — AGENTS.md](AGENTS.md)

Catalog maintenance: list only built projects; put the latest enhanced IDE first, with its version and exact replay-step count. Include the application source and dependency audit. Preserve original baselines in the repository, but do not list their IDE links or unselected upstream projects in this catalog. Counts refer to indexed source snapshots; replay order is a dependency-informed learning sequence rather than actual Git history.
