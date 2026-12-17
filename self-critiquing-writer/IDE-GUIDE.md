# Self-Critiquing Technical Writer — Coordinate IDE (Day 06)

The Coordinate IDE teaches the actual enhanced technical writer through a source-only, reconstructed learning sequence. It is **not** a simulator of provider execution, a runtime trace, an editable copy of the Python application or a reconstruction of the exact original authoring chronology.

## Open the local IDE

From the repository root:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/self-critiquing-writer/ . The educational IDE uses local static assets and a versioned manifest, and makes no provider calls. No model/search credentials are needed.

For the **real Python writer**, use the separately documented Batch 7 Streamlit application:

```bash
cd self-critiquing-writer/project
uv sync --locked
uv run --locked streamlit run app.py
```

Open its printed loopback address (usually http://127.0.0.1:8501). The real application defaults to scripted offline fixtures. Live writer requests require the exact reviewed one-shot grant and explicit authorization; live judge/memory evaluation remains a separately controlled operator procedure. Human calibration and live benchmark metrics are Pending.

## Explore the construction sequence

- **Next/Previous**, arrow keys, step number or Restart control construction. Step zero has no introduced source files or coordinates. Every file has one empty creation event immediately before its first code block.
- Canvas circles cluster functional domains and files. Each outlined point is a real source block; color is responsibility, shape is source type, file ring and filename color are technical layer. The Color legend explains all colors, including grey future previews. Auto-expand expands only the active construction domain. Change scope to isolate one domain; pan, zoom at the pointer, Shift-drag to rotate, or Reset view.
- Click a point to open its exact source range. File explorer, tab and source line clicks synchronize selection without moving the replay. Mixed files have one physical row and independent block-level domain assignments. Search, collapse, domain boundaries, splitters and hide-files controls adjust the workspace without altering replay.
- Build stepwise reveals only introduced lines at their original line numbers, preserving exact source order. The full-source toggle is context, not replay advancement. Copy Block (or the inset icon) copies precisely the selected original lines. Copy Built omits future lines/preview blocks; Copy File in full-source mode copies the entire exact pinned file including its final newline.
- Double-click a point for direct source references. Persistent Connections remains usable during normal replay; its numbered list exposes actual neighboring blocks (grey for future) without advancing the replay, and arrowheads indicate reference direction, not execution. File creation has no graph origin. Inspecting a future block does not claim it has been built.
- Back/Forward restore meaningful navigation, and reopening the same revision restores the session. Close all tabs retains construction progress. Display preferences are separate from the replay. This is the first Day 06 IDE; incompatible old/foreign sessions are rejected, not migrated from another project's data.
- Coverage and Git history links open the separate source-range and actual commit evidence. No personal, interview or LinkedIn material is part of this project.

## Pinned source + reproducibility

Source revision: [03298d98150c4eb1f4dd1ce911319819b236a1f8](https://github.com/sabareeshrao/Coordinates-of-Project/commit/03298d98150c4eb1f4dd1ce911319819b236a1f8). Project implementation is unchanged. Source is embedded from immutable Git blobs; the pinned inventory accounts for the entire Day 06 directory plus the actual workflow. Large generated result evidence, resolver lock files, the preserved upstream archive, the empty package marker, and planning/handoff files are explicitly excluded as coordinates but accessible at their exact pinned Git paths. The isolated baseline wrapper and provenance are included. The actual CI workflow retains its repository-relative path in the tree.

```bash
cd self-critiquing-writer
python verify-ast.py
node verify.cjs
python generate-data.py /tmp/day06-ide-rebuilt
# Compare every generated artifact in the fresh directory with its tracked file.
python - <<'PY'
from pathlib import Path
for p in Path('/tmp/day06-ide-rebuilt').iterdir():
    assert p.read_bytes() == Path(p.name).read_bytes(), p.name
PY
# Chromium acceptance, separate from the Python application and dependency lock
npm install --prefix /tmp/day06-ide-browser --no-save --no-package-lock playwright-core@1.62.1
/tmp/day06-ide-browser/node_modules/.bin/playwright-core install --with-deps chromium
NODE_PATH=/tmp/day06-ide-browser/node_modules node browser-smoke.cjs
```

Use a trusted installed Chromium executable by setting `CHROMIUM_PATH` if necessary. Local browser output defaults to ignored `qa/`; CI passes a fresh artifact folder via `IDE_QA_DIR`.

- [Exact range and responsibility coverage](coverage.md) / [browser-readable coverage](coverage.html).
- [Pinned inventory](pinned-inventory.json), [dependency summary](dependency-summary.json) and [full lossless dependency audit](dependency-audit.json.gz). The compressed audit contains each hard prerequisite, cycle exception, unresolved site, external import site, record group, mixed-range assignment, reviewed typed field, artifact relation and workflow target with line evidence.
- [Actual Git metadata](authored-history.json), [history review](history-audit.md), [history view](history.html).
- Source code extraction is Python AST-backed. Browser JavaScript, Markdown, workflow YAML and TOML use reviewed conservative syntactic/start-marker fallbacks; no compiler-complete dynamic reference analysis is claimed. Only direct mapped references are shown.

The final public GitHub Pages publication, catalog update and full release acceptance remain Batch 9. The static IDE can open locally without publishing a hosted Streamlit application.
