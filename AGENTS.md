# AGENTS.md — Coordinates of Project / Code Coordinate IDE

These rules are the reusable product and engineering specification for any AI agent building a Code Coordinate IDE for another software repository. Apply them regardless of the target language, framework, or project size. The PetClinic implementation in this repository is a reference, not a fixed data set to copy.

## 1. Goal and non-negotiable model

Build a synchronized visual IDE that lets a reader experience a software project being constructed, one source block at a time, and understand the actual code and its relationships.

- ONE coordinate represents ONE identifiable, non-overlapping source block in the pinned project source. A file is a container, not a second point for the same code. A domain is a cluster of files, not a point. A feature, use case, scenario, route description, or test intention is context, not an additional point duplicating an implementation.
- Use methods/functions (including constructors and tests), fields/declarations, class/interface/type headers, import groups, SQL statements or consecutive same-table seed INSERT groups (including dialect-specific INSERT IGNORE), configuration sections, markup sections, and other language-appropriate ranges. Prefer meaningful syntactic blocks over arbitrary line chunks. Do not treat whole methods and their individual statements as simultaneous overlapping coordinates. If a deeper statement-level view is implemented, make it a distinct drill-down layer.
- Group consecutive repetitive SQL INSERT statements targeting the same table into one source block and replay step, including intervening blank lines. Do not combine different tables, non-INSERT operations, or separate files. Keep DDL statements separate and preserve exact source lines. Describe the table and number of inserts in the short comment. When replay granularity changes, migrate saved steps and selected IDs by source range; a partially introduced group resumes at the entire group boundary.
- Preserve exact source text, original filenames and line numbers. Never invent a code block, line range, source comment, dependency, execution result, or Git history.
- A coordinate has stable identity independent of its development step, color, rendered position, or selection state. Keep logical identity separate from visual position. One block can have many relationships.
- Keep the development/learning sequence, execution flow and dependency relationships separate. Never use one universal number to imply actual runtime order.

## 2. Input and project ingestion

1. Ask for or use the authorized target repository or source directory. Record project name, repository URL, pinned commit SHA (or snapshot identifier), language(s), and source inventory. Do not modify the target project's implementation.
2. Enumerate all tracked files; account for included, excluded and unreadable files. Include source, tests, configuration, database scripts, relevant templates and styles. Exclude binaries, generated/minified files, vendored dependencies, secrets and build outputs unless explicitly justified. For private code, do not publish its contents on a public website without authorization.
3. Acquire exact source text from the pinned revision, preserving line endings/line numbering. Embed or serve only authorized sources; do not rely on fetching a changing main branch.
4. Prefer language parsers/ASTs for block boundaries and symbol resolution. For unsupported languages, use an explicitly labeled conservative fallback. Validate that each source range exists, is meaningful and does not overlap another block in the same layer. Report parser gaps instead of inventing coverage.
5. Assign a primary functional domain to each file/block based on project semantics. Derive domains for the new project rather than copying PetClinic's names or palette. Shared code retains one identity and connects to multiple consumers.
6. Create concise descriptions for all points: prefer adjacent source documentation, otherwise derive a factual one-sentence explanation from that block. Do not confuse an inferred description with a literal source comment or claim it was written by the original developer.
7. Make a coverage report: total tracked files, included readable files, exclusions with reasons, number of blocks by type, unresolved references, extraction approach, and pinned revision.

## 3. Data contract

Use this as a conceptual schema, with equivalent names acceptable:

- Project: id, name, sourceRevision, sourcePaths, excludedPaths.
- File: id/path, domainId, technicalLayer (with classification evidence or uncertainty), sourceText, firstStep, blockIds.
- Block: id, filePath, startLine, endLine, kind, symbol/signature (where available), domainId, comment, commentOrigin, position {x,y,z}, developmentStep.
- Edge: fromBlockId, toBlockId, relationshipKind, evidence (file/range/symbol), confidence, extractionMethod.
- Domain: id, label, color, fileIds.
- Replay: ordered events (file creation or block introduction), phases (optional), orderKind, sourceRevision.
- View state: currentStep, selectedBlockId, activeFilePath, openTabs, expandedFolders, scope, traceOrigin, camera, editor scroll, explorer scroll, layout widths.

