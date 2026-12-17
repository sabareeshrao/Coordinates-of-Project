"""Reviewed educational classification for the pinned Day 05 source.
Domains classify blocks; layer classifies a physical file independently.
"""
DOMAINS = {
 "setup": ("Set up the project", "Declare Python, dependencies, private local settings and reproducible commands.", "#65c9a8"),
 "fixtures": ("Make fictional documents", "Author synthetic resumes and jobs, generate PDF/DOCX bytes and verify their manifest.", "#e6bd72"),
 "contracts": ("Define data shapes", "Represent source facts, evaluation states, evidence and nullable scores with strict typed contracts.", "#67c9de"),
 "dates": ("Preserve date precision", "Interpret supported dates without supplying unstated days, and validate role chronology.", "#8da7e7"),
 "documents": ("Read documents safely", "Bound local reads and parser resources, extract document text and flag unsupported layouts.", "#f6aa82"),
 "privacy": ("Protect private data", "Remove local identifying details and admit only hash-matched, source-verified fictional documents.", "#df95b6"),
 "grounding": ("Check extracted facts", "Verify typed candidate and job assertions against exact approved source sections.", "#8bc9e5"),
 "provider": ("Talk to the model", "Send approved structured requests, disable SDK retries and classify provider faults.", "#c6a0e5"),
 "retry": ("Validate and retry", "Revalidate model output, feed back sanitized errors and stop after bounded attempts.", "#f28e86"),
 "skills": ("Match explicit skills", "Normalize exact aliases, distinguish similar tools and keep fuzzy suggestions unsupported.", "#75d2a5"),
 "experience": ("Calculate experience", "Merge role intervals with precision bounds and compare explicitly relevant experience.", "#9caff5"),
 "rubric": ("Verify rubric evidence", "Check source quotes, offsets, requirement relevance and supported rubric credit.", "#d4b4f1"),
 "scoring": ("Assemble the scorecard", "Combine known components, coverage, gaps and warnings; withhold scores for incomplete evidence.", "#e8a4c0"),
 "batch": ("Process a batch", "Run one job and bounded candidate workers, isolate failures and drain cancellation.", "#73d6c9"),
 "metrics": ("Track actual usage", "Count admitted calls, attempts and timing, and calculate cost only from actual usage and prices.", "#f3c76b"),
 "review": ("Review and export", "Offer truthful evidence questions and safe, pseudonymous CSV/Markdown/ZIP exports.", "#88cfbf"),
 "interface": ("Use the local app", "Expose the shared pipeline through Streamlit and local CLI controls without a hiring decision.", "#a3d5ef"),
 "baseline": ("Preserve the original", "Verify the archived parser bytes and compare only authorized synthetic native inputs.", "#b9a5d6"),
 "gold": ("Build benchmark labels", "Keep fixed fictional gold labels with exact source spans and reviewed provenance.", "#eabb9b"),
 "evaluation": ("Measure extraction", "Compare saved field outputs, deduplicate items, and account for exact precision and failures.", "#e39cd7"),
 "reference": ("Check agreement and identity", "Record source-only tied reference groups and narrow paired identity invariance, not hiring validity.", "#a6d576"),
 "robustness": ("Challenge the pipeline", "Exercise adversarial inputs, failure isolation and a scripted 50-document workload.", "#f6ce90"),
 "testing": ("Test shared behavior", "Provide cross-component deterministic test scaffolding and reproducible aggregate test records.", "#fa8d7d"),
}
LAYERS = {
 "Configuration":("#e6bd72","Dependency, environment, application and ignore settings."),
 "Contracts":("#8da7e7","Typed value and result structures."),
 "Data":("#b9a5d6","Authored fixture or saved synthetic evaluation data."),
 "Document parsing":("#75c2a5","Local file processing and isolated readers."),
 "Privacy & validation":("#8bc9e5","Privacy admission, source validation and deterministic checks."),
 "Provider":("#bc93d8","Structured model adapter and retry boundary."),
 "Workflow":("#d4b4f1","Batch and assessment orchestration."),
 "Presentation":("#a6d576","Evidence guidance and safe exports."),
 "Interface":("#a3d5ef","Local app and command entrypoints."),
 "Evaluation":("#f2b17e","Benchmark, provenance and measurement tools."),
 "Testing":("#fa8d7d","Tests, fixtures for regression and browser QA."),
 "Documentation":("#8bc4d7","Authored instructions, policies and measured limits."),
}
SECTIONS = [
 ("Foundations", ["setup","contracts","dates","fixtures","baseline"]),
 ("Safe extraction", ["documents","privacy","grounding","provider","retry"]),
 ("Explainable matching", ["skills","experience","rubric","scoring"]),
 ("Local application", ["batch","metrics","review","interface"]),
 ("Evaluation and verification", ["gold","evaluation","reference","robustness","testing"]),
]
FILES={}
def files(d,l,paths):
 for p in paths.split(): FILES[p]=(d,l)
