# Day 04 — Code Coordinate IDE, Batch 6

The two interim previews have been superseded by the Batch 6 dependency-informed learning replay. The enhanced application is pinned at `1e7dbec1f3a87bf7d2c301bc38d4c9bb6e55b363`. This IDE is a static, exact-source learning simulation, **not** a working live SQL agent and not the real authoring chronology. Run the local FastAPI/Streamlit application separately using [project/README.md](project/README.md).

- [Open IDE](index.html) · [Coverage](coverage.html) · [Detailed source and dependency audit](coverage.md) · [History audit](history-audit.md).
- 73 verified tracked application blobs; 48 indexed files, 25 justified exclusions, zero unreadable. 543 coordinates, 48 file creation events, 591 total events, 24 educational domains, 19 mixed-responsibility files.
- 4353/4353 nonblank source lines and all 5149 physical lines covered for included files; 1235 evidence-backed directed pairs, 1300 separate prerequisites, no mapped ordering violations. Actual application tests: 270 passed.
- All 1,538 prefixes from the Batch 3/4 previews and ungrouped Batch 6 release migrated; the 655 Batch 6 prefixes map without unrelated extra events. Maximum additional events across prior previews: 301. The old files are recoverable in their pinned commits; current reproducible scripts replace the provisional generator and verifier.

## Grouped benchmark and attack records

The same 79 original JSONL records now occupy 16 consecutive responsibility-based coordinates: benchmark questions 30 → 4; raw SQL security fixtures 37 → 8; natural-language security fixtures 12 → 4. No source lines or test cases were removed. One step introduces the entire matching group. Saved selections targeting an old record resolve to that entire containing group. Each remaining coordinate and the application source pin stay unchanged; dependency evidence is reconciled at grouped granularity. See [grouping verification](grouping-verification.log).

## Reproduce

From text-to-sql-agent/ with the pinned application directory available:

```sh
python3 generate-data.py project /tmp/coordinate-rebuilt
for f in source-01.js project-data.js dependency-audit.json coverage.md coverage.html; do
  cmp "$f" "/tmp/coordinate-rebuilt/$f"
done
node verify.cjs project
npm install --no-save --no-package-lock playwright-core@1.62.1
npx playwright-core install chromium
node browser-smoke.cjs
```

The generator uses only Python stdlib and checks all pinned tracked blobs. Never pass a changing application checkout without updating the verified pin. `pinned-inventory.json` and `legacy-preview-index.json` contain exact pinned source and historical replay inventory; no provider keys or database binary. Local browser launch was blocked by a missing Chromium binary; real browser assertions and screenshots have not yet been verified at commit time. Dedicated coordinate-QA CI runs only verification and browser smoke, not publishing or provider calls. See [verification.log](verification.log). Batch 7 must independently verify CI/browser and Pages deployment; completed-project catalog is unchanged.

To reproduce the legacy index from a full clone rather than relying on the compact checked-in inventory, run `python3 build-legacy-index.py ../ /tmp/legacy-preview-index.json` from text-to-sql-agent/ and compare with `cmp legacy-preview-index.json /tmp/legacy-preview-index.json`. The script verifies all three original Git blob identities and extracts the actual preview events/ranges. All three historical inventories are reproducible from their original Git data blobs.
