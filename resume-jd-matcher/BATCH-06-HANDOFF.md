# Day 05 Batch 6 of 7 — Code Coordinate IDE handoff

**Scope:** Enhanced application source pinned to [2e2845e5e8ee7a1501c55d9598a6f1d63e478e0a](https://github.com/sabareeshrao/Coordinates-of-Project/tree/2e2845e5e8ee7a1501c55d9598a6f1d63e478e0a/resume-jd-matcher/project). This Batch 6 commit adds a source-only, reproducible educational replay and its QA artifacts; no application/baseline edits, provider calls, completed-catalog edits, or release assertion. Session/data version: `v1-2e2845e5e8ee`. No prior Day 05 IDE/version to migrate.

## Work and acceptance evidence

| Task | Result |
|---|---|
| 43 — Pin and history | Complete: exact Git tree, five authored application commits plus original prompt commit. Original six MIT upstream archived blobs rechecked; historical LangGraph pointer, notebook and license rechecked. Application history is not a replay. |
| 44 — File inventory | Complete: all 92 tracked application paths enumerated, 85 included, seven excluded explicitly (six original archive files, one generated lock). No unreadable paths. Generated binary fixture PDFs/DOCX and local/private outputs are not tracked; generator, manifests and sanitized saved synthetic artifacts are included. |
| 45 — Source extraction | Complete: AST-based Python ranges, language-appropriate config/Markdown/CSV/JSON, 56 grouped record ranges containing 255 recorded identities, all exact pinned bytes. 15,071 mapped physical lines, including 14,430/14,430 nonblank; no overlap or unmapped included ranges. |
| 46 — Domains/layers | Complete: 23 nonempty audited functional domains, 20 mixed-domain files; independently assigned technical-layer ring, one primary/one physical file row/one empty creation each. Exact range assignments and reconciled totals in coverage. |
| 47 — IDs/metadata | Complete: 802 stable path/range-derived source IDs (no step rank), factual labels/comments, deterministic positions/colors, exact source. |
| 48 — Directed relationships | Complete within documented scope: 1,546 deduplicated source-supported directed pairs; evidence line/path/kind stored. Dynamic/protocol wiring reviewed; 142 unresolved typed/dynamic sites and 273 external import sites reported, not guessed. |
| 49 — Separate prerequisites | Complete: 1,717 hard structural/procedural/pedagogical constraints separately stored. Naive alphabetical source-path order 407 static / 672 hard violations; final 0/0. Zero combined SCCs or deferred pairs; reviewed incorrect manifest destination cycle and corrected producer direction. Static edges are not runtime traces. |
| 50 — Replay | Complete: 802 actual source blocks + 85 dedicated empty creations immediately before first block = **887 events**. 15 phase runs, 91 block-level file switches; preserves source order in editor and avoids revisits where feasible. Not a forced runtime or historical order. |
| 51 — IDE UI | Implemented: reused current Day 04 UI behaviors, only Day 05 data/namespace; versioned local assets, progressive explorer, build-stepwise on, domain/file/technical layers, direct-link trace, navigation, saved sessions, tabs and exact copy, pan/zoom/rotate, scopes, boundaries and resize. Reused UI and pure logic checks pass; actual browser/visual interaction remains Pending (see below). |
| 52 — Independent verification | Rebuild, Git/AST/range/coverage/reference/replay/copy/layout/version checks and app regression pass, see verification.log. Full real browser smoke script and CI recipe supplied; local browser launch blocked by missing executable. |

## Exact evidence, reproduction and changed files

- [Preview instructions](PREVIEW.md), [IDE](index.html), [coverage and domain inventory](coverage.md), [readable coverage](coverage.html), [machine inventory](pinned-inventory.json), [dependency audit](dependency-audit.json), [history audit](history-audit.md), [history view](history.html), [actual Git history data](authored-history.json).
- Generator and classifications: `generate-data.py`, `domain-spec.py`. Generated artifacts: `assets.json`, `project-data.js`, `source-01.js`–`source-09.js`, `manifest-01.js`–`manifest-03.js`, `edges-01.js`–`edges-07.js` and generated audits listed above. Every generated file reproducible from pinned Git objects; no mutable-branch fetch required at runtime.
- UI: `index.html`, `code-ide.js`. Independent reproducibility and acceptance: `verify-ast.py`, `verify.cjs`, `browser-smoke.cjs`, [verification.log](verification.log), `.gitignore` (local QA/cache files), `../.github/workflows/resume-jd-matcher-ide.yml` (QA only, not deployment), this handoff and PREVIEW.md. No corresponding pinned application workflow falsely indexed.
- Commands from this directory: `python generate-data.py TEMP_DIR` (different PYTHONHASHSEED, cmp each output), `python verify-ast.py`, `node verify.cjs project`, `node --check code-ide.js`, `node --check browser-smoke.cjs`. Independent Git/AST verification checks 314 Python functions/methods/tests, 59 class headers and 215 class field declarations; all 887 forward/reverse transitions, exact excerpts for all 802 coordinates, initial empty and final exact full file for all 85; exact constraint order and source inventory. Loopback HTTP confirms exact static asset bytes; not a real visual check. Application regression: `cd project && env -u OPENAI_API_KEY uv run --locked pytest -q` — 241 tests passed (actual command output in log).
- `node browser-smoke.cjs` previously ran and exited 1: Chromium launcher reported missing `/usr/lib/chromium/chromium` (wrapper exit 127). No real screenshots, no completed browser acceptance, no assertion of all browser interactions. Browser QA script exercises desktop/narrow and clipboard for every coordinate. CI recipe installs real browser; CI outcome is not yet observed at authoring.

## Limitations and Batch 7 prerequisites

1. Run the real browser acceptance workflow on a browser-equipped runner, inspect screenshots at normal/narrow viewports and actual behavior; repair any findings before release. Static layout logic checks and loopback HTTP do not substitute.
2. Verify actual GitHub Pages asset revision/URLs and browser console/network, replay synchronization, history/session, copy/paste and navigation; use only the verified deployment for catalog publication.
3. Review complete audit and any unresolved dynamic references; no runtime execution trace and no dependency-completeness claim beyond mapped evidence. The pinned educational source includes synthetic benchmark/evaluation files, not binary inputs. Archived baseline remains separate, immutable and accessible through pinned links; generated lock likewise linked.
4. Previous model-dependent evaluation/baseline metrics and live paired model variation remain Pending until explicitly authorized real credentials and prerequisites are available; don't convert scripted test observations into live claims. Full application and safe demo instructions remain unchanged.
5. No previous Day 05 session migration required. Preserve unrelated projects and catalog; do not label Day 05 completed merely from this candidate.

Stop after Batch 6. No Batch 7 work was performed.