files("setup","Configuration",".env.example .gitignore .python-version pyproject.toml .streamlit/config.toml")
files("setup","Documentation","README.md docs/references.md")
files("fixtures","Data","fixtures/corpus.json evals/fixture_manifest.json")
files("fixtures","Evaluation","fixtures/make_corpus.py generate_fixtures.py")
files("fixtures","Documentation","fixtures/README.md")
files("contracts","Contracts","schemas.py")
files("contracts","Data","fixtures/sample_candidate.json fixtures/sample_job_specs.json fixtures/sample_scorecard.json")
files("contracts","Documentation","docs/contracts.md")
files("dates","Privacy & validation","dates.py")
files("documents","Document parsing","documents.py document_worker.py")
files("privacy","Privacy & validation","privacy.py")
files("grounding","Privacy & validation","grounding.py")
files("retry","Provider","extraction.py")
files("retry","Documentation","docs/extraction.md")
files("retry","Evaluation","batch2_probe.py")
files("retry","Data","evals/batch2_validation_report.json")
files("skills","Privacy & validation","skill_matching.py")
files("skills","Data","skills_map.yaml")
files("experience","Privacy & validation","experience.py")
files("rubric","Provider","rubric.py")
files("scoring","Workflow","scorecard.py")
files("scoring","Documentation","docs/scoring.md")
files("scoring","Evaluation","batch3_probe.py")
files("scoring","Data","evals/batch3_scorecards.json")
files("batch","Workflow","batch_pipeline.py")
files("metrics","Workflow","batch_metrics.py")
files("metrics","Configuration","pricing.example.json")
files("review","Presentation","review.py exports.py")
files("review","Data","evals/batch4_demo_comparison.csv")
files("review","Documentation","evals/batch4_demo_scorecards/DOC-001.md evals/batch4_demo_scorecards/DOC-002.md evals/batch4_demo_scorecards/DOC-003.md evals/batch4_demo_scorecards/DOC-004.md evals/batch4_demo_scorecards/DOC-005.md")
files("interface","Interface","app.py batch_run.py extract_run.py")
files("interface","Documentation","docs/application.md")
files("provider","Provider","demo_services.py")
files("testing","Testing","tests/test_foundation.py tests/test_batch2.py tests/test_batch3.py tests/test_batch4.py tests/test_batch5.py tools/browser_smoke.py")
files("testing","Evaluation","test_summary.py")
files("testing","Data","evals/batch5_test_summary.json evals/batch7_test_summary.json")
files("baseline","Data","baseline-provenance.json")
files("baseline","Configuration","baseline-resolved.txt")
files("baseline","Evaluation","baseline_run.py verify_baseline.py")
files("gold","Data","evals/gold_v1.json")
files("gold","Evaluation","gold_build.py")
files("evaluation","Evaluation","evaluation.py benchmark_run.py")
files("evaluation","Documentation","docs/evaluation.md results.md")
files("evaluation","Data","evals/batch5_scripted_metrics.json evals/batch5_scripted_outputs.json evals/batch5_live_status.json")
files("reference","Evaluation","reference_eval.py identity_eval.py identity_probe.py")
files("reference","Data","evals/batch4_identity_report.json evals/batch5_identity_pairs.json evals/batch5_reference_order.json fixtures/identity_variants.json")
files("robustness","Evaluation","adversarial_eval.py workload_eval.py batch4_probe.py")
files("robustness","Data","fixtures/adversarial_v1.json evals/batch5_adversarial_report.json evals/batch5_workload.json evals/batch4_demo_report.json")
MIXED={}
def roles(p,d,names):
 for n in names.split(): MIXED[p,n]=d
