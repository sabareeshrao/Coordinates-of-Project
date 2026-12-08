# Project 2 authored history

The original agent is unchanged; [its upstream audit](../pdf-qa-agent/history-audit.md) covers the original one-commit history. The enhanced source is newly authored for Day 02.

- [71425c8](https://github.com/sabareeshrao/Coordinates-of-Project/commit/71425c81cd81317213feb6ed5bafa21364a89549): corpus manifest and 30 questions, ingestion, retrieval, answers, API/UI, evaluation, Docker.
- [b427644](https://github.com/sabareeshrao/Coordinates-of-Project/commit/b427644522bccd7e04bf9f14546329d537296898): stable UUIDs compatible with Qdrant, safe rebuild, deduplication, tests and CI.

The learning sequence is reconstructed from pinned source dependencies, not exact within-commit authorship chronology. No upstream file modified.

- [c609a78](https://github.com/sabareeshrao/Coordinates-of-Project/commit/c609a780a881d2872f75b73ec8458dd09fffd097): fixed async fusion compatibility identified by CI and re-audited the replay. New source is pinned to c609a780a881d2872f75b73ec8458dd09fffd097; v1 sessions mapped by path and symbol.

## Dependency-only audit v3

Expanded references and corrected 3 prior ordering violations; no source changes. Verified V2 CI and Pages deployment. V1 and V2 saved prefixes retained. See [coverage](coverage.md).

## V4 locality refinement

Prioritize baseline and local Qdrant bootstrap as early phases; reduce file switches from 35 to 24 with unchanged source, edges and constraints. Preserve all V1–V3 prefixes. No claim of globally minimal file switches.
