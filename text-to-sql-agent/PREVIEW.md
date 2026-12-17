# Day 04 interim Code Coordinate IDE — Batch 3

This is an explicitly provisional source replay of the enhanced application through Batch 3 at commit `a5a0798dcdfb708b260764d72e96a961816aebee`, published at the user's request before the final audit. It reuses the existing Day 03 coordinate-map interface; all project data are generated from the pinned Day 04 application, not copied from Day 03. It does not execute a live SQL agent.

- 28 indexed files, 346 coordinates, 374 file/block replay steps, and 16 preliminary functional domains.
- 638 conservative AST-derived static references, 307 explicit structural/data prerequisites, zero mapped ordering violations. These are not a runtime call graph. Full semantic review, coverage expansion and missed references remain Batch 6 tasks.
- Excludes unchanged upstream baseline, generated dependency lock and evaluation outputs, license and descriptive documentation. See coverage.html for the exact inventory.
- Snapshot byte hashes were checked against repository tree blob IDs; `node verify-preview.cjs project` passed range, byte, dependency and forward/reverse replay checks. The local Chromium wrapper could not launch because its executable was absent; final browser and release acceptance are pending. `browser-smoke-preview.cjs` is supplied for a usable Chromium/Playwright installation.
- Regenerate from the pinned project directory using `python3 generate-preview.py project a5a0798dcdfb708b260764d72e96a961816aebee .` (run on that revision, not on a changing main source checkout). Verify generated data with the same pinned project bytes.
- Preview localStorage keys are isolated from other projects. Final Batch 6 must review classifications, source descriptions, relationship resolution and saved progress migration. Batch 7 must independently verify final deployment. No API/UI, evaluation implementation, application source, other projects or completed-project catalog changed here.

