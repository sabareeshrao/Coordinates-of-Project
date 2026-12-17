# Resume ↔ Job Description Matcher — Day 05 V2 — verified release

Static, source-only Code Coordinate IDE. The actual application stays in project/; this page does not upload or execute resumes, run Python or contact the model. [Open IDE](index.html) · [Coverage](coverage.html) · [Actual Git history](history.html) · [Final handoff](BATCH-07-HANDOFF.md).

Pinned enhanced application: 93bb2051a8179c88b2d9225b48d53bf87d6bafc5. 805 source coordinates + 86 empty file events = 891 steps in 23 educational domains. Exact source is loaded from versioned local JS parts, never a mutable branch. The learning replay is reconstructed; links are direct source references and not runtime traces. Saved V1 progress migrates via migration-audit.json (888 prefixes; maximum six extra events).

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

The test starts its own loopback server; screenshots are ignored in qa/. Alternatively set CHROMIUM_PATH to a genuine executable. No provider key needed. Local launch failed because the Chromium wrapper's executable was missing. Subsequently [GitHub Actions run 49995525048](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49995525048) passed both replay and real Chromium browser checks on the exact IDE commit 24e9bf01626293d4e87039ab693974eacea878a8. On V1, all 802 clipboard checks passed, and both [viewport screenshots](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49995525048/artifacts/17089272291) were downloaded and reviewed. The narrow editor is tight with all panes open; hide/resize the explorer when needed. V2 [real Chromium run 49996916549](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49996916549) passed the full IDE suite (805 clipboard checks, 86 empty creations, 891 events, 23 domain scopes) on commit 4e397db1db2cb764347f71ebe8799d660828a437. [V2 screenshots](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49996916549/artifacts/17089980193) were retrieved and inspected. The live [versioned Pages IDE](https://sabareeshrao.github.io/Coordinates-of-Project/resume-jd-matcher/?v=v2-93bb2051a817) showed V2, all 22 versioned scripts, exact pin in Coverage, empty initial/creation steps, first source, forward/back/refresh and step 891 with 805/86 built. No console errors observed. The Pages browser clipboard read was not verified through the connected browser; all 805 exact copies passed separately in Chromium CI. GitHub Pages serves only the static source/replay, not the app.

Separate application demo: follow [project/README.md](project/README.md) and [safe local application instructions](project/docs/application.md). The recorded scripted and real-model-Pending measurements remain in [project/results.md](project/results.md); no runtime execution is simulated as actual provider activity.

The independent release Streamlit browser acceptance is outside the application pin: with the pinned local server running at port 8754, run `python streamlit-browser-acceptance.py` from this directory with Playwright installed. It exercises the actual comparison table row checkbox rather than relying on the historical pinned helper’s dropdown option-role assumption without rewriting the source snapshot. [Final successful CI](https://github.com/sabareeshrao/Coordinates-of-Project/actions/runs/49999055531) passed all three jobs at 0cb89524b3bda621abb433e94f80cd77dc82998c; actual Streamlit screenshots: [desktop](release-evidence/streamlit-desktop.png), [narrow](release-evidence/streamlit-narrow.png), [failed row selected](release-evidence/streamlit-failure-selection.png). Actual IDE screenshots: [desktop](release-evidence/ide-desktop.png), [narrow](release-evidence/ide-narrow.png).