All block IDs and references must resolve. Use project-relative path plus qualified symbol and/or pinned source range for identity. Do not encode sequence into the ID. Assign each block a unique replay step; file-creation events also occupy one step each. Event steps are contiguous. Keep a stable deterministic layout per scope; adding a later block must not reposition previously introduced points. File introduction is its own event immediately before its first block, not a coordinate. Keep file creation and source-block counts separate.

## 4. Development replay

- Start at step 0 with an empty map and empty project tree, unless restoring a saved session.
- Give each file one dedicated creation step immediately before its first source block. Show its file row, ancestors, active tab and empty editor with a brief File created message. In scoped view show an empty solid file circle; in overview preserve domain scope and show its domain ring even with zero blocks. Next introduces the first actual source coordinate. Rewinding across creation removes the file; rewinding to creation keeps it empty. No fabricated coordinates for files. Migrate saved old replay steps and selections to the corresponding new event.
- Next introduces exactly one file or one code block; Previous reverses the last replay event. Previously introduced blocks remain visible. Future blocks stay hidden unless explicitly previewed through connections.
- Use a dependency-informed, understandable learning sequence: project foundations, shared types/data, feature implementation, integration/presentation, tests and delivery as applicable. Adapt this order to the target project. Acknowledge cycles and framework conventions.
- Label reconstructed order honestly. Do not present it as the exact chronology of an original developer. If actual history is requested, provide a separate Git-history view with actual commits and dates; source line order and commit order cannot prove the precise order in which each block was authored.
- Show previous/next controls, a numeric step jump, restart and progress. Use Left/Up for previous and Right/Down for next. Do not intercept typing, text input, browser shortcuts or modifier keys.
- Clicking a built or future block to inspect it must NOT advance replay. Resume Next from the current replay step, not from the inspected block.

## 5. Layout and visual style

Default screen, left to right: [coordinate canvas] [project file explorer] [source editor]. Keep a compact navigation bar, not a permanent architectural explanation panel.

