# Day 04 — Code Coordinate IDE V7

**[Launch the versioned educational IDE](https://sabareeshrao.github.io/Coordinates-of-Project/text-to-sql-agent/?v=7).** This is a static replay of actual enhanced application code, not a live SQL agent, model output or original authoring chronology. Run the real local API/Streamlit application via [project/README.md](project/README.md).

The release pin is `61486f4b27fe6aa173e632fc2f4d6eb421867d2f`. 73 tracked application files, 48 indexed, 25 justified exclusions, zero unreadable. 544 coordinates, 48 file creation events, 592 replay steps, 24 populated domains, 19 mixed-domain files. All 5,196 physical lines (4,393 nonblank) covered within the indexed source. 1,238 directed evidence pairs and 1,302 separate prerequisites; zero mapped order violations or combined cycles; 25 unresolved external/dynamic references disclosed.

[Coverage](coverage.html) · [Full dependency audit](coverage.md) · [History audit](history-audit.md) · [Implementation/release acceptance](implementation-audit.md) · [Runtime results](project/results.md).

Legacy migration: 2,130 exact prefixes across four actual old releases. Ungrouped and grouped Batch 6 progress maps without additionally revealed events; the Batch 3/4 preview migration can reveal up to 301 additional events. See history and dependency audits for exact mappings.

## Reproduce release verification

From `text-to-sql-agent/` in a full Git clone of the release, with Python 3.12 and Node 22:

```sh
python release-audit.py project --git
python generate-data.py project /tmp/coordinate-rebuilt
for f in source-01.js project-data.js dependency-audit.json coverage.md coverage.html; do
  cmp "$f" "/tmp/coordinate-rebuilt/$f"
done
node verify.cjs project
python build-legacy-index.py .. /tmp/legacy-preview-index.json
cmp legacy-preview-index.json /tmp/legacy-preview-index.json
npm install --no-save --no-package-lock playwright-core@1.62.1
npx playwright-core install chromium
node browser-smoke.cjs
```

CI installs the locked Python application dependencies and the separate original baseline dependencies, verifies the pinned official database, executes the test suite and the scripted benchmark/security and baseline smoke, verifies actual Git checkout provenance, runs real Chromium IDE and Streamlit smoke tests, and uploads screenshot/evaluation artifacts. See the [release workflow](https://github.com/sabareeshrao/Coordinates-of-Project/actions/workflows/text-to-sql-agent-ide.yml). The CI demo uses a loopback-only test fixture and never calls a provider. Local Chromium launcher was missing its executable; cloud CI browser assertions are independent of the local offline verifier. No public API/Streamlit launch, secrets, live benchmark or production readiness claim.
