# Batch 5 evaluation protocol — synthetic, versioned, reproducible

This is an educational, individual self-assessment workflow. No applicant selection, hiring, ranking, rejection or fairness certification is supported. The provider gate remains exact shipped synthetic fixture bytes plus explicit authorization; never evaluate actual personal resumes with this harness.

## Gold v1

[gold_v1.json](../evals/gold_v1.json) was authored and reviewed by the implementing AI assistant against the original authored corpus, not by independent human annotators. It covers 15 fixed IDs: R001, R002, R003, R004, R005, R007, R008, R009, R010, R013, R019, R020, R025, R027, R030 (9 PDF, 6 DOCX), including overlapping roles, columns, table and image-only/sparse documents. Each structured label has an exact source line and Unicode character offsets (start inclusive, end exclusive), file and corpus SHA-256 provenance. gold_build.py validates labels/offsets against source before use. Known fields: 15 titles, 15 companies, 15 starts, 11 ends including ongoing, 52 skills; 108 total item instances. R027 and R030 have unknown inventories, not confirmed absence. Four end dates are explicitly unknown. Year/month/day precision follows the original source; ongoing differs from unknown and no day is invented. The fixed as-of date is inherited from the application contracts. Image-only authored text is not evidence of recoverable OCR. R009 has authored ground truth but local extraction is review-flagged.

Gold is not generated from model outputs or the production parser. It is a small, intentionally selected synthetic regression set, not blind, independently annotated, statistically representative, calibration or real-world validity evidence.

## Extraction metrics

evaluation.py compares saved outputs by stable benchmark ID. Extra/duplicate IDs are errors, missing IDs remain missing. Within each document, deduplicate exact normalized (case/whitespace) lexical items, not fuzzy aliases; titles/companies evaluated independently, start/end keyed by exact normalized title+company role anchor. No partial date credit, invented role association, or inferred date from summary. Dates match only at actual source precision (YYYY, YYYY-MM, YYYY-MM-DD); a contradictory extra value fails exact-slot accuracy. Known ongoing is a separate marker. Unknown slots are counted as preserved, guessed or unobserved; unknown inventories likewise. An unknown is not a negative claim.

TP = expected and predicted unique item; FP = predicted outside expected plus invalid field values in accepted raw records; FN = expected absent. Failed/flagged unaccepted records contribute no accepted predictions and miss all known items. Invalid raw values are not silently converted to unknown. P = TP/(TP+FP), R = TP/(TP+FN), F1 = 2TP/(2TP+FP+FN); undefined denominators are null. Micro aggregate sums counts across fields/documents. Exact calendar accuracy = exact slots / all known calendar slots; also conditional exact / claimed, plus separate ongoing and unknown counts. Report each field, document, failure ID and status. Duplicate role anchors are rejected by the enhanced pipeline. This gold set has unique role anchors per document; ambiguous repeated identical anchors require new gold policy rather than pretending dates can be associated.

## Actual runs and eligibility

From project/ with locked dependencies and regenerated fixtures:

    uv run --locked python gold_build.py --check
    uv run --locked python benchmark_run.py --check
    uv run --locked python reference_eval.py --check
    uv run --locked python identity_eval.py --check
    uv run --locked python adversarial_eval.py --check
    uv run --locked python workload_eval.py --check
    uv run --locked pytest -q --junitxml=results/batch5-pytest.xml
    uv run --locked python test_summary.py results/batch5-pytest.xml

Checks compare stable values, not run-to-run timer values. Without --check, offline scripts regenerate their reports; preserve versioned gold when changing the corpus. The scripted extraction service is intentionally aligned to the authored corpus; its saved regression metrics test contracts, accounting and parser flags, not model accuracy. Actual saved output references: [outputs](../evals/batch5_scripted_outputs.json), [metrics](../evals/batch5_scripted_metrics.json).

Live comparison is **Pending**. No OPENAI_API_KEY was present; original isolated dependencies verified. Exact preflight is [live status](../evals/batch5_live_status.json). With explicit permission, create isolated original environment as in README, regenerate exact fixtures, privately set OPENAI_API_KEY and OPENAI_MODEL=gpt-4o-mini, then:

    uv run --locked python benchmark_run.py --live
    uv run --locked python reference_eval.py --live