- Match IntelliJ IDEA's dark neutral appearance on both sides, with near-black/dark-grey canvas and editor, readable syntax colors and restrained accents. No bright distracting backgrounds or oversized dashboards.
- Functional belonging = color. Technical block type = shape. Use consistent domain colors across every view. Methods/functions can be circles, type headers diamonds, fields and other declarations squares; distinguish more kinds only where useful. A grey point means not yet introduced, not a functional domain.
- Distinguish three independent properties: node color = functional domain, node shape = syntactic block type, file boundary color and a small label beneath the filename = technical layer/responsibility. Overview domain boundaries retain domain colors. Do not create additional points or domains for technical layers. Use evidence from file declarations/paths, project-specific architecture, and an honest Other/unknown fallback; testing takes precedence over the file's production role. Labels must remain readable without relying on color alone.
- Replace permanent canvas interaction hints and top-bar color legends with a compact Color legend dropdown at the bottom of the coordinate canvas. Open an overlay containing two readable tables: coordinate colors (all functional domains plus future grey) and file boundary colors (all technical layers and responsibilities). Use actual shared palettes, filled dots versus outline rings, no visible hexadecimal/RGB color codes, and close on toggle, outside click or Escape. Combine shape hints and the dropdown button into a single compact, non-wrapping bottom row; at narrow widths hide redundant inline hints but retain every explanation in the dropdown. Do not resize or move the canvas when opening the legend.
- In a scoped domain view, show one compact, translucent responsibility chip INSIDE the existing map toolbar, outside the coordinate canvas, immediately to the right of Reset view as the rightmost item. Never overlay it on coordinates or labels. Replace the redundant visible scope text while the chip is present, retain accessible scope text, and use ellipsis with the full description in a tooltip at narrow widths. Reuse the exact domain palette and description from the color legend; hide in all-domains overview. In Connections mode the chip describes the pinned origin domain, not the inspected neighbor. Derive it from the authoritative scope and do not add another toolbar row.
- Domains are circular cluster boundaries; within a domain, show circular file clusters. Points are the actual code blocks. Clicking a cluster opens its constituent clusters/files, not a separate set of fabricated entities. Provide a simple way back to all domains.
- Use a freely pannable coordinate canvas, with no panning boundaries, cursor-centered zoom, drag-to-pan, Shift/right-drag to rotate, touch pan/pinch where supported and a Reset view control. The grid may be subtle. Do not reset the camera on every step.
- Provide an always-visible, clearly labeled one-click toggle in the map toolbar: Show only <selected domain> in overview, Show all domains in scoped view. Disable it only when no block is selected in overview. Clicking a domain title also isolates that domain. Preserve the replay step, synchronize selected block/file/scope, and keep node double-click reserved for connections.
- Use thin muted SOLID circular boundaries for domains and files, nearly transparent fills, and outlined domain-colored node shapes. Dashes are exclusively for connection lines, with shorter grey dashes for future links. Never dash outer rings.
- Hide vertical scrollbars without disabling scrolling; retain thin horizontal bars (about 5px in Chromium/WebKit).
- Single-click selects a block and opens its source. The selected point is visibly highlighted.
- Exactly one compact black rectangular label beside the selected node: "Type · short comment". The label follows the point during pan, rotation and zoom, stays within the viewport when possible, and remains one line. Truncate gracefully. Do not show a separate comment panel, step number, file path, line numbers, or long explanation in that label.
- Double-click a block to show its directly connected points and lines. Do not show lines for ordinary single-click or replay navigation. Dim unrelated points. Include cross-domain connections. Connected future blocks are grey; their lines are dashed. Inspecting them must not advance the replay. Provide Clear lines.
- Provide a bottom-toolbar Connections toggle with an independent previous/next/origin navigator. On entry, save the normal view and pin the selected block inside its domain ring; show only that origin and directly connected blocks grouped in solid file rings. Keep the origin and layout stable while inspection changes, including cross-domain links. On exit restore the original selection, scope, camera, tabs, scroll and unchanged replay step. Disable replay controls while active; arrow keys navigate connections. Use one selection state for the map, explorer and exact full-source editor. Persist mode, origin, and return snapshot in browser history/session. Unrelated file/code selection exits mode before normal inspection.
- Independently resize the map/editor split and project file explorer; the file explorer can be hidden. Keep editor usable at narrow widths.

## 6. Real IDE behavior

The editor is the actual full source file, not a collection of disconnected snippets or a screenshot of code.

- On selection open or activate the correct editor tab, scroll to the exact block and highlight its original line range. Keep all surrounding source available for context, even though replay counts only introduced blocks. Clicking a source line within a mapped block selects that coordinate. Allow file browsing and closing/switching tabs.
- Use language-aware syntax highlighting, line numbers, monospace font, original indentation, vertical/horizontal scrolling and a read-only editor unless editing is explicitly requested. Preserve text exactly when copied.
- Keep text bright and readable. Use a subtle transparent block selection (reference: about 9.5% blue overlay), not an opaque blue film. Highlighted text must not become dim, italic or unreadable. Real comments may have a restrained color; do not style valid XML/HTML as comments because of a broken lexer. Test multiline comment endings in each supported language.
- Copy selected block and full file with obvious controls. Place one compact icon-only copy button at the top-right of the selected code highlight, attached to the visible block and viewport (including during scroll/resize). Copy exactly the selected block's original source range, including an explicitly previewed block; show a temporary checkmark or failure icon without changing replay, selection, code layout, or highlight size. Hide when no block is selected or the selected range is offscreen. Keep accessible label and tooltip. Where a project supports stepwise source visibility, default it ON: reveal introduced ranges only, preserve original source order and line numbers, hide future rows without blank vertical space, show only an explicitly inspected future block as a preview without advancing replay, and provide an OFF toggle for full-source context. Copy Built excludes future previews; Copy File in full-source mode copies the exact original. Keep the dedicated file-creation event empty in either mode. Persist the display preference separately from replay.
- A compact collapsed Connected code blocks section may list related source blocks. Clicking one opens its source and exact highlighted range in the editor. Keep future previews grey and marked. Do not clutter the editor with generic purpose panels, source-evidence essays or duplicated metadata.
- File explorer: collapsible directory tree, search, active-file highlight, independent resize and automatic reveal of active filename. It starts empty and introduces a file and ancestors at its dedicated creation event. Hide not-yet-introduced files as replay moves backward. Explicitly previewing a future block may temporarily reveal just its grey file and necessary ancestors; this is not counted as introduced. Do not show the full future tree during normal replay. Color each introduced filename and file icon with its exact technical-layer file-ring color from the shared palette, including on hover and selection. Preserve the active row background and keep folders neutral and future preview files grey. Testing must use a clearly chromatic, readable accent (coral in the reference project), not silver/grey that can be confused with future files. Keep its file-ring, filename, icon and legend swatch identical. Set the file color when creating the stable row; do not rebuild or recolor the tree on each replay step. Include the layer in the existing file tooltip, not a new column.
- Provide an optional Domain boundaries toggle in the project explorer header. When enabled, outline contiguous same-domain sibling file runs using the functional-domain palette and a compact domain label; preserve physical folders, alphabetical ordering, row identity, active highlight and technical-layer filename colors. A domain may have multiple sections in different folders or runs. Never duplicate, reorder or reveal unintroduced files. Hide empty runs, including during search and rewind. When disabled, wrappers are visually absent and the original tree is unchanged. Persist this display preference separately from replay. Shared uses a distinct teal in the reference project, not grey.
- Build the tree DOM once (or use stable keyed nodes). Update visibility and selection in place; preserve folder state, scroll, row sizes and scrollbar gutter. No flicker, shaking, repeated collapse/expand, or forced scrolling on each block of the same file. Only reveal when the active file changes or is otherwise genuinely out of view.

