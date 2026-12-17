# Day 05 — Batch 3 handoff (Deterministic Matching and Evidence-Grounded Scoring)

**Status:** Batch 3 implemented and offline verified; live extraction and rubric Pending (no authorized OpenAI key configured). Batch 4 not started. No completed-project catalog entry, IDE replay, deployment, hiring decision or ranking.

Starting commit: [32c4f658825523ee7d0e0740092dd58a78ced10f](https://github.com/sabareeshrao/Coordinates-of-Project/commit/32c4f658825523ee7d0e0740092dd58a78ced10f). Read repository AGENTS.md (unchanged blob a3f2eb969d30289ec08f05b50c1aef59f067cc67), Batch 1–2 handoffs and code; verified prior 80 tests, six original Git blobs and 32 fixture hashes before changes. No unrelated project, baseline, synthetic corpus/manifest, lock or catalog modifications.

| Task | Result |
|---|---|
| 17. Canonical skill map | Complete: explicit, collision-checked aliases; Unicode/case/punctuation preserving distinct technical skills; 51 messy/unrelated string controls. |
| 18. Skill matching | Complete: exact, approved alias, RapidFuzz ratio ≥90, minimum length five, ≥5 point runner-up margin. Exact/alias only earns support; fuzzy remains suggestion; distinct known canonical skills cannot fuzzy-match. Confidence denotes lexical similarity or equivalence, not probability. |
| 19. Experience | Complete: half-open interval union of inclusive dates, duplicate/adjacent/overlap, gaps, fixed as-of, partial month/year core/envelope bounds, missing endpoints, separate documented relevant role windows; manually computed examples and parsed overlapping fixtures tested. Role windows do not establish actual continuous skill tenure. |
| 20. Coverage and minimum | Complete: normalized observed support S/N, separate definitive fraction, optional coverage, duplicate controls, empty/null cases, minimum role-window comparison separate. No unsupported dates or zero substituted. |
| 21. Typed rubric | Complete offline: one typed Instructor rubric proposal per recognized stable criterion, untrusted JSON data, no arithmetic or personal/protected/personality criteria. Actual SDK with mocked HTTP exercised. Live provider Pending. |
| 22. Evidence verification | Complete for fixture grammar: exact canonical view substring and offsets, candidate/view and criterion identity, positive relevant SKILLS token/line or grounded affirmative role bullet, reject unsupported/ambiguous/altered/fabricated/blank/wrong source. Rejected raw quotes discarded, unknown credit. |
| 23. Formula | Complete: 60% deterministic required coverage and 40% verified required rubric, met=1/partial=0.5; no/unknown=null. Unknown/empty required or incomplete extraction → no scalar, no hidden zero/reweighting. Nice-to-have and experience separate. Initial weighting illustrative, not calibrated. |
| 24. Scorecard | Complete: independent source/contract checks, all matches, experience bounds, components, strengths, gaps/unknowns, verified evidence/offsets, safe warnings, limitations and optional token fields. No auto accept/reject or suitability prediction. |
| 25. End-to-end verification | Complete offline: actual local R001/R008/R005 and JD parsing, scripted typed extraction/rubric, verified partial credit, withheld on unknown requirements, overlaps, untrusted document text, wrong evidence, omitted inventories, provider error, private/tampered input. Live integration Pending. |

## Changed files

- project/skills_map.yaml, skill_matching.py: versioned canonical map, conservative fuzzy suggestions and coverage calculations.
- project/experience.py: deterministic interval union, date precision bounds, relevant role-window selection and minimum comparison.
- project/rubric.py: typed model proposal, provider boundary, exact/relevant evidence validation and per-requirement reconciliation.
- project/scorecard.py: assembly, independent grounding/inventory checks, warning/uncertainty statuses, formula, and score withholding.
- project/schemas.py: enriched match, experience, coverage, rubric and scorecard contracts, cross-field reconciliation.
- project/extraction.py: share existing single-call Instructor transport for the rubric; extraction retains own fixture verification and retry bound. grounding.py: clarified module description.
- project/batch3_probe.py, evals/batch3_scorecards.json: reproducible synthetic examples from real parsers and scripted services; explicit authorized live option does not write tracked outputs.
- project/tests/test_batch3.py: 108 new offline tests.
- project/docs/scoring.md, docs/contracts.md, README.md, results.md: formula, evidence policy, limitations, run commands and actual results.
- This handoff; Batch 1–2 handoffs remain historical records.

## Actual verification

Python 3.12.16; uv 0.13.15, unchanged lock. From project/:

    uv lock --check --offline: exit 0, Resolved 76 packages
    uv run --locked python verify_baseline.py: 6 original Git blobs verified
    uv run --locked python generate_fixtures.py --check: 32 synthetic fixtures generated and hashed
    uv run --locked python batch2_probe.py --check: 32 local fixtures; 26 approved; 6 flagged; 5 scripted scenarios
    uv run --locked pytest -q tests/test_batch3.py: 108 passed in 2.37s
    uv run --locked pytest -q: 188 passed in 11.74s (80 prior + 108 new)
    uv run --locked python batch3_probe.py --check: 2 scripted scorecards: required_verified_partial=93.33333333333333, unknown_required_withheld=None; 0 live calls
    uv run --locked python batch3_probe.py --live: exit 2; pending, provider_auth, provider_calls=0 (OPENAI_API_KEY absent)
    git diff --check: exit 0

Score calculation: score = 100 × (0.60 × definitive must-have coverage + 0.40 × average verified required credit). Scripted R001/JD001 has 3/3 required observed, three verified required rubric rows (2 met, 1 partial), 93.3333…; optional 1/2 observed. Relevant role window bound 1677–1736 days, not continuous tenure. R001/JD002 observed 1/2; uncertainty leaves score null. See [sample sanitized scorecards](project/evals/batch3_scorecards.json) and [policy](project/docs/scoring.md). Actual Instructor/OpenAI packages tested offline with MockTransport, one request in rubric test, scripted 81/12 token counts. There are zero live calls, actual token/cost/latency/accuracy/fairness measurements unavailable. No original baseline performance claimed.

## Safety and limitations

The real provider is restricted to independently verified shipped synthetic hashes/views, never arbitrary/private resumes or caller-created registries. Existing best-effort local redaction is not certified anonymization. Skill dictionary and positive assertion grammar are deliberately limited to explicit recognized technical skills in synthetic source structures; new terms, ambiguous phrases, role-only unlisted skills or complex requirements are unknown. Verified quotes establish an explicit source assertion, not factual proficiency. Model met/partial distinction is qualitative, not independently calibrated. Unknown required criteria withhold the combined numeric score; the observed coverage share remains visible and is not interpreted as absence. Dates are bounds, not guessed days. Selected relevant-role windows measure role periods with affirmative tool-use evidence, not confirmed duration of tool usage. No employment prediction, automated decision, ranking, or broader validation claim.

## Next batch prerequisites

Read this handoff and docs/scoring.md before starting the next user-provided prompt. Preserve contracts, canonical view and privacy gate; expose unknowns and exact evidence; never convert missing/flagged inputs into confident scores. Keep synthetic scripted sample results separate from actual model evaluations; live-provider evidence remains Pending until authorized key and explicit opt-in. Further evaluation/application/IDE work is not part of Batch 3. Keep the catalog unchanged until the full project meets AGENTS.md acceptance.