Use a new output directory under ignored results/ for repeated live extraction. Neither command authorizes real resumes. Live comparison uses the unchanged original parser only (revision e48f78ccf182746d4f01e2093fe2ccd884269656); verifies original bytes, copies exact approved PDF bytes into a private temp directory, stops on worker/provider faults, forces official OpenAI endpoint, disables tracing, never invokes original fit/recommendation code. The original native reader is PDF only; compare on 9 common PDF IDs and report enhanced all 15 separately; six DOCX unsupported, no conversion or silent dropping. Original schema: flatten explicitly emitted skill categories, extract title/company and split only unambiguous duration strings. Unparseable date is invalid, not a fabricated date. Original model gpt-4o-mini temperature 0; enhanced same requested alias, SDK default temperature, four maximum extraction calls and zero SDK retries. These are not matched sampling conditions or immutable backend model pins. Original worker limit one, native SDK retry/request/usage not observable without changing original; report unknown. Enhanced admitted attempts/reported usage/pricing recorded when available. Exact sanctioned professional-field projections, no rejected raw payloads/contact/fit, remain ignored local results only. Baseline projection is not certified PII anonymization; do not publish without inspection. No partial/incomplete comparison claimed complete.

## Reference agreement and invariance

[Reference](../evals/batch5_reference_order.json): ten source-only synthetic JD001 cases, assistant-authored rule: count explicit Python, SQL, FastAPI requirements; tie equal counts; Docker/Git informational; R027 unranked because inventory unknown. This is a transparent subjective criterion selection, not independent human judgment or hiring validity. Compare only same-ID finite completed live scorecards; exclude missing or unknown and report denominator/IDs. Spearman uses average ties; fewer than three or constant order undefined. Top-three overlap includes ties at third threshold and reports intersection/union fraction; strict overlap /3 only when both sets contain exactly three IDs. Actual agreement Pending; no comparable live scorecards.

[Paired report](../evals/batch5_identity_pairs.json): five labeled identity variants, same qualifications, same scripted batch path. Compare canonical anonymous inputs, exact evidence and full component values, numeric pair denominator plus maximum absolute difference. 5/5 numeric pairs, maximum 0.0 points; one-point target achieved only in this deterministic narrow check. No broader fairness or model variance claim. Live variant run requires authorized key plus separately reviewed/pinned synthetic variant registry; existing adapter intentionally rejects custom test registries. Do not bypass it.

## Robustness and workload

[Adversarial fixtures](../fixtures/adversarial_v1.json) and [report](../evals/batch5_adversarial_report.json) exercise 14 cases: invented precision/skills, schema inconsistency/retry exhaustion, invalid/unrelated quotes, injection in both inputs, private-contact rejection, corrupt/empty/image documents, ambiguous anchors, overlaps, unrelated/fuzzy suggestions, spreadsheet formulas. Mock HTTP provider gate blocks custom injected documents before transmission; no live call or fabricated evidence credit. The full tests also cover legitimate file extraction, redaction, dates, scoring, UI, exports and metric accounting.

[Workload](../evals/batch5_workload.json): 50 instances (30 original documents once, 18 explicitly repeated, two deliberately malformed). Shared JD, separate IDs, service simulated 15 ms delay per admitted call, one forced exhaustion and two deliberate initial validation retries. Actual local parsers and concurrent orchestration; service calls are scripted. Worker latency includes processing through rubric, excludes queue wait, n=50 including failures, linear interpolation percentiles. Wall clock includes shared JD and queue. Peak workers bounded at five, each failure isolated; order remains input order. Missing token usage and pricing are null, not zero-dollar estimates; no live-model performance or cost inference. Timers are one-run observations, not reproducible exact numbers or SLA.

## Remaining scope

Non-English, OCR, complex/multi-column tables and layouts, unstructured identity cues and ambiguous role anchors remain limited or blocked. Synthetic gold and deterministic service cannot establish generalization, model accuracy, broad fairness or hiring effectiveness. Live provider evaluation/usage/cost, live identity and agreement remain pending. Browser visualization remains previously blocked by missing Chromium binary; AppTest is not visual QA. Batch 6 coordinate graph/replay and Batch 7 final audit/deployment are outside this batch.
