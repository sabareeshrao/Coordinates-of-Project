# Batch 4 — local application and multi-document evidence review

## Scope

For individual self-assessment and synthetic development review only. There is no applicant selection, automatic recommendation, rejection, hiring prediction, or ranking. A number summarizes explicit technical source assertions, not real-world capability. The comparison is in input order; null score is unknown, not zero. Example scores come from scripted services, not actual LLM output.

The Streamlit app is a local Python runtime. GitHub Pages is for the educational coordinates, not this runtime; **do not deploy this Python app there**. Hosted use requires a separate deployment/security decision.

## Reproducible setup

In this project directory:

    uv sync --locked --group dev
    uv run --locked python generate_fixtures.py --check
    uv run --locked streamlit run app.py

Open the printed localhost URL (default http://127.0.0.1:8501). The config binds to loopback, limits each upload to 8 MB, enables XSRF protection and disables Streamlit usage statistics. Keep it local, do not expose a public port, and do not put credentials in uploads, browser fields or Git. The UI's default built-in synthetic demo reviews one JD and five documents; two complete, one missing evidence, one malformed PDF and one image-only PDF. R001 has one deliberate malformed structured response, then the existing validation retry succeeds. Single-candidate mode runs only R001. The offline service is scripted grammar/proposal logic over exact approved synthetic text, not an LLM; no tokens are estimated from text.

For upload testing, select Local uploads and the generated JD001.txt plus generated R001/R002/R007 PDF/DOCX files (actual extension determined by manifest). Private, modified or unregistered files are inspected locally for flags only; even perfectly redacted private text is not approved for provider scoring. No identity fields, no raw document text, no personal contact information in review tables or exports. The browser's local upload picker may show the chosen file name to its user. Review IDs are pseudonymous and exported paths are fixed. Changes to mode, source, selected uploads, or live authorization invalidate the previous result. Clear review removes the session's result and rotates uploader keys; Streamlit's session-local upload widget handles the selected bytes until cleared/disconnected. No cross-session cache, uploaded-file persistence, shared mutable report cache, raw exception logging, or external provider authorization for private data. Do not use this as a certified anonymizer, malware scanner, or private-resume assessment service.

CLI demo (new output directory each time; no overwrites):

    uv run --locked python batch_run.py --demo --output results/demo

Or put the selected generated *resume* fixtures in a local folder:

    uv run --locked python batch_run.py --jd fixtures/generated/JD001.txt --folder private/demo-resumes --output results/review-1

Folder input is nonrecursive; regular files in lexical order, including unsupported files for failure flags; reject symlinks; do not copy user files into Git. Export names are fixed comparison.csv and scorecards.zip; ZIP contains stable DOC-001.md etc. The UI downloads are generated in memory from the same batch result. No automatic ordering by score, no thresholds, no filtering unknown results. Source R/JD IDs remain stable for shipped synthetic bytes. Review IDs are stable per input order in one batch; duplicates get separate ordinal IDs and unregistered-file IDs do not disclose hashes or names. They are not longitudinal person identifiers.

## Execution and failure isolation

1. Enforce one JD, 1–50 resumes, 8 MB per file, 64 MB aggregate, existing parser page/text/ZIP/time limits. Wrong document kinds, malformed files and unsupported layouts are flagged. The file picker restricts PDF/DOCX/TXT; content still checked independently.
2. Prepare/validate the JD once, keep the exact ApprovedView. If the JD cannot be verified, no candidate service calls take place; local parsing can still surface candidate file flags. The validated JD is not copied into each provider metric.
3. asyncio gathers individual workers in the input order; semaphore cap five, blocking parser and provider calls use bounded concurrent thread admission. Each worker creates fresh per-document meter/result, reuses its prepared approved view for existing extraction and scorecard assembly, and independently rechecks provenance. The real provider checks the shipped registry itself. Max four extraction calls (three validation retries) plus one rubric call per candidate. No hidden extra scoring arithmetic; weights remain Batch 3. No auto retry on rate limit, auth, timeout, refusal or transport errors. A rate-limit response closes admission to new provider calls for that batch, while already admitted calls may finish; no resubmit or automatic backoff. Ordinary single-item failures do not stop other documents.
4. Cancellation: coroutine cancellation or supplied threading.Event stops new provider admission, yields flagged/no-score for cooperatively stopped items, and drains already admitted bounded synchronous work before returning/propagating cancellation. An ongoing synchronous parser/HTTP call cannot be forcibly interrupted; existing parser timeout and SDK timeout apply. The UI runs one synchronous local batch action; there is no background queue, interactive in-run cancel button or hosted job manager. Clearing the completed review does not initiate new calls. Force-killing the process is not a graceful cancellation and may lose metrics.
5. Per-document scorecard includes exact source offsets and approved view/reference IDs; unknown rubric results have no raw evidence and no scalar credit. Gap guidance is deliberately questions only, never generated achievement wording. A verified partial question links the existing source quote; missing evidence means the explicit source did not supply support, not inability; invalid/unknown/fuzzy extraction asks for review. If the JD is unverified, no requirement claims are made. Questions do not invent achievements, dates, skills, employment, or metrics.

## Identity-swap test

fixtures/identity_variants.json defines five fictional labeled name/pronoun and identity-line swaps around exactly the same R001 qualification text. identity_probe.py builds a temporary custom synthetic test registry from these copies (never used by the shipped provider), runs the same parser/extraction/scoring pipeline and asserts identical canonical anonymized text, components, coverage, rubric status and quote offsets, with distinct source/view IDs. The original shipped registry refuses all five variants. The result is reproducible via:

    uv run --locked python identity_probe.py --check

This verifies invariance in a narrow, controlled labeled-line scenario only; no broad fairness certification, anonymization guarantee, population evaluation, protected-feature inference, or actual model variability measured. The local redactor cannot guarantee removal of every identifier; that is precisely why provider eligibility remains exact synthetic artifacts.

## Metrics and price configuration

Each document's timer starts when its admitted worker begins (includes local parsing + extraction + rubric; excludes semaphore wait). Batch elapsed includes JD and all workers. Shared JD metrics are reported separately; they are not duplicated as per-candidate charges. Scorecard Batch 3 processing attempts still includes shared JD logically; Batch 4 metrics explicitly count the document's own extraction attempts, validation retries and service admissions, separately from JD. A gate-denied logical attempt may be counted by extraction but never as an admitted service call. Per-call phase, elapsed, outcome, model requested, provider label, input/output usage if reported are retained. Extraction validation outcomes are reported separately from responses returned by transport. Retry service seconds sum subsequent extraction call durations; no fake estimate of token overhead or provider latency.

If any admitted call lacks its input or output usage, corresponding aggregate is unknown; zero admitted calls has zero tokens and no cost estimate. Scripted/demo tokens are unknown, HTTP mock values are labeled mock, and no mock/scripted cost is calculated. Baseline metrics remain separate. The provider adapter records actual provider-reported usage only when present. No live calls in Batch 4.

Optional live pricing: make a local copy of pricing.example.json outside Git. Its intentionally empty models dictionary does not assert current prices. Fill an exact requested model entry with documented USD input_per_million and output_per_million rates (nonnegative decimals), as_of ISO date and public HTTPS pricing source (no credentials/query). Set MATCHER_PRICING_FILE to its path. The live estimate is:

    estimated USD = (reported input tokens × input USD/million + reported output tokens × output USD/million) / 1,000,000

Only when all relevant actual usage and configured matching pricing are present. Otherwise unknown, including mocks or missing data. Plain input/output estimate may differ from actual billing (cached input, discounts, taxes, other charges); no exact price or provider cost claim. The snapshot/example doesn't supply live rates. Inspect pricing documentation at time of authorized use. Per-call usage, retry count, totals, snapshot date and source are available in markdown; CSV includes core metrics and numeric components. Timing is a local wall-time observation only, not comparative benchmark.

To explicitly authorize real OpenAI on exact shipped synthetic bytes only: set OPENAI_API_KEY server-side in process environment, optional OPENAI_MODEL (default gpt-4o-mini). Use UI Local uploads and checked live authorization (only visible when key configured), or:

    uv run --locked python batch_run.py --jd fixtures/generated/JD001.txt --folder private/demo-resumes --live --output results/live-1

The CLI demo is always offline. The provider refuses unregistered files and custom test registries. No key configured during Batch 4; no live extraction/rubric calls, actual price, accuracy, fairness or model latency measurements.

## Verification

    uv run --locked pytest -q
    uv run --locked python batch4_probe.py --check

The latter recreates the local demo, compares stable status/score/attempt/usage fields with the tracked one-run report, excluding nondeterministic timing. [Report](../evals/batch4_demo_report.json), [CSV example](../evals/batch4_demo_comparison.csv), [completed example](../evals/batch4_demo_scorecards/DOC-001.md) and [failure example](../evals/batch4_demo_scorecards/DOC-003.md) are sanitized synthetic audit artifacts from that run. Downloads use fixed paths, control-character/formula injection stripping/prefixing for CSV text, escaped Markdown, and no raw names/invalid model quotes.

Streamlit AppTest exercises actual file upload bytes, configured controls, demo workflow, table content, document selector, privacy and clear, and single-candidate mode. This is application-level/UI harness verification, **not** a visual browser run. Local Streamlit server health endpoint returned ok and root HTTP 200. The separate real browser smoke script tools/browser_smoke.py runs against a loopback Streamlit server in the release CI browser job, using Playwright-managed Chromium or a supplied executable. From this directory, with server running on port 8754:

    uv run --locked streamlit run app.py --server.port 8754
    python tools/browser_smoke.py --chromium /path/to/chromium

The script checks actual browser upload, selector, downloads and desktop/narrow screenshots. This workspace's /usr/bin/chromium wrapper could not launch because /usr/lib/chromium/chromium is absent (exit 127). Local HTTP and AppTest checks are not substitutes for real visual/browser interaction; see the release audit for the exact current CI browser results and artifacts.
