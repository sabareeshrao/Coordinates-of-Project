# Resume ↔ Job Description Matcher — Day 05 V1 (Batch 6 QA candidate)

Static, source-only Code Coordinate IDE. The actual application stays in project/; this page does not upload or execute resumes, run Python or contact the model. [Open IDE](index.html) · [Coverage](coverage.html) · [Actual Git history](history.html) · [Batch 6 handoff](BATCH-06-HANDOFF.md).

Pinned enhanced application: 2e2845e5e8ee7a1501c55d9598a6f1d63e478e0a. 802 source coordinates + 85 empty file events = 887 steps in 23 educational domains. Exact source is loaded from versioned local JS parts, never a mutable branch. The learning replay is reconstructed; links are direct source references and not runtime traces. No previous Day 05 replay exists.

## Reproduce from the repository checkout

Requires Python 3.12 or compatible standard-library Python, Node and Git with the pinned history (fetch depth 0 in CI). From resume-jd-matcher/:

    python generate-data.py
    python verify-ast.py
    node verify.cjs project
    python -m http.server 8091 --bind 127.0.0.1

Open http://127.0.0.1:8091/ locally. For a byte-for-byte comparison, generate into a new temporary directory and compare files listed by assets.json plus coverage.md/html, dependency-audit.json, pinned-inventory.json, authored-history.json and history.html. HTML and code-ide.js are the reused current interface, not generator outputs. The application source and excluded upstream archive never change during generation.

For real browser QA from this directory, install Playwright Chromium:

    npm install --no-save --no-package-lock playwright-core@1.62.1
    npx playwright-core install --with-deps chromium
    node browser-smoke.cjs

The test starts its own loopback server; screenshots are ignored in qa/. Alternatively set CHROMIUM_PATH to a genuine executable. No provider key needed. Local launch failed because the Chromium wrapper's executable was missing. Subsequently [GitHub Actions run 49995525048](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49995525048) passed both replay and real Chromium browser checks on the exact IDE commit 24e9bf01626293d4e87039ab693974eacea878a8. All 802 clipboard checks passed, and both [viewport screenshots](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49995525048/artifacts/17089272291) were downloaded and reviewed. The narrow editor is tight with all panes open; hide/resize the explorer when needed. CI verifies the source-only candidate without publishing a release. Batch 7 must verify the deployed revision before catalog entry.

Separate application demo: follow [project/README.md](project/README.md) and [safe local application instructions](project/docs/application.md). The recorded scripted and real-model-Pending measurements remain in [project/results.md](project/results.md); no runtime execution is simulated as actual provider activity.