## 7. Synchronization and persistent navigation

Use one authoritative selection/replay/view state, not independent UI variables that can drift.

- Any action (point click, connected block, file click, source line click, editor tab, step navigation, cluster navigation, browser history) must update the same selection state. Derive the active file, code range, tree highlight, domain scope and selected point from it.
- When selecting a file, restore its last inspected block or choose a sensible introduced block. When switching to a different functional domain from a scoped map, switch the map scope accordingly. Ensure the selected node and label are visible without needless camera changes; reveal the active editor tab and file row.
- Update/draw the map from current state before exposing a new scope label. Never show a Web label with Pet clusters or a highlighted editor file with no corresponding selected point.
- Use browser History API: push on meaningful navigation (coordinate, step, file, scope), replace current state for scroll/camera changes. Back/Forward must restore selected block, step, source file, tabs, scope, trace, camera and scroll. Do not push new history during restoration. Don't create a history entry on every pan frame.
- Persist the current session locally, keyed by project/revision or validated against the source snapshot. Refresh/reopen resumes the last state; explicit Restart clears the replay. Safely handle missing/deleted IDs or outdated saved data. Do not transmit session state or source to third parties.

## 8. Relationships and evidence

- Resolve dependencies from actual source: method calls, type references, imports, data access, SQL foreign keys, template/controller references, tests and configuration. Distinguish directed semantic relationships when they are known; do not invent direction for heuristic matches.
- Prefer AST/symbol analysis with qualified signatures, not bare name matching across unrelated classes. Record evidence and uncertainty. Label fallback links as inferred static references, not verified runtime calls. Do not claim a full call graph from a token scan.
- Render dotted connection lines with arrowheads only for source-supported direction: outgoing, incoming or both; leave ambiguous references arrowless. Grey future nodes/links remain previews. The static reference inference is not a runtime trace.
- Map incoming and outgoing direct relationships. Avoid unbounded transitive noise. Future links mean later in the learning order, not necessarily dependencies that did not exist historically.
- Execution walkthroughs are optional context. If provided, keep them separate from replay and clearly distinguish possible static paths from runtime traces.

## 9. Implementation and delivery

