# Batch 08 — exact-source Coordinate IDE and replay

**Tasks 57–64: completed and locally verified.** Pin: [actual Batch 07 commit](https://github.com/sabareeshrao/Coordinates-of-Project/commit/03298d98150c4eb1f4dd1ce911319819b236a1f8). This is a static source-learning IDE, not another application, generated example code, runtime telemetry, or a claim that the source was originally authored in this learning order. The Python application and its prior acceptance evidence remain unchanged. Batch 09 owns release acceptance, public deployment verification and the catalog.

## Task-by-task acceptance

| Task | Implementation and measured acceptance |
|---|---|
| 57 — documentation and pin | [Local usage and reproducibility](IDE-GUIDE.md); [pinned inventory](pinned-inventory.json) enumerates 168 Git objects (88 indexed files / 80 explicit exclusions), exact blob IDs/bytes and reasons. Actual repository-relative workflow is indexed. No unreadable files. 510 application tests passed again. |
| 58 — source coordinates | [Generator](generate-data.py) uses Python AST definitions, methods and compound statements; complete original source order within each file, meaningful reviewed structural markers for JS, YAML, JSON/JSONL, TOML, Markdown, and documented fallbacks. 1,097 nonoverlapping ranges, 10,994 physical lines, all 9,620 nonblank lines covered; independent Python verifier checked 1,780 AST units across 62 Python files. All source files and every excerpt compared to Git. |
| 59 — domains and layers | [Domain specification](domain-spec.py) maps block responsibility, not a predetermined target count: 23 populated functional domains, 26 mixed-responsibility files, 13 technical layers. One real physical file row, mixed-domain markers, separately encoded layer and type. [Coverage](coverage.md) gives assignments and exact ranges. |
| 60 — dependencies and replay | [Dependency summary](dependency-summary.json) and lossless [compressed audit](dependency-audit.json.gz) retain 2,975 source-supported directed pairs, exact evidence, 3,228 hard prerequisites, 24 workflow targets, 5 artifact producer/consumer pairs, unresolved/external sites, and SCC diagnostics. Baseline path order violated 483 static edges and 817 hard constraints; final order violates zero hard constraints and retains one documented cyclic static exception. Not an inferred runtime call graph. |
| 61 — generated source and data | [Asset manifest](assets.json), source shards, manifest shards, edge shards, [entry HTML](index.html) and project-specific data. 88 empty creation events and 1,097 source introductions give 1,185 construction events. Every file is created exactly once immediately before its first block. IDs, exact source, pin and versioned revision are checked. |
| 62 — Coordinate IDE | Reused the repository-authorized existing IDE interface, adapted the actual data and project namespace, documented [controls](IDE-GUIDE.md): canvas/domain scope, colors and shapes, mixed files, editor with exact source/ranges, build/full modes and three copy actions, explorer/tree search, splitters, pan/zoom/rotation, future preview, persistent connections, navigation and state restoration. All previous projects remain unchanged. |
| 63 — source coverage and history | [Source coverage](coverage.html), [Git history](history.html) and [history audit](history-audit.md) enumerate eight real authored commits through the pin, not invented step timestamps. Independent Git/AST, Node source and dependency checks cover each ID, range, mask, revision prefix (1,186 including zero) and evidence location. No earlier Day 06 IDE existed; incompatible sessions are rejected. |
| 64 — deterministic and Chromium verification | [41 generated artifacts matched byte-for-byte](ide-evidence/rebuild-audit.json). Offline regression checks all 1,185 forward and reverse transitions, 2,853 stable adjacent geometry layouts, 176 compact creation checks, 1,185 narrow layouts. Real Chromium checked 2,370 DOM transitions, 88 creations, 23 domain scopes and all 1,097 actual clipboard copies; no page errors or external network requests. Desktop 1440×900, narrow 800×720, and mobile 390×844 passed. |

## Evidence and reproduction

- [Independent AST audit](ide-evidence/ast-audit.json), [offline Node verification](ide-evidence/verification.log), [application JUnit](ide-evidence/app-pytest.xml) (510 passed).
- [Browser audit](ide-evidence/browser-audit.json), [independent screenshot dimension and original PNG SHA-256 audit](ide-evidence/browser-independent-audit.json). These local results were measured with Chromium 158.0.8127.0. Review captures are full-resolution compressed WebP copies of actual screenshots: [all domains](ide-evidence/overview.webp), [desktop](ide-evidence/desktop.webp), [writer graph](ide-evidence/writer-graph.webp), [narrow](ide-evidence/narrow.webp), [mobile](ide-evidence/mobile.webp). The workflow uploads original, newly captured PNGs. Canvas is intentionally pannable; at narrow widths use file-pane toggle and canvas zoom/pan to inspect the full graph.
- [CI workflow](../.github/workflows/self-critiquing-writer-ide.yml) checks Git blobs and AST, all replay transitions, a fresh deterministic rebuild, and real Chromium with clipboard and screenshot verification. Local evidence is not a claim about a remote workflow run; inspect Actions for the committed revision's status.

From this directory, with the pinned Git history available:

```bash
python verify-ast.py
node verify.cjs
python generate-data.py /tmp/day06-rebuilt
# Use the CI workflow's byte comparison against all 41 regenerated artifacts.
npm install --prefix /tmp/day06-browser --no-save --no-package-lock playwright-core@1.62.1
/tmp/day06-browser/node_modules/.bin/playwright-core install chromium
NODE_PATH=/tmp/day06-browser/node_modules IDE_QA_DIR=qa node browser-smoke.cjs
python verify-browser.py qa
cd project
uv run --locked pytest -q
```

From the repository root, run `python -m http.server 8000 --bind 127.0.0.1` and open `http://127.0.0.1:8000/self-critiquing-writer/`.

## Boundaries and remaining acceptance

- Static evidence includes direct import/call/name relationships with source lines and explicitly reviewed file/artifact prerequisites; 489 unresolved typed/dynamic/wildcard sites and 377 external import sites are reported rather than invented. One cyclic static reference from experiment-plan source pin to its own test is deliberately retained; it is not a hard prerequisite. No runtime execution order is implied.
- Generated result evidence, lockfiles, original upstream archive, empty package marker and planning/handoff files remain in the pinned repository inventory, with explicit exclusion rationale. They are not fabricated as editable code coordinates. Original baseline wrapper and provenance are indexed.
- Application acceptance is offline with scripted providers. Real provider costs, live benchmark metrics and ten genuine human labels remain Pending. No secret or live call was used here.
- Batch 09 remains unimplemented: repeat final release acceptance, verify public deployment and catalog, record actual links/results and pending human/live authorization steps.