roles("schemas.py","dates","PartialDate PartialDate.validate_precision Role Role.resolve_explicit_end_marker Role.parse_start Role.parse_end Role.validate_end_status")
roles("schemas.py","privacy","ContactInfo")
roles("schemas.py","rubric","Evidence Evidence.validate_offsets RubricItem RubricItem.validate_credit")
roles("schemas.py","skills","Coverage Coverage.validate_counts MatchDetail MatchDetail.reconcile_match")
roles("schemas.py","experience","DurationBounds DurationBounds.order MinimumExperience Experience Experience.reconcile")
roles("schemas.py","scoring","Strength ScoreComponent Gap ProcessingOutcome Scorecard Scorecard.reconcile_score")
roles("extraction.py","provider","SYSTEM Usage ProviderResponse FaultCode ProviderFault ProviderFault.__init__ RetryableResponse RetryableResponse.__init__ Provider Provider.extract_once messages_for completion_usage refused InstructorProvider InstructorProvider.__init__ InstructorProvider.from_environment InstructorProvider.extract_once InstructorProvider._complete_once")
roles("rubric.py","provider","InstructorRubricProvider InstructorRubricProvider.__init__ InstructorRubricProvider.from_environment InstructorRubricProvider.propose rubric_messages")
roles("batch_pipeline.py","documents","InputDocument bounded_input read_local folder_inputs")
roles("batch_pipeline.py","privacy","prepare_and_extract")
roles("batch_metrics.py","batch","RunGate RunGate.__init__ RunGate.blocked")
roles("scorecard.py","grounding","verified_result full_job_inventory candidate_inventory_warnings")
roles("benchmark_run.py","gold","fixtures")
roles("benchmark_run.py","baseline","BASELINE_REVISION BASELINE_WORKER baseline_python preflight_baseline safe_scalar sanitize_baseline capture_baseline")
roles("evaluation.py","baseline","split_duration baseline_projection")
roles("identity_probe.py","privacy","variant_registry")
roles("batch_run.py","provider","services")
roles("batch_run.py","fixtures","demo_inputs")
roles("batch2_probe.py","testing","ScriptedProvider ScriptedProvider.__init__ ScriptedProvider.extract_once")
roles("batch3_probe.py","testing","ScriptedRubric ScriptedRubric.__init__ ScriptedRubric.propose")
roles("workload_eval.py","fixtures","workload_inputs")
roles("workload_eval.py","metrics","percentile")
roles("adversarial_eval.py","privacy","registry_with")
# Tests assigned to the feature actually exercised; helpers retain cross-cutting Testing domain.
def tests(p,d,n): roles("tests/"+p,d,n)
p="test_foundation.py"
tests(p,"baseline","test_preserved_baseline")
tests(p,"contracts","test_candidate_and_jds_conform test_unknown_is_not_zero test_duplicate_requirements_rejected")
tests(p,"privacy","test_candidate_excludes_contact_data")
tests(p,"dates","test_malformed_dates_rejected test_invalid_role_rejected test_ongoing_distinct_from_unknown")
tests(p,"rubric","test_evidence_maintains_exact_quote_and_rejects_invalid_offsets test_no_credit_before_evidence_review test_cross_document_evidence_rejected")
tests(p,"skills","test_coverage_reconciles")
tests(p,"scoring","test_pending_scorecard_no_score_or_hiring_decision")
tests(p,"fixtures","test_corpus_reproducible_and_synthetic test_fixture_bytes_and_known_text")
tests(p,"setup","test_dependency_api_imports")
p="test_batch2.py"
tests(p,"dates","test_explicit_dates test_invalid_ambiguous_and_future_start test_role_status_unknown_and_ongoing_overlap_preserved")
tests(p,"contracts","test_clean_skill_strings_and_job_contradictions")
tests(p,"documents","test_all_32_local_documents test_normalization test_unsupported_inputs test_page_cap_and_encrypted_pdf test_docx_bounded_zip_and_external_links")
tests(p,"privacy","test_redaction_preserves_work_dates_and_local_only test_unregistered_and_modified_fixture_never_cross_provider_boundary test_live_adapter_rejects_forged_view")
tests(p,"retry","test_validation_retry_success_and_sanitized_feedback test_exhaustion_and_terminal_fault test_provider_faults_never_retry test_real_instructor_mock_transport_one_request_per_attempt test_actual_instructor_exhaustion_rate_limit_and_refusal test_adversarial_feedback_not_forwarded")
tests(p,"grounding","test_job_grounding_and_stable_ids test_grounding_hallucinated_skill_date_and_wrong_document test_empty_lists_not_inferred_and_date_precision_flag")
tests(p,"provider","test_sdk_internal_retries_disabled test_sanitized_timeout_and_no_private_data_in_provider_fault")
tests(p,"robustness","test_synthetic_prompt_injection_is_data_and_false_skill_fails")
p="test_batch3.py"
tests(p,"skills","test_canonical_catalog test_match_disambiguation test_ambiguous_fuzzy_and_conflicting_aliases test_coverage_empty_duplicate_and_unknown")
tests(p,"experience","test_manually_calculated_union test_partial_date_bounds_and_unknown test_affirmative_only test_relevant_windows_and_minimum test_real_extraction_overlap_and_unknown_role_dates")
tests(p,"rubric","test_bad_quote_withholds_credit test_valid_bullet_and_offsets test_provider_missing_fault_extra_duplicate_and_fabrication test_actual_instructor_rubric_offline_http_transport test_adversarial_exact_text_is_not_skill_evidence")
tests(p,"scoring","test_full_scorecard_partial_credit_and_unknown_nice test_missing_required_withholds_score test_incomplete_candidate_jd_and_failed_extraction")
tests(p,"robustness","test_custom_synthetic_adversarial_end_to_end")
p="test_batch4.py"
tests(p,"batch","test_actual_demo_and_metrics test_twenty_documents_concurrency_order_usage test_rate_limit_stops_new_service_calls test_safe_cooperative_cancel_and_drain test_precancelled_work_is_not_sent test_max_fifty_failed_rows_in_order test_per_item_extraction_exhaustion_does_not_block_other_item")
tests(p,"review","test_gap_questions_and_provenance test_exports_and_stable_ids test_formula_injection test_formula_unicode_control")
tests(p,"privacy","test_private_and_wrong_role_boundary")
tests(p,"reference","test_name_swap_invariance_and_real_provider_boundary")
tests(p,"documents","test_limits_folder_safe")
tests(p,"metrics","test_price_snapshot_and_missing_usage test_sdk_mock_batch_retries_usage_and_no_mock_cost")
tests(p,"interface","test_streamlit_app_actual_demo_and_single_selection test_streamlit_real_upload_controls_and_private_isolation test_streamlit_changed_setup_invalidates_previous_review")
p="test_batch5.py"
tests(p,"gold","test_gold_version_provenance_and_all_spans")
tests(p,"evaluation","test_actual_saved_outputs_metrics_and_reproduction test_denominators test_skill_duplicates_invention_and_invalid test_precision_overclaim_and_wrong_role test_unknown_end_not_guessed_and_missing_not_success test_ongoing_is_not_calendar_date test_conflicting_duplicate_dates_no_exact_slot_credit test_reject_duplicate_and_extra_output_ids test_pending_no_manufactured_model_metrics")
tests(p,"baseline","test_native_duration_policy test_baseline_schema_projection_and_sanitization")
tests(p,"reference","test_reference_groups_and_correlation_tie_handling test_identity_pair_report")
tests(p,"robustness","test_actual_14_adversarial_regression_cases test_actual_workload_50_and_metrics")
tests(p,"batch","test_repeated_cancellation_drains_inflight_workers")
roles("tools/browser_smoke.py","interface","main")
COMMENTS={}
def explain(p,values):
 for n,c in values.items():COMMENTS[p,n]=c