- Treat these rules as acceptance requirements, not merely a visual inspiration. Keep project-specific data separate from reusable UI code and parser modules. Do not hardcode Spring PetClinic paths, domains, sequence numbers or counts for a new project.
- Prefer a self-contained web application with reproducible source extraction, deterministic data generation and no unnecessary network dependency. A static host such as GitHub Pages is sufficient for authorized public sources. Use a versioned script/data manifest or cache busting so HTML and JS from different releases cannot conflict.
- For the reference implementation, index.html is the current interface, code-ide.js is the current application, and ide-source-*.js holds the pinned source snapshot. The previous map has been removed from the application and repository working tree; it remains recoverable in Git history. spring-petclinic-coordinates.md documents the earlier mixed-inventory model; do NOT copy that model into the code-block map. Other older JS files are legacy support, not part of the current interface.
- The current PetClinic version uses a rule-based parser, inferred reference links, reconstructed replay, and a partial source inventory (81 files, 641 blocks after SQL seed grouping, and 722 replay events, originally 761 blocks). These are reference limitations, not target counts or guarantees. Improve extraction/coverage for the new project rather than pretending these limitations are solved.
- Commit changes to the intended output repository. Do not overwrite the user's source project or publish private source without permission. Verify the deployment for the actual committed revision if possible. Report the live link, coverage, tests and any remaining limitations; do not describe a mocked interface test as a real-browser visual verification.

## 10. Required acceptance tests before delivery

Run automated checks and, where available, real browser tests with screenshots at normal and narrow viewport widths. Simulated DOM tests are useful but not a substitute for actual browser visual QA.

| Test | Required result |
| --- | --- |
| Source integrity | Each ID unique; all paths/ranges valid; exact excerpt matches source; no overlapping blocks in the active layer. |
| Replay bounds | At 0 no built points/files; at N exactly N events (file creations plus blocks); Previous reverses one event; final step includes all indexed blocks and files. |
| File growth | Creation introduces its file/folders without a block; next introduces the first block; subsequent same-file blocks do not add rows; rewinding removes only future files; previews do not increment counts. |
| Stable layout | Earlier point positions do not shift when a new point appears; same-file stepping preserves explorer DOM identity, scroll, folder expansion and row geometry. |
| Layer classification | Files with different responsibilities in the same domain retain the same node color; file rings and labels reflect technical roles, with unknown fallback. No added coordinates or replay steps. |
| Three-way sync | Click a point -> correct file/tab/range; click a line/file/tab -> correct point and scope. Switch across domains and check all views. |
| Label | Only a compact black one-line type/comment label next to the selected point, moving with the camera; no detached comment panel. |
| Scope toggle | One click isolates the selected domain; another returns to all domains. Label reflects current scope, selected block stays synchronized, and replay step is unchanged. |
| Ring style | Every file/domain outer circle is solid; only relationship strokes are dashed. |
| Connections mode | Toggle pins origin; only direct links are visible; previous/next/origin update editor and explorer without changing replay or pin; OFF restores normal view; browser history restores mode. Arrowheads require recorded directional evidence. |
| Trace | Single click no lines; double click direct links including future grey nodes; clear removes trace; preview leaves current step unchanged. |
| Canvas | Unbounded pan; zoom anchored to cursor; rotation; reset; selected point remains selectable; resize doesn't desynchronize. |
| Editor | Clear syntax highlighting for all supported file types; multiline comments terminate correctly; selected text remains bright with subtle overlay; exact copy. |
| Explorer boundaries | Toggle ON/OFF preserves file row identity, order, folder expansion, replay count and filename color; outline color matches domain palette; empty runs hidden. |
| Explorer | Active row and filename revealed; future preview marked; no shaking through repeated steps; search and collapse work; resize and hide work. |
| Browser history | Back/Forward restore both state and camera; no duplicate history entries on pan; refresh resumes; explicit restart resets; invalid saved IDs handled. |
| Release | No console errors, missing assets or stale script version; deployed revision verified if accessible. |

## 11. Handoff prompt for another AI

"Read AGENTS.md in the Coordinates-of-Project repository and use it as the product specification. Build a Code Coordinate IDE for TARGET_REPOSITORY at TARGET_REVISION in OUTPUT_REPOSITORY. Inspect the target source and history as needed; generate project-specific code blocks, domains, relationships, comments and a clearly labeled development replay. Reuse the reference UI where appropriate, but do not copy PetClinic data or hardcode its assumptions. Implement all synchronization, progressive file tree, navigation and visual rules. Run the acceptance tests, report coverage and limitations, and provide the working deployment link. Do not modify the target project's source or publish private code without permission."
