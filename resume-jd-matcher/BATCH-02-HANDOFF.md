# Day 05 — Batch 2 handoff (Document Extraction, Validation and Retries)

**Status:** Batch 2 implementation and offline verification complete. Live extraction remains Pending (no authorized OpenAI API key configured). Batch 3 not started. No completed-project catalog entry, IDE or deployment.

Starting commit: [be9030dc0a168f8d70fa2aa4af302f8c5163fc76](https://github.com/sabareeshrao/Coordinates-of-Project/commit/be9030dc0a168f8d70fa2aa4af302f8c5163fc76). Verified current AGENTS.md (unchanged blob a3f2eb969d30289ec08f05b50c1aef59f067cc67), Batch 1 handoff, actual contracts/configuration, pinned corpus and original baseline. Batch 1 locked dependency check, corpus regeneration, 6/6 baseline hashes and 23/23 pre-existing tests passed before changes. No source archive, previous projects, catalog, dependency lock or synthetic corpus modified.

| Task | Result |
|---|---|
| 9. Bounded PDF/DOCX and TXT | Complete: byte/suffix/magic checks, PDF page cap, encrypted/corrupt rejection, ZIP expansion and macro/active-content rejection; process isolation, timeout, text cap, no uploaded temp file or external fetch. DOCX paragraph/table reading order tested. |
| 10. Normalization/flags | Complete: whitespace/bullets and explicit review/failure statuses. Three two-column, one image-only PDF and two sparse documents flagged, 26 other fixtures ready. No OCR; documented heuristic and unsupported layout limitations. |
| 11. Local privacy separation | Complete for synthetic-only provider boundary: detected local contacts/identity/pronouns/education years redacted, work dates preserved; no raw source/contact returned in attempt logs. Arbitrary/private upload remains locally review-required, even if redaction seems successful; no private-provider approval route. Fixture matching and independent adapter verification prevent tampering. |
| 12. Field validation | Complete: partial-date parsing, unknown and ongoing marker handling, no invented date precision, 16 valid representative formats, trimmed/cleaned/deduped source skills. No alias/fuzzy normalization yet. |
| 13. Cross-field validation | Complete: calendar/future and shared-precision order, coherent end status, nonempty identifiable role, duplicate/conflicting requirements; missing/ambiguous/overlap cases tested. Overlaps not merged until Batch 3. |
| 14. Typed extraction | Complete: Instructor 1.18.0 and OpenAI 2.54.0 Mode.TOOLS, typed Candidate/JobSpec, isolated JSON document data, independent strict validation and source support for registered fixture grammar. Real installed SDK tested with offline MockTransport. Live credentials absent. |
| 15. Bounded retry | Complete: SDK retries zero, Instructor max_retries=0 (one call), outer hard bound four calls, sanitized allowlisted repair feedback. Provider failure/refusal/rate-limit/privacy/unsupported document terminal; no guessed fallback. Actual SDK HTTP mock confirms two-call recovery and four-call exhaustion. |
| 16. End-to-end flow | Complete under synthetic scope: local parse → flags or verified anonymized view → typed provider candidate → schema/source check → sanitized retry/terminal. Five scripted scenarios, attempt and retry counts recorded. Token usage stored if present; fake HTTP token counts labeled, no actual provider metrics. |

## Changed files

- `project/documents.py`, `document_worker.py`: real local input parsing, normalized text, bounded parser subprocess and flags.
- `project/privacy.py`: local redaction/contact separation, exact-corpus/hash approval, private/tampered-file fail-closed path.
- `project/dates.py`, `schemas.py`: date parsing, date/role/requirement cross-field checks, skill trimming/deduplication, contact-safe repr; prior scorecard contracts retained.
- `project/grounding.py`: conservative synthetic source-backed candidate/JD fields, dates and categories; stable source-derived requirement IDs.
- `project/extraction.py`, `extract_run.py`: Instructor adapter, one-request-per-attempt, sanitized retry loop and opt-in synthetic CLI.
- `project/batch2_probe.py`, `evals/batch2_validation_report.json`: reproducible local outcomes and scripted provider audit with no raw output.
- `project/tests/test_batch2.py`: 57 added tests including parameterized date/input cases, real parsers, synthetic injection, privacy, protocol and real SDK mock HTTP requests.
- `project/README.md`, `docs/contracts.md`, `docs/extraction.md`, `results.md`: documented limitations, API references and measured evidence. `.gitignore` ignores venv symlinks as well as directories.
- This handoff. Previous Batch 1 handoff is preserved as historical evidence.

## Actual verification

Python 3.12.16, uv 0.13.15; current 76-package lock unchanged, verified. From project/:

    uv lock --check --offline: exit 0
    uv run --locked python verify_baseline.py: 6 original Git blobs verified
    uv run --locked python generate_fixtures.py --check: 32 synthetic fixtures generated and hashed
    uv run --locked python batch2_probe.py --check: 32 local; 26 approved; 6 flagged; 5 scripted scenarios
    uv run --locked pytest -q: 80 passed (23 Batch 1 + 57 Batch 2)
    uv run --locked python extract_run.py R001: ready; 0 provider calls
    uv run --locked python extract_run.py R001 --live: exit 2; provider_auth; 0 calls; OPENAI_API_KEY absent

Local report: 30 resumes + 2 JDs, 26 ready + 6 review, no failed authored fixtures. Scripted correction succeeds on second call; typed JD on first; malformed exhaustion exactly four calls; rate-limit case one call; layout flag zero calls. Real Instructor/OpenAI SDK tests use actual httpx.MockTransport, not real provider. Mock tool response token counts (81 input/12 output) are scripted. No evidence of actual live-provider token usage, accuracy, cost, fairness, latency or external deployment. See project/results.md and project/evals/batch2_validation_report.json.

## Safety boundaries and limitations

Private resumes and arbitrary unregistered files are parsed locally where supported, but never authorized for provider requests in this batch. Local redaction is best-effort, not certified anonymity; unusual names, addresses, photos or indirect identifying details may be missed. The exact shipped synthetic manifest and canonical text must agree before an approved view is built, and the actual provider adapter rechecks it. No caller-supplied approval flag can override this. Text extraction is bounded but the parser subprocess is not a complete adversarial security sandbox. Column detection is heuristic; headers/footers/images and unsupported DOCX structures are flagged when detected. There is no OCR. Actual extraction semantic grounding is conservative and tailored to the approved fixture grammar; a valid result is not a completeness guarantee or a hiring determination.

## Next batch prerequisites

Use only successful typed Candidate and JobSpec results and their ApprovedView source IDs from Batch 2. Preserve the fixed as-of 2026-12-16, exact precision, unknown versus ongoing, and explicit required/optional categories. Implement actual canonical aliases/fuzzy safeguards, experience interval merging/calculation, evidence-verified rubric and transparent scorecard computation in Batch 3, not before. Never score failed/flagged extraction or send private contact data. Use the same sanitized view to verify evidence substrings and keep proposed rubric judgments separate from verified credit. Later application work must keep self-assessment/human review scope; do not build automated hiring/rejection decisions. Live provider trials must remain explicitly Pending until authorized credentials are available. Do not add this incomplete project to the completed catalog.