explain("documents.py",{"extract_document":"Check file type, size and magic bytes, then run an isolated PDF/DOCX reader or decode TXT.","finish":"Normalize extracted text and flag empty, sparse or unsupported layouts without guessing."})
explain("document_worker.py",{"extract_pdf":"Read local PDF pages within limits and flag missing text, images and column-like layouts.","zip_preflight":"Reject oversized or unsafe DOCX ZIP members, active content and external relationship targets.","extract_docx":"Read supported paragraphs and tables after ZIP safety checks.","main":"Read document bytes from stdin and emit a bounded, sanitized parser result."})
explain("privacy.py",{"FixtureRegistry.__init__":"Require matching corpus digest, synthetic record IDs and unique tracked artifact hashes.","FixtureRegistry.lookup":"Find a registered artifact by its exact content hash and matching extension.","FixtureRegistry.expected_view":"Derive a canonical redacted view and stable view identity from authored text.","FixtureRegistry.verify":"Require every approved-view field, including exact redacted text, to match the shipped registry.","prepare_document":"Parse and redact locally; approve only ready documents whose bytes and text match the fictional registry."})
explain("extraction.py",{"sanitized_validation":"Return allowlisted field and validation codes without raw input or exception details.","messages_for":"Package approved source text as untrusted JSON data and include only sanitized correction feedback.","InstructorProvider.from_environment":"Require explicit authorization and key; configure the official endpoint and zero SDK retries.","InstructorProvider.extract_once":"Verify the shipped view before sending one structured extraction request.","InstructorProvider._complete_once":"Make one bounded structured SDK call, retain usage, and classify invalid or terminal responses.","safe_feedback":"Filter correction feedback to fixed fields and known error codes.","run_extraction":"Prepare the local document, then run the same approved-view extraction path.","extract_prepared":"Check approval, validate typed and grounded output, and stop after at most four attempts."})
explain("grounding.py",{"verify_candidate":"Check supplied candidate facts, dates and role bullets against the approved source sections.","verify_job":"Validate explicit job categories and minimum experience, then assign stable requirement IDs.","verify_grounding":"Check source identity and dispatch to candidate or job grounding."})
explain("skill_matching.py",{"SkillMap.__init__":"Load the versioned canonical vocabulary and reject duplicate or conflicting aliases.","SkillMap.resolve":"Return a canonical skill only for a recognized normalized alias.","SkillMap.suggest":"Use a threshold and runner-up margin for fuzzy suggestions; never certify equivalence.","match_requirement":"Prefer exact or declared alias support; return fuzzy suggestions without support.","canonical_duplicate_requirements":"Detect duplicate required criteria after canonical normalization."})
explain("experience.py",{"duration_bounds":"Calculate lower and upper role-window duration from stated precision and explicit ongoing state.","compute_experience":"Merge total and relevant role windows, preserving unknown or uncertain bounds.","compare_minimum":"Compare requested experience to verified relevant window bounds, leaving ambiguous outcomes unknown."})
explain("rubric.py",{"InstructorRubricProvider.propose":"Verify both shipped views and request one typed rubric proposal using the shared transport.","verify_proposal":"Reject mismatched or irrelevant quotes and offsets; award credit only to verified source support.","reconcile_rubric":"Reconcile rubric proposals to known requirements and reject duplicate or unexpected criteria.","unknown_item":"Represent a rubric criterion with unobserved or unverified support and no credit."})
explain("scorecard.py",{"verified_result":"Revalidate the exact extraction, view and grounding before using any structured facts.","full_job_inventory":"Check that all required and optional source criteria are represented.","candidate_inventory_warnings":"Flag omitted skill or role inventory rather than treating missing evidence as absent.","assemble_scorecard":"Combine deterministic coverage, relevant experience and verified rubric; withhold a scalar when evidence is incomplete.","rejected":"Return a null-score outcome for a failed or flagged assessment."})
explain("batch_pipeline.py",{"check_batch":"Enforce the document-count and aggregate-byte limits.","prepare_and_extract":"Pass only locally prepared documents of the expected kind to bounded extraction.","job_phase":"Extract and verify the shared job, rejecting incomplete job requirements.","item_phase":"Isolate candidate processing, score only verified inputs and retain safe per-item metrics.","process_batch":"Run a shared job and at most five candidate workers in stable input order; drain cancellation.","run_batch":"Run the shared asynchronous batch pipeline from a synchronous caller."})
explain("batch_metrics.py",{"Meter._call":"Stop admission on cancellation or rate limits; account for each admitted call and reported usage.","Meter.finish":"Finalize per-document attempts, elapsed time, usage and optional actual live cost.","estimated_cost":"Compute cost from known reported token counts and an explicit matching price."})
explain("exports.py",{"comparison_rows":"Build input-order pseudonymous rows with explicit unknown status and evidence metrics.","comparison_csv":"Write safe comparison rows as CSV without formula execution.","scorecard_markdown":"Render source-bound requirement evidence, components, warnings and metrics as Markdown.","scorecards_zip":"Package each scorecard under a fixed pseudonymous path."})
explain("app.py",{"uploaded_inputs":"Enforce file count and byte limits before reading uploaded bytes.","clear":"Remove prior review state and reset local upload controls.","render":"Show ordered evidence reviews, unknowns, per-document inspection and safe downloads.","With statement":"Expose local upload and fictional demo controls; invoke the shared batch only on explicit review."})
explain("batch_run.py",{"services":"Use the scripted offline service by default, or explicitly authorized live adapters.","main":"Run the same local batch and write CSV/ZIP outputs exclusively to the selected local path."})
explain("demo_services.py",{"SyntheticService.extract_once":"Parse the known fictional grammar offline, with an optional intentional malformed first response.","SyntheticService.propose":"Return scripted evidence proposals from exact approved source text; not a real model."})
explain("evaluation.py",{"metric":"Compute precision, recall and F1 from explicit counts, with null for undefined denominators.","compare_record":"Deduplicate field items, compare exact role/date evidence and account for invalid or missing outputs.","evaluate":"Aggregate field counts and date precision outcomes across saved benchmark IDs."})
explain("gold_build.py",{"build":"Check fixed authored labels and exact text spans against the original synthetic corpus and manifest.","main":"Regenerate or verify the versioned gold file without running a model."})
explain("benchmark_run.py",{"fixtures":"Verify the gold and exact shipped fixture bytes before admitting calls.","capture_enhanced":"Record accepted structured output, attempts and metrics for each benchmark document.","capture_baseline":"Run only verified native PDF bytes through the unchanged isolated parser; retain sanitized professional fields.","main":"Capture scripted regression or authorized live extraction, reopen saved outputs and calculate field metrics."})
explain("reference_eval.py",{"reference":"Create ten source-only criterion groups with ties and an explicit unknown case.","agreement":"Compare finite same-ID scorecards with tie-aware Spearman and top-three overlap."})
explain("identity_eval.py",{"pair_report":"Run five fictional identity variants and compare anonymous views, components and numeric scores."})
explain("adversarial_eval.py",{"capture":"Exercise the reviewed synthetic injection, validation, privacy, quote and export controls."})
explain("workload_eval.py",{"capture":"Run a 50-instance scripted workload with measured worker overlap, retries and timing."})
