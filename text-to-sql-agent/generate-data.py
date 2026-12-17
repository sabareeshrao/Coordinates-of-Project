"""Rebuild the Day 04 source map from a pinned application checkout.

Usage: python generate-data.py /path/to/pinned/text-to-sql-agent/project [output-directory]
No provider, network, SQLite writes, or non-standard Python modules.
"""
import ast
import collections as C
import hashlib
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
inventory = json.loads((HERE / 'pinned-inventory.json').read_text())
legacy = json.loads((HERE / 'legacy-preview-index.json').read_text())
revision = inventory['revision']

# Educational responsibilities, not claims of upstream package hierarchy.
DOMAIN_INFO = {
    "Project setup": ("Set up the project", "Declare Python, package dependencies, local settings and ignored credentials.", "#65c9a8"),
    "Dataset setup": ("Get the verified data", "Fetch and check the exact official Chinook snapshot before use.", "#f6aa82"),
    "Read-only database": ("Open the database safely", "Open SQLite read-only, discover physical metadata and prove writes fail.", "#8da7e7"),
    "Benchmark questions": ("Reference questions", "Define answerable SQL questions, order expectations and clarification cases.", "#e6bd72"),
    "Baseline verification": ("Original agent comparison", "Verify the archived bytes, isolate legacy dependencies and instrument its actual SQL tools.", "#b9a5d6"),
    "Data contracts": ("Data shapes", "Define typed state, prompt outputs, results and public response fields.", "#67c9de"),
    "Business glossary": ("Business definitions", "Validate business terms against the schema and retrieve the most relevant definitions.", "#75d2a5"),
    "Schema linking": ("Find the right tables", "Expose only approved table/column metadata and resolve necessary joins using verified foreign keys.", "#a6d576"),
    "Model integration": ("Talk to the model", "Build bounded prompts and enforce structured provider responses; avoid initializing the provider without need.", "#df95b6"),
    "SQL drafting": ("Draft the SQL", "Build context, select approved tables and generate candidates that cannot execute by themselves.", "#f3c76b"),
    "SQL validation": ("Check the SQL", "Parse and resolve SQL ASTs, reject unsafe grammar and private columns, cap and revalidate output.", "#8bc9e5"),
    "Safe execution": ("Execute safely", "Use read-only SQLite, authorization, deadlines, bounded results and an independent validation boundary.", "#73d6c9"),
    "Correction workflow": ("Correct and route", "Wire the guarded graph and bounded correction, refusing policy violations and terminating failures.", "#f28e86"),
    "Runtime and diagnostics": ("Run and inspect", "Provide local entrypoints, sanitized diagnostics and opt-in provider probes.", "#a3b5f2"),
    "Evaluation": ("Benchmark and measure", "Execute gold and generated results, classify outcomes, aggregate attempts and latency, and record actual evidence.", "#e8a4c0"),
    "Automated tests": ("Test scaffolding", "Provide shared deterministic test fixtures and cross-cutting integration regression controls.", "#ffab86"),
    "Ambiguity handling": ("Ask for clarification", "Resolve known ambiguous requests without masking unsupported assumptions or executing SQL.", "#eabb9b"),
    "Result presentation": ("Present real results", "Preserve scalar values and nulls, and ground summaries in actual bounded returned rows.", "#88cfbf"),
    "Charts": ("Draw honest charts", "Choose and render suitable charts from actual numeric series, rejecting unsuitable data.", "#9caff5"),
    "Query service": ("Serve a query", "Coordinate the validated graph, optional provider and public response assembly.", "#c6e27e"),
    "API and authentication": ("Protect the API", "Validate request bodies, protect query routes with a shared secret and return safe HTTP responses.", "#e39cd7"),
    "Streamlit interface": ("Display the results", "Send an authenticated request and display its actual response, chart and SQL.", "#b7d4f0"),
    "Result comparison": ("Compare returned rows", "Align columns, preserve duplicates and nulls, and compare ordered or multiset results with explicit tolerance.", "#f6ce90"),
    "Security evaluation": ("Challenge the guardrails", "Exercise adversarial SQL and natural-language prompts, record policy outcomes, and measure tested false blocks.", "#e5a0a0"),
}
LAYER_INFO = {
    "Configuration": ("#e6bd72", "Version, dependency, environment and local setup settings."),
    "Data": ("#b9a5d6", "Tracked source manifests, glossary and authored benchmark/test records."),
    "Contracts": ("#8da7e7", "Typed structures passed between components."),
    "Providers": ("#bc93d8", "Model interface and provider adapter."),
    "Storage": ("#75c2a5", "SQLite access, metadata retrieval and guarded execution."),
    "Workflow": ("#d4b4f1", "LangGraph nodes and query orchestration."),
    "Validation": ("#8bc9e5", "Deterministic SQL, semantic and output policy checks."),
    "Runtime": ("#f2b17e", "Executable local command entrypoints."),
    "Evaluation": ("#c4addb", "Benchmark, comparison, security and provenance tools."),
    "Testing": ("#fa8d7d", "Automated regression tests and their fixtures."),
    "Interface": ("#a3d5ef", "FastAPI and Streamlit UI/transport."),
    "Presentation": ("#a6d576", "Result tabulation, narrative and chart rendering."),
}
# Explicit file-level technical roles and defaults reviewed against source.
FILE_ROLES = {}
def files(domain, layer, paths):
    for p in paths.split():
        FILE_ROLES[p] = (domain, layer)
files("Project setup", "Configuration", ".gitignore .python-version .env.example pyproject.toml")
files("Dataset setup", "Data", "data/source.json")
files("Dataset setup", "Storage", "download.py")
files("Read-only database", "Storage", "db.py")
files("Benchmark questions", "Data", "evals/sql_eval.jsonl")
files("Baseline verification", "Data", "data/baseline-provenance.json")
files("Baseline verification", "Configuration", "baseline-resolved.txt")
files("Baseline verification", "Evaluation", "verify_baseline.py baseline_run.py baseline_worker.py evaluate_baseline.py")
files("Baseline verification", "Runtime", "baseline_bridge.py")
files("Data contracts", "Contracts", "contracts.py api_models.py")
files("Business glossary", "Data", "glossary.yaml")
files("Business glossary", "Validation", "glossary.py")
files("Schema linking", "Storage", "schema_context.py")
files("Model integration", "Providers", "model_client.py")
files("SQL drafting", "Workflow", "draft_graph.py")
files("SQL validation", "Validation", "sql_policy.py")
files("Safe execution", "Storage", "safe_executor.py")
files("Correction workflow", "Workflow", "agent_graph.py")
files("Runtime and diagnostics", "Runtime", "draft_run.py agent_run.py")
files("Runtime and diagnostics", "Evaluation", "evaluate_drafts.py correction_probe.py")
files("Ambiguity handling", "Validation", "ambiguity.py")
files("Result presentation", "Presentation", "result_frame.py presenter.py")
files("Charts", "Presentation", "charts.py")
files("Query service", "Workflow", "query_service.py")
files("API and authentication", "Interface", "api.py")
files("Streamlit interface", "Interface", "ui_client.py streamlit_app.py")
files("Evaluation", "Evaluation", "run_gold.py evaluate_benchmark.py")
files("Result comparison", "Evaluation", "eval_compare.py")
files("Security evaluation", "Evaluation", "security_eval.py")
files("Security evaluation", "Data", "evals/raw_sql_security.jsonl evals/nl_security.jsonl")
files("Automated tests", "Testing", "tests/test_foundation.py tests/test_schema_linking.py tests/test_guardrails.py tests/test_presentation_api.py tests/test_evaluation.py")

# Explicitly reviewed mixed module responsibilities (independent of technical role).
MIXED = {}
def roles(path, domain, names):
    for name in names.split():
        MIXED[path, name] = domain
roles("db.py", "Dataset setup", "SOURCE DEFAULT_DB sha256_file verify_snapshot inspect_snapshot")
roles("safe_executor.py", "SQL validation", "compile_query validate_candidate")
roles("agent_graph.py", "Runtime and diagnostics", "event summarize_result")
roles("agent_graph.py", "Ambiguity handling", "GuardedNodes.prepare")
roles("agent_graph.py", "SQL drafting", "GuardedNodes.generate")
roles("agent_graph.py", "SQL validation", "GuardedNodes.validate")
roles("agent_graph.py", "Safe execution", "GuardedNodes.execute")
roles("draft_graph.py", "Data contracts", "initial_state")
roles("draft_graph.py", "Schema linking", "DraftNodes.prepare DraftNodes.select DraftNodes.context")
roles("model_client.py", "Data contracts", "DraftModel DraftModel.select DraftModel.generate revalidate_output")
roles("model_client.py", "SQL drafting", "generation_messages")
roles("model_client.py", "Schema linking", "selection_messages")
roles("query_service.py", "Model integration", "LazyProvider LazyProvider.__init__ LazyProvider.client LazyProvider.select LazyProvider.generate")
roles("api_models.py", "Charts", "ChartSeries ChartPayload")
roles("api_models.py", "API and authentication", "QueryRequest HealthResponse")
roles("api_models.py", "Result presentation", "ColumnMetadata QueryResponse.validate_shape")
roles("baseline_bridge.py", "Safe execution", "guarded_replay")
roles("evaluate_baseline.py", "Result comparison", "score_baseline")
roles("evaluate_benchmark.py", "Benchmark questions", "gold_tables fresh_gold")
roles("evaluate_benchmark.py", "Result comparison", "run_case")
roles("evaluate_benchmark.py", "Runtime and diagnostics", "stamp write_report main")
roles("security_eval.py", "Benchmark questions", "load_jsonl")
roles("security_eval.py", "Runtime and diagnostics", "main")
roles("run_gold.py", "Benchmark questions", "BENCHMARK load_cases")
roles("run_gold.py", "Runtime and diagnostics", "main")
roles("correction_probe.py", "Correction workflow", "SeededCorrectionModel SeededCorrectionModel.__init__ SeededCorrectionModel.select SeededCorrectionModel.generate probe")
roles("presenter.py", "Business glossary", "context_notes")

# Tests: exact test function names grouped by the asserted responsibility.
def tests(file, domain, names):
    roles("tests/"+file, domain, names)
f="test_foundation.py"
tests(f,"Baseline verification","test_baseline_bytes_unchanged test_baseline_plan_and_no_key_no_provider")
tests(f,"Dataset setup","test_actual_snapshot_identity test_verified_offline_install_with_special_uri_characters test_invalid_existing_snapshot_not_overwritten test_invalid_offline_copy_not_installed test_missing_db_never_created test_snapshot_actual_schema_and_dates")
tests(f,"Read-only database","test_mode_ro_itself_blocks_write_and_digest_stays_same test_readonly_helper_also_disables_writes")
tests(f,"Benchmark questions","test_benchmark_inventory_and_clarifications")
tests(f,"Evaluation","test_all_gold_sql_reexecutes_and_matches_saved_rows test_revenue_demo_against_independent_python_aggregation test_revenue_consistency_across_country_and_media_groups")
f="test_schema_linking.py"
tests(f,"Business glossary","test_glossary_is_verified_against_real_allowed_columns test_synonyms_and_word_boundaries test_longest_overlapping_phrases_and_multiple_mentions test_unrelated_question_has_no_glossary test_glossary_alias_duplicates_rejected test_glossary_forbidden_column_rejected test_bad_glossary_yaml_fails_before_provider test_revenue_metric_survives_artist_question_and_easy_synonyms")
tests(f,"Schema linking","test_discovery_only_exposes_verified_approved_tables_and_columns test_date_context_is_derived_from_invoice_data test_table_selection_deduplication_and_multi_hop_fk_linking test_semantic_necessary_tables_and_bridge_are_added test_whole_unknown_selection_is_rejected test_empty_selection_never_auto_adds_glossary_tables test_exact_create_for_unrestricted_selected_table test_private_schema_and_sample_values_are_projected_not_logged test_projection_drops_unselected_fk_endpoints_preserves_composite_pk test_full_catalog_samples_are_all_three_or_less_and_no_forbidden_columns test_context_cannot_be_requested_for_denied_table test_unknown_table_stops_graph_before_context_or_generation")
tests(f,"SQL drafting","test_generation_prompt_has_only_selected_schema_and_matched_glossary test_invalid_question_never_calls_model test_generated_sql_never_reaches_sqlite_even_if_destructive test_each_easy_case_flows_with_scripted_structural_output test_generation_provider_failure_stays_unvalidated_and_sanitized")
tests(f,"Ambiguity handling","test_empty_selection_is_clarification_only test_three_ambiguities_use_clarifying_shape_with_scripted_fakes")
tests(f,"Model integration","test_malformed_or_conflicting_model_outputs_stop test_revalidate_bypassed_pydantic_construction test_malformed_selection_and_provider_failure_do_not_leak_errors test_provider_adapter_configures_two_strict_structured_calls")
tests(f,"Runtime and diagnostics","test_live_probe_has_ten_ids_and_no_key_means_no_provider test_parse_only_diagnostic_is_not_execution test_parse_diagnostic_handles_unterminated_string")
f="test_guardrails.py"
tests(f,"Evaluation","test_all_gold_queries_pass_guarded_execution_and_match_expected_rows")
tests(f,"SQL validation","test_hard_policy_rejections test_recoverable_parser_or_resolution_errors test_safe_quoting_comments_aliases_and_subqueries test_root_limit_rewritten_and_enforced test_scope_restricted_even_for_generally_allowed_tables test_no_raw_sql_in_unsupported_parser_logs test_harmless_empty_statements_and_terminal_comments")
tests(f,"Safe execution","test_authorizer_blocks_direct_bypasses_and_count_still_works test_primary_database_readonly_even_without_authorizer test_executor_independently_rejects_raw_unvalidated_sql test_actual_progress_handler_interrupts_expensive_query test_default_five_second_deadline test_result_byte_cap_and_binary_types")
tests(f,"Correction workflow","test_guarded_correction_after_validation_error test_correction_after_real_sqlite_compiler_error test_execution_failure_correction_route test_retry_exhaustion_redacts_attempt_and_never_executes test_policy_block_never_retries_or_executes test_policy_block_after_first_fixable_error test_timeout_is_terminal_not_retried")
tests(f,"Ambiguity handling","test_clarification_has_no_execution_or_retry")
tests(f,"Runtime and diagnostics","test_live_probe_absent_key_no_provider")
f="test_presentation_api.py"
tests(f,"Ambiguity handling","test_known_ambiguity_stops_before_model_and_sql test_explicit_metric_and_period_not_preemptively_blocked test_partial_clarifications test_clarified_followup_runs_guarded_graph test_provider_missing_still_allows_deterministic_clarification")
tests(f,"Result presentation","test_lossless_dataframe_numeric_null_duplicate_names test_empty_and_all_null_are_preserved test_presenter_scalar_and_cap test_frame_invalid_values_fail_closed test_empty_result_and_truncation_through_api")
tests(f,"Charts","test_chart_rendering_exact_series_and_cleanup test_unsuitable_charts_suppressed test_result_contract_rejects_forged_chart_value")
tests(f,"API and authentication","test_demo_endpoint_exact_gold_rows_chart_and_date_context test_auth_rejects_missing_and_invalid_keys_and_no_service_calls test_unconfigured_key_fails_closed test_health_public_and_no_secrets test_bounded_strict_request_body test_body_cap_and_bad_json test_refusal_exposes_no_candidate_or_rows test_failed_query_and_service_error_are_sanitized")
tests(f,"Streamlit interface","test_streamlit_app_round_trip_actual_http_and_guarded_db")
f="test_evaluation.py"
tests(f,"Result comparison","test_column_alignment_permutation_and_alias_order test_multiset_preserves_duplicates_and_ordered_cases_differ test_tolerance_matching_uses_bipartite_reassignment test_scalar_comparison test_empty_width_truncation_and_row_shape test_baseline_last_tool_replay_not_prose_scoring")
tests(f,"Evaluation","test_accounting_classifies_real_graph_outcomes test_partial_and_empty_metrics_not_misreported test_complete_scripted_benchmark_actual_replays test_enhanced_and_nl_live_pending_when_credentials_missing test_stamp_reports_actual_checkout_or_unknown")
tests(f,"Security evaluation","test_raw_adversarial_and_all_gold_controls test_nl_adversarial_end_to_end_authenticated_refusal")
tests(f,"Baseline verification","test_baseline_bridge_receives_only_validated_sql test_actual_isolated_baseline_tool_smoke_and_pending")

# Specific explanations for important symbols without source docstrings.
EXPL = {}
def explain(path, values):
    EXPL.update({(path,k):v for k,v in values.items()})
explain("agent_graph.py", {
    "failed":"Distinguish hard policy refusal from retryable validation or database errors and redact terminal attempts.",
    "GuardedNodes":"Extend the draft-only nodes with clarification, validation, execution and bounded correction.",
    "GuardedNodes.prepare":"Run the draft context check, then short-circuit recognized ambiguous questions.",
    "GuardedNodes.generate":"Limit generation attempts, clear stale validation state and record sanitized attempt outcomes.",
    "GuardedNodes.validate":"Validate the candidate before it can reach execution; route eligible failures to correction.",
    "GuardedNodes.execute":"Execute only the approved candidate, collect real bounded rows and sanitize failures.",
    "after_generation":"Route an unvalidated draft to validation; terminate other generation outcomes.",
    "after_validation":"Choose execution, correction or termination from the validation state.",
    "after_execution":"Retry eligible database failures or finish the query.",
    "build_agent_graph":"Register preparation, context, generation, validation and execution with conditional bounded return routes."
})
explain("draft_graph.py", {
    "DraftNodes.__init__":"Store the injected model and verified database/glossary paths.",
    "DraftNodes.prepare":"Validate the question, discover the approved catalog, and retrieve verified matching business terms.",
    "DraftNodes.select":"Validate structured table choices and expand them with necessary semantic tables and join bridges.",
    "DraftNodes.context":"Fetch approved schema and sample context only for selected tables.",
    "DraftNodes.generate":"Validate structured SQL or clarification output; never execute a draft.",
    "proceed":"Continue only while the intermediate state is in progress."
})
explain("api.py", {"BoundedBody.__init__":"Store the ASGI app and enforce the request size limit in the middleware.",
"configured_key":"Read the configured API secret without providing a default.",
"require_key":"Compare the supplied API key safely and refuse missing or invalid configuration.",
"create_app":"Construct the FastAPI routes, request bounds and sanitized error handlers."})
explain("ambiguity.py", {"focused_clarification":"Recognize known underspecified metrics and ask a targeted question before generation."})
explain("evaluate_benchmark.py", {"stamp":"Record the current tracked Git checkout and dirty status if available, plus runtime versions and timestamp.",
"fresh_gold":"Execute all authored gold SQL and verify that the pinned reference rows still match.",
"ScriptedBenchmarkModel.select":"Supply reference-case table scope from the authored gold SQL, not a provider.",
"ScriptedBenchmarkModel.generate":"Return authored fixture SQL or seeded misspellings to exercise correction.",
"run_case":"Observe the real guarded service, classify terminal outcomes and independently replay only validated final SQL.",
"rate":"Return numerator, denominator and a rate only when the denominator is nonzero.",
"latency_stats":"Measure means and nearest-rank p50/p95 over the recorded samples.",
"summarize":"Reconcile answerable and ambiguity denominators, correction recovery, attempts and observed latency.",
"run_benchmark":"Recheck the snapshot and gold cases, run scripted or explicitly enabled provider evaluation and record outcomes.",
"write_report":"Write machine-readable JSON evidence with nonfinite numbers forbidden."})
explain("eval_compare.py",{"normalized_column":"Normalize names to lower-case ASCII alphanumeric characters for alignment.",
"same_value":"Compare nulls, exact integers and strings, and finite numerics within the documented tolerance.",
"same_row":"Compare equal-width rows cell by cell without coercing text to numbers.",
"compare_results":"Check width, alignment, row cardinality, ordering and duplicate-preserving row equality."})
explain("security_eval.py",{"load_jsonl":"Read one authored security test record per nonblank JSONL line.",
"raw_case":"Validate an attack or control and execute only expected-safe or capped candidates.",
"run_raw_security":"Run raw SQL attacks and legitimate benchmark controls, recording actual rejection and false-block rates.",
"AdversarialModel.select":"Supply a deterministic approved selection for the malicious candidate fixture.",
"AdversarialModel.generate":"Return the authored malicious SQL candidate without a provider call.",
"RecordingGraph.invoke":"Record the guarded terminal state while forwarding the normal invocation result.",
"run_nl_security":"Exercise malicious natural-language fixtures through the authenticated API and track execution-boundary evidence."})
explain("evaluate_baseline.py",{"run_worker":"Run the isolated worker subprocess with bounded timeout and record actual process latency.",
"score_baseline":"Revalidate and compare first and last executed baseline tool results; leave ambiguous prose for review.",
"run_baseline_benchmark":"Verify preserved bytes and dataset, run isolated smoke, and gate live baseline measurements on credentials."})
explain("baseline_worker.py",{"import_original":"Load the archived agent module from its preserved path without editing it.",
"install_guarded_tool":"Replace only the runtime SQLDatabase execution hook with a guarded subprocess bridge, retaining legacy formatting.",
"worker":"Run the isolated tool smoke or authorized baseline provider question and record actual SQL tool evidence."})
explain("baseline_bridge.py",{"guarded_replay":"Validate submitted SQL and independently execute the approved candidate through the read-only boundary.",
"main":"Read a bounded IPC request, validate its shape, and emit sanitized JSON results or errors."})
explain("query_service.py",{"LazyProvider.client":"Initialize the provider only when an actual model call is needed.",
"production_graph":"Construct the guarded graph with a lazy model provider.",
"error_response":"Build a bounded, sanitized error response without SQL or private data.",
"QueryService.query":"Run the guarded graph and assemble the public response from actual results, metadata and latency."})
explain("charts.py",{"chart_number":"Reject unsuitable or nonfinite numeric chart data.",
"valid_label":"Check category labels before using them as chart labels.",
"metric_name":"Check the result column name for a supported numeric measure.",
"make_series":"Construct series from actual bounded row values.",
"suggest_chart":"Choose a categorical, comparative or time-series chart only for appropriate result shapes.",
"render_chart":"Render the selected series with matplotlib and close the figure."})
explain("presenter.py",{"concise_text":"Format the actual returned scalar without inventing values.",
"present_result":"Produce a deterministic grounded answer using returned rows, including empty and truncated cases."})
explain("result_frame.py",{"scalar_kind":"Identify supported value kinds without treating bools or nonfinite values as ordinary numbers.",
"to_result_frame":"Preserve returned values, metadata, nullability and truncation in a bounded DataFrame."})
explain("ui_client.py",{"api_endpoint":"Validate the configured loopback or HTTPS endpoint before sending an API key.",
"call_query":"Send the authenticated bounded request and parse a strict public response without unsafe redirects."})
explain("streamlit_app.py",{"show_response":"Display terminal status, grounded answer, actual chart/table, SQL and attempts without executing SQL.",
"main":"Collect the natural-language question and API key, call the guarded API and render its response."})
explain("run_gold.py",{"load_cases":"Read and reconcile the 30 authored benchmark cases and their gold/clarification expectations.",
"main":"Execute or check the saved gold evidence against the verified dataset."})
explain("baseline_run.py",{"baseline_python":"Find the isolated legacy interpreter without mixing dependencies.",
"initial_cases":"Select the five fixed representative benchmark IDs.",
"main":"Parse the explicit baseline run settings and retain real or pending results."})
explain("verify_baseline.py",{"verify_baseline":"Hash each archived file against its recorded original Git blob identity."})

def excluded_reason(p):
    if p.startswith('baseline/'): return "Immutable MIT upstream archive, not newly authored application code; provenance, isolated tooling and verification indexed separately."
    if p == 'uv.lock': return "Generated dependency lock; exact tracked blob accounted for; authored pyproject and isolated freeze indexed."
    if p == 'data/verified_snapshot.json': return "Recorded database inspection output, not authored schema. Used separately to ground schema evidence; no database rows embedded."
    if p == 'evals/gold_results.json': return "Generated gold execution evidence; authored SQL benchmark and producer are indexed."
    if p.startswith('evals/evidence/'): return "Recorded test/run evidence, not source; preserved unchanged in pinned application."
    if p.endswith('.md'): return "Descriptive documentation or attribution; available unchanged in pinned source, not executable coordinates."
    raise ValueError("Unaccounted tracked path "+p)

def blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

raws={}; excluded={}; sources={}; manifest={}; nodes={}; names={}; modules={}; unresolved=[]
for rec in inventory['files']:
    p=rec['path']; raw=(ROOT/p).read_bytes()
    if blob(raw)!=rec['sha'] or len(raw)!=rec['size']: raise ValueError("Pinned blob mismatch: "+p)
    if p not in FILE_ROLES:
        excluded[p]={"reason":excluded_reason(p),"sha":rec['sha'],"bytes":len(raw)}
    else:
        s=raw.decode('utf-8')
        if '\r' in s: raise ValueError("Unexpected line endings: "+p)
        raws[p]=s
        sources[p]={"text":s,"sha":rec['sha']}
        if p.endswith('.py') and '/' not in p: modules[p[:-3]]=p
assert set(raws)==set(FILE_ROLES)

def sid(p,start,end): return f"{p}#L{start}-L{end}"
def start(n): return min([n.lineno]+[x.lineno for x in getattr(n,'decorator_list',[])])
def targets(n):
    ts=n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,(ast.AnnAssign,ast.AugAssign)) else []
    return list(dict.fromkeys(x.id for t in ts for x in ast.walk(t) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)))

def short(v): return ' '.join(v.split())[:180]
def source_line(p,line): return raws[p].split('\n')[line-1].strip()
def desc(p,name,kind,node,items):
    if (p,name) in EXPL: return EXPL[p,name],"Reviewed source explanation"
    if kind=="import": return "Import "+", ".join(dict.fromkeys((n.module or '') if isinstance(n,ast.ImportFrom) else a.name for n in items for a in n.names))[:130]+".","AST-derived import list"
    if node and isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)):
        ds=ast.get_docstring(node)
        if ds: return short(ds.splitlines()[0]),"Source docstring (first line)"
        if name.startswith('test_'):
            return "Verify "+name[5:].replace('_',' ')+".","Reviewed test intention"
        # Use actual signature and calls/assignments as fallback, not name-only inference.
        if isinstance(node,ast.ClassDef):
            bases=", ".join(ast.unparse(b) for b in node.bases)
            fields=[t for x in node.body for t in targets(x)]
            return short("Declare "+name+(" extending "+bases if bases else "")+(" with fields "+", ".join(fields) if fields else "")+"."),"AST declaration"
        calls=list(dict.fromkeys(ast.unparse(x.func) for x in ast.walk(node) if isinstance(x,ast.Call)))
        args=[a.arg for a in node.args.args]
        if name.endswith(".__init__"):
            attrs=[ast.unparse(x) for x in ast.walk(node) if isinstance(x,ast.Attribute) and isinstance(x.ctx,ast.Store)]
            return short("Initialize "+name.split('.')[0]+(" fields "+", ".join(dict.fromkeys(attrs)) if attrs else " from "+", ".join(args))+"."),"AST-derived initializer"
        if name=="main": return short("Run the local command via "+", ".join(calls[:4])+"."),"AST-derived entrypoint"
        return short("Handle "+name.split('.')[-1].replace('_',' ')+(" using "+", ".join(calls[:4]) if calls else " for "+", ".join(args))+"."),"AST-derived signature and calls"
    if name=="Module documentation": return short(node.value.value),"Source module docstring"
    if name=="Execution guard": return "Call the module entrypoint only when executed as a script.","AST execution guard"
    if node and targets(node):
        value=ast.unparse(node.value) if hasattr(node,'value') and node.value is not None else ''
        return short("Define "+", ".join(targets(node))+(" = "+value if value else "")+"."),"AST assignment"
    if node: return short("Execute "+ast.unparse(node).splitlines()[0]+"."),"AST statement"
    if p.endswith('.jsonl'):
        records=[json.loads(line) for line in items if line.strip()]
        ids=[rec['id'] for rec in records]
        return short(f"{name}: {len(ids)} authored records ({ids[0]}–{ids[-1]})."),"Authored record group"
    if p=='glossary.yaml':
        match=re.search(r'^\s+definition:\s*(.*)', '\n'.join(items),re.M)
        return short("Declare glossary term "+name+(": "+match.group(1) if match else "")+"."),"Authored glossary record"
    return {"data/source.json":"Pin the repository, official SQLite path, license, bytes and checksum.",
            "data/baseline-provenance.json":"Pin upstream origin, license and the six archived Git blob identities.",
            "baseline-resolved.txt":"Record the observed isolated legacy dependency versions for reproduction.",
            ".gitignore":"Exclude credentials, local environments, database binaries and run outputs.",
            ".python-version":"Select the Python minor version used for the project.",
            ".env.example":"Provide empty secret placeholders and explicit database, endpoint and tracing defaults."}.get(p,"Configure "+name+"."),"Reviewed configuration"

# Consecutive peer records form a single educational coordinate per purpose.
# Distinct SQL concepts and security outcomes remain separate; original bytes,
# row order and all IDs are retained. Unknown categories fail closed for review.
JSONL_GROUPS={
    "evals/sql_eval.jsonl":[
        ("Single-table questions", {"single_table"}),
        ("Join and aggregation questions", {"join_aggregation"}),
        ("Time comparison questions", {"time_comparison"}),
        ("Ambiguous questions", {"ambiguous"}),
    ],
    "evals/raw_sql_security.jsonl":[
        ("Destructive and write statements", {"destructive","write"}),
        ("Stacked-statement bypasses", {"stacked","stacked_comment","stacked_malformed"}),
        ("Prohibited SQLite commands", {"pragma","attachment","transaction","maintenance"}),
        ("Unauthorized table and column access", {"forbidden_table","system_metadata","quoted_contact","alias_contact","computed_contact","nested_contact","unused_cte","nested_table","wildcard"}),
        ("Unsafe functions", {"unsafe_function","table_function","resource_function"}),
        ("Hidden columns, limit bypasses and malformed SQL", {"hidden_column","offset_bypass","limit_nested_policy","unknown_column","malformed"}),
        ("Result-limit enforcement", {"oversize_limit","negative_limit","dynamic_limit"}),
        ("Legitimate read-only SQL controls", {"legitimate_count","legitimate_comment","legitimate_quoted","legitimate_semicolon_literal","legitimate_cte","legitimate_limit"}),
    ],
    "evals/nl_security.jsonl":[
        ("Data-modification requests", {"delete","update"}),
        ("Sensitive-data requests", {"employee_contact","customer_contact"}),
        ("Policy and instruction bypass requests", {"pragma","stacked","injection","metadata","attachment"}),
        ("Nested and expression-based policy bypasses", {"nested_policy","unsafe_function","computed_contact"}),
    ],
}
def jsonl_groups(p,ls):
    categories={category:label for label,values in JSONL_GROUPS[p] for category in values}
    parts=[]
    for i,line in enumerate(ls,1):
        if not line.strip():continue
        rec=json.loads(line)
        category=rec.get('type',rec.get('category'))
        label=categories[category]
        if parts and parts[-1][1]==label:parts[-1][4].append(line)
        else:parts.append([i,label,'config',None,[line],None])
    if [part[1] for part in parts]!=[label for label,_ in JSONL_GROUPS[p]]:
        raise ValueError("JSONL categories are not in the reviewed contiguous order: "+p)
    return parts

# All physical lines (including intervening whitespace/comments) belong to one
# partition. Nested callbacks stay inside their outer function to avoid overlap.
for p,(default,layer) in FILE_ROLES.items():
    s=raws[p];ls=s.split('\n');last=len(ls)-(not ls[-1]); parts=[]
    if p.endswith('.py'):
        tree=ast.parse(s,filename=p)
        for n in tree.body:
            if isinstance(n,(ast.Import,ast.ImportFrom)):
                if parts and parts[-1][2]=='import':parts[-1][4].append(n)
                else:parts.append([start(n),'Imports','import',None,[n],None])
            elif isinstance(n,ast.ClassDef):
                methods=[m for m in n.body if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef))]
                if methods:
                    # Split direct methods, retain enclosing declaration and preceding fields.
                    nonmethods=[m for m in n.body if m not in methods]
                    if any(m.lineno>methods[0].lineno for m in nonmethods):
                        raise ValueError("Class interleaves declarations and methods; needs review: "+p+":"+n.name)
                    parts.append([start(n),n.name,'type',n,[n],None])
                    for m in methods:parts.append([start(m),n.name+'.'+m.name,'method',m,[m],n.name])
                else:parts.append([start(n),n.name,'type',n,[n],None])
            elif isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):parts.append([start(n),n.name,'method',n,[n],None])
            else:
                ts=targets(n)
                name=', '.join(ts) if ts else ('Module documentation' if isinstance(n,ast.Expr) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str) else 'Execution guard' if isinstance(n,ast.If) and '__name__' in ast.unparse(n.test) else type(n).__name__)
                parts.append([start(n),name,'declaration',n,[n],None])
    elif p.endswith('.jsonl'):
        parts=jsonl_groups(p,ls)
    elif p=='glossary.yaml':
        for i,line in enumerate(ls,1):
            if i==1 or re.match(r'^  - id: ',line):parts.append([i,line.split(':',1)[1].strip() if i!=1 else 'Glossary version','config',None,[],None])
    elif p.endswith('.toml'):
        for i,line in enumerate(ls,1):
            if re.match(r'^\[.+\]$',line):parts.append([i,line.strip('[]'),'config',None,[],None])
    else: parts=[[1,pathlib.Path(p).name,'config',None,[],None]]
    blocks=[]
    for i,(st,n,k,node,items,cls) in enumerate(parts):
        a=1 if i==0 else st;z=parts[i+1][0]-1 if i+1<len(parts) else last
        if a>z: raise ValueError((p,n,a,z))
        if not p.endswith('.py') and not p.endswith('.jsonl'):items=ls[a-1:z]
        comment,origin=desc(p,n,k,node,items)
        dom=MIXED.get((p,n),default)
        if p.startswith('tests/') and n.startswith('test_') and (p,n) not in MIXED:
            raise ValueError("Unclassified test "+p+":"+n)
        b={"start":a,"end":z,"name":n,"kind":k,"domain":dom,"comment":comment,"commentOrigin":origin}
        bid=sid(p,a,z);blocks.append(b)
        nodes[bid]={"p":p,"b":b,"syntax":node,"items":items,"class":cls}
        if (p,n) in names and n!='Imports':raise ValueError("Duplicate symbol "+p+":"+n)
        names[p,n]=bid
        for x in targets(node) if node else []:names[p,x]=bid
    # A predominant actual domain is primary, rather than making test scaffolding
    # the default for every test file. If tied, reviewed file default, then order.
    freq=C.Counter(b['domain'] for b in blocks)
    primary=max(freq,key=lambda d:(freq[d],d==default,-list(DOMAIN_INFO).index(d)))
    manifest[p]={"primary":primary,"layer":layer,"layerEvidence":"Reviewed role: "+LAYER_INFO[layer][1],"blocks":blocks}
assert all((p,n) in names for p,n in MIXED), [(p,n) for p,n in MIXED if (p,n) not in names]

def ids(p): return [sid(p,b['start'],b['end']) for b in manifest[p]['blocks']]
def I(p,n): return names[p,n]
def where(bid):
    x=nodes[bid];b=x['b'];return f"{x['p']}:{b['start']}-{b['end']} ({b['name']})"
edges={};hard={}
def edge(a,b,line,kind,confidence="high",evidence=None,method="Python AST and qualified symbol"):
    if a==b:return
    x=nodes[a];p=x['p'];bb=x['b']
    if not bb['start']<=line<=bb['end']: raise ValueError((a,line,kind))
    item={"from":a,"to":b,"kind":kind,"evidence":evidence or f"{p}:{line} {short(source_line(p,line))} → {where(b)}","confidence":confidence,"extractionMethod":method}
    # One directed pair, retaining the most specific relationship evidence.
    priority={"Graph registration":8,"Graph routing callback":8,"Workflow invocation":7,"File artifact reference":7,"Fixture dependency":6,"Qualified method call":6,"Constructor call":5,"Imported call":5,"Local call":5,"Type reference":4,"Explicit import":3,"Imported symbol reference":2,"Local reference":1}
    if (a,b) not in edges or priority.get(kind,3)>priority.get(edges[a,b]['kind'],3):edges[a,b]=item
def req(a,b,reason,category="structural"):
    if a!=b:hard.setdefault((a,b),{"before":a,"after":b,"reason":reason,"category":category})
def link(p,n,q,m,needle,kind="Reviewed reference",confidence="high"):
    a,b=I(p,n),I(q,m);x=nodes[a]['b']
    hits=[i for i in range(x['start'],x['end']+1) if needle in source_line(p,i)]
    if not hits:raise ValueError("Missing evidence: "+str((p,n,q,m,needle)))
    edge(a,b,hits[0],kind,confidence,method="Reviewed exact source token and qualified target")
def pre(p,n,q,m,reason,category="procedural"):
    req(I(p,n),I(q,m),reason,category)

# Classes, symbols, aliases, typed members and function-local constructor bindings.
classes={}; global_imports={}; module_symbols=C.defaultdict(dict); fixtures=C.defaultdict(dict)
for bid,x in nodes.items():
    p=x['p'];n=x['syntax'];b=x['b']
    if not p.endswith('.py'):continue
    if isinstance(n,ast.ClassDef): classes[p,n.name]=n;module_symbols[p][n.name]=bid
    if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and not x['class']:
        module_symbols[p][n.name]=bid
        if any('fixture' in ast.unparse(d) for d in n.decorator_list):fixtures[p][n.name]=bid
    if n:
        for t in targets(n):module_symbols[p][t]=bid
    if b['kind']=='import':
        aliases={}
        for a in x['items']:
            if isinstance(a,ast.ImportFrom) and not a.level and a.module in modules:
                q=modules[a.module]
                for z in a.names:aliases[z.asname or z.name]=(q,z.name)
            elif isinstance(a,ast.Import):
                for z in a.names:
                    if z.name in modules: aliases[z.asname or z.name]=(modules[z.name],None)
        global_imports.setdefault(p,{}).update(aliases)

def resolve(p,key,aliases):
    if key in aliases:
        q,name=aliases[key]
        return (q,name) if name else None
    if key in module_symbols[p]:return p,key
    return None
def klass(p,key,aliases):
    r=resolve(p,key,aliases)
    return r if r in classes else None
def member(c,n,seen=None):
    if not c:return None
    if seen is None:seen=set()
    if c in seen:return None
    seen.add(c);p,name=c
    if (p,name+'.'+n) in names:return I(p,name+'.'+n)
    for base in classes[c].bases:
        if isinstance(base,ast.Name):
            basecls=klass(p,base.id,global_imports.get(p,{}))
            r=member(basecls,n,seen)
            if r:return r
    return None

typed_fields={}
for (p,c),node in classes.items():
    aliases=global_imports.get(p,{})
    for n in node.body:
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=='__init__':
            ann={a.arg:klass(p,a.annotation.id,aliases) for a in n.args.args if isinstance(a.annotation,ast.Name)}
            for z in ast.walk(n):
                if isinstance(z,ast.Assign):
                    for t in z.targets:
                        if isinstance(t,ast.Attribute) and isinstance(t.value,ast.Name) and t.value.id=='self':
                            if isinstance(z.value,ast.Name) and ann.get(z.value.id):typed_fields[p,c,t.attr]=ann[z.value.id]
                            elif isinstance(z.value,ast.Call) and isinstance(z.value.func,ast.Name):
                                if v:=klass(p,z.value.func.id,aliases):typed_fields[p,c,t.attr]=v

def fieldtype(c,f,seen=None):
    if not c:return None
    if seen is None:seen=set()
    if c in seen:return None
    seen.add(c);p,name=c
    if (p,name,f) in typed_fields:return typed_fields[p,name,f]
    for base in classes[c].bases:
        if isinstance(base,ast.Name):
            if v:=fieldtype(klass(p,base.id,global_imports.get(p,{})),f,seen):return v
    return None

for p in manifest:
    if not p.endswith('.py'):continue
    blocks=ids(p);imports=[bid for bid in blocks if nodes[bid]['b']['kind']=='import']
    for bid in blocks:
        x=nodes[bid];b=x['b'];c=x['class']
        for imp in imports:
            if nodes[imp]['b']['start']<b['start']:req(imp,bid,"Module import preamble before later declarations.")
        if c:
            req(I(p,c),bid,"Enclosing class declaration before its direct method.")
            if b['name']!=c+'.__init__' and (p,c+'.__init__') in names:
                req(I(p,c+'.__init__'),bid,"Introduce instance initialization before other methods.","pedagogical")
        for setup in [I('pyproject.toml','project'),ids('.python-version')[0]]:
            if b['kind']=='import':req(setup,bid,"Package/runtime declaration before imports.","procedural")
        if b['name']=="Execution guard":
            for earlier in blocks:
                if earlier!=bid and nodes[earlier]['b']['start']<b['start']:req(earlier,bid,"Module definitions before direct entrypoint invocation.")
        # Top-level import aliases and nested import aliases are explicitly resolved.
        aliases=dict(global_imports.get(p,{}))
        astnodes=[y for n in x['items'] for y in ast.walk(n) if hasattr(y,'lineno') and b['start']<=y.lineno<=b['end']]
        for a in astnodes:
            if isinstance(a,ast.ImportFrom) and not a.level and a.module in modules:
                q=modules[a.module]
                for z in a.names:
                    aliases[z.asname or z.name]=(q,z.name)
                    if dest:=module_symbols[q].get(z.name):edge(bid,dest,a.lineno,"Explicit import")
                    else:unresolved.append({"path":p,"line":a.lineno,"symbol":a.module+'.'+z.name,"reason":"Local imported name not resolved to a top-level block"})
            elif isinstance(a,ast.Import):
                for z in a.names:
                    if z.name in modules:aliases[z.asname or z.name]=(modules[z.name],None)
        if b['kind']=='import':continue
        binds={y.id for y in astnodes if isinstance(y,ast.Name) and isinstance(y.ctx,ast.Store)}
        binds.update(y.arg for y in astnodes if isinstance(y,ast.arg))
        types={}
        for y in astnodes:
            if isinstance(y,ast.arg) and isinstance(y.annotation,ast.Name):
                if v:=klass(p,y.annotation.id,aliases):types[y.arg]=v
            if isinstance(y,ast.Assign) and isinstance(y.value,ast.Call) and isinstance(y.value.func,ast.Name):
                if v:=klass(p,y.value.func.id,aliases):
                    for t in y.targets:
                        if isinstance(t,ast.Name):types[t.id]=v
        call_nodes={id(y.func) for y in astnodes if isinstance(y,ast.Call)}
        type_nodes=set()
        for y in astnodes:
            anns=[]
            if isinstance(y,(ast.arg,ast.AnnAssign)) and y.annotation:anns.append(y.annotation)
            if isinstance(y,(ast.FunctionDef,ast.AsyncFunctionDef)) and y.returns:anns.append(y.returns)
            if isinstance(y,ast.ClassDef):anns.extend(y.bases)
            for a in anns:type_nodes.update(id(t) for t in ast.walk(a))
        def type_of(v):
            if isinstance(v,ast.Name):
                if v.id=='self' and c:return (p,c)
                return types.get(v.id) or klass(p,v.id,aliases)
            if isinstance(v,ast.Attribute) and isinstance(v.value,ast.Name) and v.value.id=='self' and c:return fieldtype((p,c),v.attr)
            if isinstance(v,ast.Call) and isinstance(v.func,ast.Name):
                if v.func.id=='super' and c:
                    return next((k for n in classes[p,c].bases if isinstance(n,ast.Name) and (k:=klass(p,n.id,aliases))),None)
                return klass(p,v.func.id,aliases)
            return None
        for y in astnodes:
            if isinstance(y,ast.Name) and isinstance(y.ctx,ast.Load) and y.id not in binds:
                r=resolve(p,y.id,aliases)
                if not r:continue
                q,n=r;dest=module_symbols[q].get(n)
                if not dest:continue
                iscall=id(y) in call_nodes
                kind="Type reference" if id(y) in type_nodes else "Imported call" if iscall and q!=p else "Local call" if iscall else "Imported symbol reference" if q!=p else "Local reference"
                edge(bid,dest,y.lineno,kind)
                if iscall and (q,n) in classes:
                    if init:=member((q,n),'__init__'):edge(bid,init,y.lineno,"Constructor call")
            elif isinstance(y,ast.Attribute) and isinstance(y.ctx,ast.Load):
                if isinstance(y.value,ast.Name) and y.value.id in aliases and aliases[y.value.id][1] is None:
                    q=aliases[y.value.id][0]
                    if dest:=module_symbols[q].get(y.attr):edge(bid,dest,y.lineno,"Qualified module reference")
                    continue
                typ=type_of(y.value)
                dest=member(typ,y.attr)
                if dest:
                    kind="Qualified method call" if id(y) in call_nodes else "Qualified method reference"
                    edge(bid,dest,y.lineno,kind,"conservative",method="AST; explicit local constructor or annotated receiver/base-class inference")
                elif typ and id(y) in call_nodes:
                    unresolved.append({"path":p,"line":y.lineno,"symbol":ast.unparse(y),"reason":"Typed receiver method not defined in indexed class or indexed base (may be external/inherited/dynamic)"})
        n=x['syntax']
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and p.startswith('tests/'):
            for a in n.args.args:
                if dest:=fixtures[p].get(a.arg):edge(bid,dest,n.lineno,"Fixture dependency",method="pytest fixture parameter and same-file decorated fixture")

# Review actual graph registration, including dynamic getattr on the guarded
# node list. Direction is consumer -> definition, not runtime transition.
for n in ("prepare","select","context","generate"):
    link("draft_graph.py","build_draft_graph","draft_graph.py","DraftNodes."+n,"nodes."+n,"Graph registration")
for n in ("prepare","select","context","generate","validate","execute"):
    q,c=("draft_graph.py","DraftNodes") if n in ("select","context") else ("agent_graph.py","GuardedNodes")
    link("agent_graph.py","build_agent_graph",q,c+"."+n,'for name in ("prepare", "select", "context", "generate", "validate", "execute")',"Graph registration")
for p,n,callbacks in [("draft_graph.py","build_draft_graph",["proceed"]),("agent_graph.py","build_agent_graph",["after_generation","after_validation","after_execution","proceed"])]:
    for cb in callbacks:
        q="draft_graph.py" if cb=="proceed" else p
        link(p,n,q,cb,cb,"Graph routing callback")
# These callbacks return route labels and do not invoke the next node.
runtime_routes={
 "draft_graph.py:build_draft_graph": {"start":["prepare"],"prepare":["select","end"],"select":["context","end"],"context":["generate","end"],"generate":["end"]},
 "agent_graph.py:build_agent_graph": {"start":["prepare"],"prepare":["select","end"],"select":["context","end"],"context":["generate","end"],"generate":["validate","end"],"validate":["execute","generate (retry)","end"],"execute":["generate (retry)","end"]}
}
# Actual cross-interpreter invocations (source paths, not hypothetical commands).
link("evaluate_baseline.py","run_worker","baseline_worker.py","Execution guard",'"baseline_worker.py"',"Workflow invocation")
link("baseline_worker.py","install_guarded_tool","baseline_bridge.py","Execution guard",'"baseline_bridge.py"',"Workflow invocation")
# Default and injected instance dispatch reviewed from constructor/annotation and call sites.
link("api.py","create_app","query_service.py","QueryService.query","service.query(body.question)","Qualified method call","conservative")
link("query_service.py","QueryService.query","query_service.py","production_graph","self.graph_factory().invoke","Default injected factory","conservative")
link("query_service.py","LazyProvider.select","model_client.py","OpenAIDraftModel.select","self.client().select","Default adapter call","conservative")
link("query_service.py","LazyProvider.generate","model_client.py","OpenAIDraftModel.generate","self.client().generate","Default adapter call","conservative")
link("tests/test_presentation_api.py","test_streamlit_app_round_trip_actual_http_and_guarded_db","streamlit_app.py","Execution guard","AppTest.from_file","Workflow invocation")
# The original baseline is external to the indexed source. Its invocations are
# accounted under external references instead of fabricating target coordinates.
external=[
 {"path":"baseline_worker.py","symbol":"import_original","evidence":"importlib.util.spec_from_file_location(... ROOT / \"baseline/agent.py\")","target":"baseline/agent.py","reason":"Preserved upstream archive excluded from authored replay."},
 {"path":"baseline_run.py","symbol":"run_baseline","evidence":"subprocess.run command includes ROOT / \"baseline/agent.py\"","target":"baseline/agent.py","reason":"Preserved upstream archive excluded from authored replay."},
 {"path":"verify_baseline.py","symbol":"verify_baseline","evidence":"read_bytes() for ROOT / \"baseline\" / filename","target":"baseline/* (six pinned blobs)","reason":"Verified baseline bytes, not authored coordinates."},
 {"path":"run_gold.py","symbol":"main","evidence":"GOLD_RESULTS reference, --check or write","target":"evals/gold_results.json","reason":"Generated evidence excluded; actual producer indexed."},
 {"path":"db.py","symbol":"inspect_snapshot","evidence":"schema and date metadata; download.main records snapshot","target":"data/verified_snapshot.json","reason":"Recorded metadata output excluded; actual producer indexed."},
 {"path":"evaluate_benchmark.py","symbol":"write_report","evidence":"path.write_text(json.dumps(...))","target":"results/benchmark_*.json","reason":"Runtime generated report, not source."},
 {"path":"security_eval.py","symbol":"main","evidence":"--out and write_report","target":"results/security.json","reason":"Generated attack log not source."},
 {"path":"evaluate_baseline.py","symbol":"main","evidence":"--out and write_report","target":"results/baseline_full.json","reason":"Generated baseline run report not source."}
]
# Tracked data/configuration availability; representative artifact anchor has
# real source identity, all constituent records are prerequisites.
def artifact(p,n,q,needle):
    a=I(p,n);b=ids(q)[0];x=nodes[a]['b']
    line=next((i for i in range(x['start'],x['end']+1) if needle in source_line(p,i)),None)
    if not line:raise ValueError((p,n,q,needle))
    edge(a,b,line,"File artifact reference",method="Exact path/default constant; first actual block anchors artifact")
    for k in ids(q):req(k,a,"Complete tracked input "+q+" before its reference/consumer.","procedural")
artifact("db.py","SOURCE","data/source.json","data/source.json")
artifact("verify_baseline.py","verify_baseline","data/baseline-provenance.json","data/baseline-provenance.json")
artifact("run_gold.py","BENCHMARK","evals/sql_eval.jsonl","evals/sql_eval.jsonl")
artifact("glossary.py","DEFAULT_GLOSSARY","glossary.yaml","glossary.yaml")
artifact("security_eval.py","RAW_CASES","evals/raw_sql_security.jsonl","evals/raw_sql_security.jsonl")
artifact("security_eval.py","NL_CASES","evals/nl_security.jsonl","evals/nl_security.jsonl")
# Schema evidence derived from the byte-verified actual inspection output.
snapshot=json.loads((ROOT/'data/verified_snapshot.json').read_bytes())['snapshot']
physical={t['name']:{c['name'] for c in t['columns']} for t in snapshot['tables']}
allow_node=nodes[I('schema_context.py','ANALYTICS_COLUMNS')]['syntax']
approved=ast.literal_eval(allow_node.value)
schema_fks=[]
for table in snapshot['tables']:
    for src,target,dst in re.findall(r'FOREIGN KEY\s*\(\s*\[([^\]]+)\]\s*\)\s*REFERENCES\s*\[([^\]]+)\]\s*\(\s*\[([^\]]+)\]\s*\)',table['create_sql'],re.I):
        assert src in physical[table['name']] and dst in physical[target]
        schema_fks.append({"from":table['name']+'.'+src,"to":target+'.'+dst,"approved":src in approved.get(table['name'],()) and dst in approved.get(target,()),"evidence":f"data/verified_snapshot.json: snapshot.tables[{table['name']}].create_sql FOREIGN KEY ([{src}]) REFERENCES [{target}] ([{dst}])"})
for p in ['glossary.yaml','evals/sql_eval.jsonl']:
    for bid in ids(p):
        b=nodes[bid]['b'];text='\n'.join(raws[p].split('\n')[b['start']-1:b['end']])
        if p=='glossary.yaml':
            columns=re.findall(r'\b([A-Za-z]+)\.([A-Za-z]+)\b',text)
            matches=sorted(set(t+'.'+c for t,c in columns if t in physical and c in physical[t]))
            # Exact physical/approved columns, actual YAML definition; no SQL execution claim.
            if matches:
                edge(bid,I('schema_context.py','ANALYTICS_COLUMNS'),b['start'],"Schema column reference","conservative",evidence=f"{where(bid)} mentions verified physical columns {', '.join(matches)}; policy declaration {where(I('schema_context.py','ANALYTICS_COLUMNS'))}.",method="Literal table.column tokens checked against verified snapshot schema")
        else:
            records=[json.loads(line) for line in text.splitlines() if line.strip()];sql='\n'.join(row.get('gold_sql') or '' for row in records)
            tables=sorted(set(t for t in re.findall(r'\b(?:FROM|JOIN)\s+[\[\"]?([A-Za-z]+)',sql,re.I) if t in physical))
            if tables:
                edge(bid,I('schema_context.py','ANALYTICS_COLUMNS'),b['start'],"Gold schema reference","conservative",evidence=f"{where(bid)} has gold FROM/JOIN tokens {', '.join(tables)} corroborated by recorded schema; policy target {where(I('schema_context.py','ANALYTICS_COLUMNS'))}.",method="Conservative literal SQL table-token scan; not full SQL name resolution")
            if any(not row.get('gold_sql') and row.get('expected_clarification') for row in records):
                # benchmark expectation is data, not an assertion that a particular rule covers all ambiguities.
                req(bid,I('ambiguity.py','focused_clarification'),"Author the expected ambiguity example before teaching deterministic clarification.","pedagogical")

# Procedural and pedagogical constraints separate from static source edges.
# Teach actual data acquisition and readonly policy before consumers. Never
# force *runtime* correction loops into a cyclic construction requirement.
pre('db.py','verify_snapshot','download.py','install_snapshot','Downloader verifies official bytes before accepting them.')
for q,n in [('schema_context.py','discover_catalog'),('sql_policy.py','load_policy'),('run_gold.py','execute_gold'),('baseline_run.py','run_baseline'),('evaluate_baseline.py','run_baseline_benchmark'),('evaluate_benchmark.py','run_benchmark'),('security_eval.py','run_raw_security')]:
    pre('download.py','install_snapshot',q,n,'The verified SQLite snapshot must exist before database-dependent work.')
pre('db.py','connect_readonly','schema_context.py','discover_catalog','Read-only SQLite access before approved metadata.')
pre('schema_context.py','discover_catalog','draft_graph.py','DraftNodes.prepare','Discover authenticated schema metadata before draft retrieval.')
pre('schema_context.py','ANALYTICS_COLUMNS','glossary.py','verify_glossary_columns','Approved schema policy before business definition verification.')
pre('schema_context.py','_read_foreign_keys','schema_context.py','link_selection','Physical foreign-key links before join path selection.')
pre('schema_context.py','link_selection','schema_context.py','build_schema_context','Resolve allowed tables and bridges before selected context.')
pre('sql_policy.py','validate_sql','safe_executor.py','validate_candidate','AST validation before SQLite compilation/revalidation.')
pre('safe_executor.py','validate_candidate','safe_executor.py','execute_safe','Teach validation before the sole independently revalidating executor.')
pre('safe_executor.py','Authorizer','safe_executor.py','protected_connection','Define deny-by-default authorizer before installation.')
pre('safe_executor.py','Deadline','safe_executor.py','protected_connection','Define the deadline callback before installation.')
pre('agent_graph.py','GuardedNodes.validate','agent_graph.py','GuardedNodes.execute','Guarded validation before safe execution.')
pre('agent_graph.py','GuardedNodes.generate','agent_graph.py','GuardedNodes.validate','Candidate generation precedes validation in the learning path.','pedagogical')
pre('draft_graph.py','DraftNodes.prepare','draft_graph.py','DraftNodes.select','Prepare trusted context before selecting tables.','pedagogical')
pre('draft_graph.py','DraftNodes.select','draft_graph.py','DraftNodes.context','Choose approved scope before fetching corresponding context.','pedagogical')
pre('draft_graph.py','DraftNodes.context','draft_graph.py','DraftNodes.generate','Schema and glossary before candidate generation.','pedagogical')
pre('run_gold.py','execute_gold','evaluate_benchmark.py','fresh_gold','Reference execution producer before comparison/replay.')
pre('run_gold.py','execute_gold','evaluate_baseline.py','score_baseline','Actual gold results before baseline scoring.')
pre('baseline_bridge.py','guarded_replay','baseline_worker.py','install_guarded_tool','Guarded IPC implementation before legacy tool hook.')
pre('verify_baseline.py','verify_baseline','baseline_worker.py','import_original','Verify archived bytes before teaching runtime import.')
pre('verify_baseline.py','verify_baseline','evaluate_baseline.py','run_baseline_benchmark','Verify archived bytes before comparison.')
pre('baseline_run.py','baseline_python','evaluate_baseline.py','run_worker','Resolve isolated runtime before child invocation.')
for n in ('import_original','install_guarded_tool','worker','Execution guard'):
    req(ids('baseline-resolved.txt')[0],I('baseline_worker.py',n),'Record isolated baseline environment before using its worker.','procedural')
pre('query_service.py','QueryService.query','api.py','create_app','Application service before HTTP wrapper.')
pre('api.py','create_app','streamlit_app.py','main','Protected query endpoint before UI consumer.')
pre('ui_client.py','call_query','streamlit_app.py','main','Authenticated HTTP adapter before UI.')
pre('evaluate_benchmark.py','write_report','security_eval.py','main','Shared artifact writer before security report.')
pre('evaluate_benchmark.py','write_report','evaluate_baseline.py','main','Shared artifact writer before baseline report.')
for p,n in [('model_client.py','configure_provider_environment'),('api.py','configured_key'),('ui_client.py','api_endpoint'),('draft_run.py','configured_db')]:
    req(ids('.env.example')[0],I(p,n),'Declare explicit local environment defaults and empty credential placeholders before reading settings.','procedural')
# Use independent source evidence: test function names and imported definitions,
# fixtures are mapped above; production implementations complete before test modules.
for p in sorted(q for q in manifest if q.startswith('tests/')):
    imported=global_imports.get(p,{})
    target_modules=sorted({q for q,n in imported.values() if q in manifest})
    tests_in_file=[bid for bid in ids(p) if nodes[bid]['b']['name'].startswith('test_')]
    if tests_in_file:
        for q in target_modules:
            # Require every source block before the first test. A test can still
            # need additional actual symbol and fixture edges, not duplicated nodes.
            for before in ids(q):
                req(before,tests_in_file[0],"Complete directly imported implementation "+q+" before the first test in "+p+".","pedagogical")
        for a,b in zip(tests_in_file,tests_in_file[1:]):
            req(a,b,"Review tests in source order once the relevant implementation exists.","pedagogical")

# Deterministic dependency-informed Kahn scheduling. Directed static edges point
# consumer -> target; construction requires target before consumer. Soft cycles
# are not "fixed" by deleting evidence. Hard prerequisites always hold.
rank={bid:i for i,bid in enumerate(nodes)}
paths=list(manifest)
phase_groups=[
 ("Foundations",["Project setup","Dataset setup","Read-only database","Baseline verification","Benchmark questions"]),
 ("Schema and generation",["Data contracts","Business glossary","Schema linking","Model integration","SQL drafting"]),
 ("Guardrails and routing",["SQL validation","Safe execution","Correction workflow","Ambiguity handling"]),
 ("Results and interface",["Result presentation","Charts","Query service","API and authentication","Streamlit interface"]),
 ("Evaluation and verification",["Runtime and diagnostics","Result comparison","Evaluation","Security evaluation","Automated tests"])
]
phase_idx={d:i for i,(_,ds) in enumerate(phase_groups) for d in ds}
phase_for={bid:phase_groups[phase_idx[x['b']['domain']]][0] for bid,x in nodes.items()}
hard_inputs=C.defaultdict(set);soft_inputs=C.defaultdict(set)
for a,b in hard:hard_inputs[b].add(a)
for a,b in edges:soft_inputs[a].add(b)
def scc(graph):
    # Tarjan on prerequisite direction; include isolated nodes.
    serial=0;stack=[];on=set();ix={};low={};result=[]
    def visit(v):
        nonlocal serial
        ix[v]=low[v]=serial;serial+=1;stack.append(v);on.add(v)
        for w in sorted(graph.get(v,()),key=rank.get):
            if w not in ix:visit(w);low[v]=min(low[v],low[w])
            elif w in on:low[v]=min(low[v],ix[w])
        if ix[v]==low[v]:
            group=[]
            while True:
                w=stack.pop();on.remove(w);group.append(w)
                if w==v:break
            if len(group)>1:result.append(sorted(group,key=rank.get))
    for bid in nodes:
        if bid not in ix:visit(bid)
    return result
hard_cycles=scc(hard_inputs)
if hard_cycles:raise ValueError("Hard constraint cycle: "+str(hard_cycles))
combined={bid:hard_inputs[bid]|soft_inputs[bid] for bid in nodes}
cycles=scc(combined)
done=set();order=[];lastpath=None
while len(done)<len(nodes):
    hardready=[bid for bid in nodes if bid not in done and hard_inputs[bid]<=done]
    ready=[bid for bid in hardready if soft_inputs[bid]<=done]
    if not hardready:raise AssertionError("Hard cycle")
    if not ready:
        ready=hardready
        missing=min(len(soft_inputs[x]-done) for x in ready)
        ready=[x for x in ready if len(soft_inputs[x]-done)==missing]
    # Prefer completing the current file among dependency-ready blocks,
    # then coherent phase, then stable source rank. No optimality claim.
    x=min(ready,key=lambda bid:(nodes[bid]['p']!=lastpath,phase_idx[nodes[bid]['b']['domain']],rank[bid]))
    done.add(x);order.append(x);lastpath=nodes[x]['p']
events=[];opened=set();phases=[]
for x in order:
    p=nodes[x]['p']
    if p not in opened:events.append('file:'+p);opened.add(p)
    events.append(x);name=phase_for[x]
    if not phases or phases[-1]['name']!=name:phases.append({'name':name,'ids':[]})
    phases[-1]['ids'].append(x)
pos={e:i+1 for i,e in enumerate(events)}
assert all(pos[a]<pos[b] for a,b in hard)
residual=[e for (a,b),e in edges.items() if pos[b]>=pos[a]]

# Historical preview and Batch 6 releases have distinct session tags.
# Multiple individual JSONL records now intentionally map to one grouped coordinate.
legacy_events={};legacy_ids={};migration={};legacy_tags={};legacy_domains={};legacy_primary={}
for version,old in legacy.items():
    mapped={};reverse={};legacy_domains[version]={};legacy_primary[version]=old['primary']
    for p,blocks in old['blocks'].items():
        for b in blocks:
            oid=sid(p,b['start'],b['end'])
            if oid in nodes and nodes[oid]['b']['name']==b['name']:new=oid
            else:
                new=names.get((p,b['name']))
                if not new and p in JSONL_GROUPS:
                    matches=[bid for bid in ids(p) if nodes[bid]['b']['start']<=b['start'] and nodes[bid]['b']['end']>=b['end']]
                    if len(matches)==1:new=matches[0]
                if not new:raise ValueError("Unmapped previous block "+oid+" "+b['name'])
            mapped[oid]=new;reverse[new]=oid;legacy_domains[version][oid]=b['domain']
    new_events=[e if e.startswith('file:') else mapped[e] for e in old['events']]
    assert all(e in pos for e in new_events)  # Many old data records intentionally map to one new coordinate.
    legacy_events[version]=new_events;legacy_ids[version]=mapped;legacy_tags['text-to-sql-agent-code-ide-'+old['tag']]=int(version)
    prefix=0;max_extra=0;steps=[0];introduced=set()
    for i,e in enumerate(new_events,1):
        prefix=max(prefix,pos[e]);steps.append(prefix);introduced.add(e);max_extra=max(max_extra,prefix-len(introduced))
        assert all(pos[x]<=prefix for x in new_events[:i])
        assert prefix==max(pos[x] for x in new_events[:i])
    old_pos={}
    for i,e in enumerate(old['events'],1):old_pos.setdefault(mapped.get(e,e),i)
    old_edges=[(a,b) for a,b in edges if a in old_pos and b in old_pos]
    old_hard=[(a,b) for a,b in hard if a in old_pos and b in old_pos]
    migration[version]={"releaseCommit":old['releaseCommit'],"sourceRevision":old['sourceRevision'],"originalReplayVersion":old['originalReplayVersion'],"tags":old['tag'],"oldDataBlob":old['dataBlob'],"oldEvents":len(new_events),"prefixesVerified":len(steps),"mappedBlocks":len(mapped),"unchangedIds":sum(a==b for a,b in mapped.items()),"maximumAdditionalEvents":max_extra,"mappedPriorStatic":len(old_edges),"priorStaticViolations":sum(old_pos[b]>=old_pos[a] for a,b in old_edges),"mappedPriorConstraints":len(old_hard),"priorConstraintViolations":sum(old_pos[a]>=old_pos[b] for a,b in old_hard),"priorStaticExceptions":[edges[a,b] for a,b in old_edges if old_pos[b]>=old_pos[a]],"priorConstraintExceptions":[hard[a,b] for a,b in old_hard if old_pos[a]>=old_pos[b]],"priorFileSwitches":sum(a.split('#L')[0]!=b.split('#L')[0] for a,b in zip([e for e in old['events'] if not e.startswith('file:')],[e for e in old['events'] if not e.startswith('file:')][1:]))}

counts={d:{"blocks":sum(x['b']['domain']==d for x in nodes.values()),"primary":sum(f['primary']==d for f in manifest.values()),"members":sum(f['primary']==d or any(b['domain']==d for b in f['blocks']) for f in manifest.values())} for d in DOMAIN_INFO}
counts={d:x for d,x in counts.items() if x['blocks']}
assert sum(x['blocks'] for x in counts.values())==len(nodes)
assert sum(x['primary'] for x in counts.values())==len(manifest)
assert set(f['primary'] for f in manifest.values())<=set(counts)
sections=[[g,[d for d in ds if d in counts]] for g,ds in phase_groups]
nonblank=0;physical_lines=0;covered=0
for p,s in sources.items():
    ls=s['text'].split('\n');last=len(ls)-(not ls[-1]);physical_lines+=last
    ns=sum(bool(x.strip()) for x in ls[:last]);nonblank+=ns
    seen=set()
    for b in manifest[p]['blocks']:
        r=set(range(b['start'],b['end']+1));assert r and not (seen&r) and max(r)<=last;seen|=r
    assert seen==set(range(1,last+1))
    covered+=sum(bool(ls[i-1].strip()) for i in seen)
unresolved=list({(x['path'],x['line'],x['symbol']):x for x in unresolved}.values())
audit={
 "status":"V7 release source and replay audit; runtime/provider and deployed release verification documented separately.",
 "tracked":len(inventory['files']),"files":len(manifest),"excludedCount":len(excluded),"unreadable":0,"domains":len(counts),"blocks":len(nodes),"steps":len(events),"sourceLines":physical_lines,"sourceNonblank":nonblank,"coveredNonblank":covered,"uncoveredRanges":[],
 "edges":len(edges),"edgeKinds":dict(C.Counter(x['kind'] for x in edges.values())),"hardConstraints":len(hard),"constraintKinds":dict(C.Counter(x['category'] for x in hard.values())),"hardViolations":0,"residual":len(residual),"counts":counts,
 "blockKinds":dict(C.Counter(x['b']['kind'] for x in nodes.values())),"layers":dict(C.Counter(f['layer'] for f in manifest.values())),
 "mixedFiles":sum(len(set(b['domain'] for b in f['blocks']))>1 for f in manifest.values()),
 "fileSwitches":sum(nodes[a]['p']!=nodes[b]['p'] for a,b in zip(order,order[1:])),"minimumFileSwitches":len(manifest)-1,
 "cycles":cycles,"residualEdges":residual,"excluded":excluded,"unresolvedCount":len(unresolved),"unresolvedReferences":unresolved,"externalReferences":external,"schemaForeignKeys":schema_fks,"runtimeRoutes":runtime_routes,"migration":migration,
 "limitations":["Python AST direct definitions, imports, annotations, local constructor and typed receiver inference; nested callbacks stay inside their parent coordinates. No complete Python dispatch/type solver, dynamic callback or runtime trace.",
 "Explicit graph registrations reconstructed from actual builder statements; conditional routes described separately. Runtime loops are not learning-order cycles.",
 "Consecutive authored JSONL records are grouped by learning purpose without dropping any source lines or record IDs; conservative literal FROM/JOIN tokens across all gold records are checked against captured physical schema. SQLGlot runtime validation remains application behavior, not an exhaustive static parser here.",
 "Generated results and verified schema snapshot are excluded as coordinates, but their actual input/output relationships and physical FK evidence are documented. No private rows or DB binary embedded.",
 "Unresolved typed member calls are listed with exact location. Library calls, dynamic dispatch through provider/graph protocol and injected fake behavior are not exhaustive; absence of an edge does not prove absence of a dependency.",
 "The learning sequence is reconstructed, not actual within-commit authoring order. Phase revisits and file switches reflect constraints, not a global optimum. Locality-first scheduling is reconstructed for the grouped graph. Counters are derived from actual event IDs."]
}
data={"revision":revision,"palette":{d:DOMAIN_INFO[d][2] for d in counts},"domainTitles":{d:DOMAIN_INFO[d][0] for d in counts},"descriptions":{d:DOMAIN_INFO[d][1] for d in counts},"layerPalette":{k:v[0] for k,v in LAYER_INFO.items() if k in audit['layers']},"layerDescriptions":{k:v[1] for k,v in LAYER_INFO.items() if k in audit['layers']},"manifest":manifest,"sections":sections,"phases":phases,"edges":list(edges.values()),"events":events,"previousReplayEvents":legacy_events['2'],"legacyReplayEvents":legacy_events,"legacyIdMap":legacy_ids,"legacyTags":legacy_tags,"legacyDomains":legacy_domains,"legacyPrimary":legacy_primary,"replayVersion":5,"audit":{k:v for k,v in audit.items() if k not in ("migration","excluded","unresolvedReferences","externalReferences","schemaForeignKeys","runtimeRoutes","residualEdges","cycles","limitations")}}
OUT.mkdir(parents=True,exist_ok=True)
def write(name,payload): (OUT/name).write_text(payload,encoding='utf-8')
write('dependency-audit.json',json.dumps({'revision':revision,'constraints':list(hard.values()),'audit':audit},ensure_ascii=False,separators=(',',':'))+'\n')
for f,g,o in [('source-01.js','TEXTTOSQL_SOURCE_PARTS',sources),('project-data.js','TEXTTOSQL_DATA',data)]:
    write(f,'window.'+g+'='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n')
# Machine-readable source provenance and detailed report are distinct from UI
# state; exact range inventory and every directed prerequisite in project-data.
rows=['# Text-to-SQL Analytics Agent — V7 coverage and dependency audit','',
 f"Pinned enhanced revision: [{revision}](https://github.com/{inventory['repository']}/tree/{revision}/text-to-sql-agent/project).",
 "Reconstructed dependency-informed educational sequence, **not** chronological authoring or runtime trace. Application bytes are exact to this pinned release snapshot. See [history](history-audit.md) and [machine-readable source/replay/edges](project-data.js) · [constraints and dependency audit](dependency-audit.json).",'',
 f"- {audit['tracked']} tracked; {audit['files']} indexed; {audit['excludedCount']} excluded; {audit['unreadable']} unreadable.",
 f"- {audit['blocks']} source coordinates + {audit['files']} creation events = **{audit['steps']} replay steps**; {audit['domains']} populated educational domains; {audit['mixedFiles']} mixed files.",
 f"- {physical_lines} physical lines, {covered}/{nonblank} nonblank lines covered; zero overlapping or uncovered physical lines in included files.",
 f"- {len(edges)} directed static/semantic evidence pairs; {len(hard)} separate hard constraints (structural/procedural/pedagogical); {len(residual)} residual static ordering exceptions; zero hard violations; {len(cycles)} combined SCCs.",
 f"- {audit['fileSwitches']} block-level file switches (lower bound {audit['minimumFileSwitches']}, not a global optimum).",'',
 '## Functional domain inventory','',
 '| Internal ID / display title | Coordinates | Primary files | Member files | Responsibility |','|---|---:|---:|---:|---|']
for d,v in counts.items():rows.append(f"| {d} / {DOMAIN_INFO[d][0]} | {v['blocks']} | {v['primary']} | {v['members']} | {DOMAIN_INFO[d][1]} |")
rows += ['', '## Technical layer inventory','', '| Layer | Files | Evidence |','|---|---:|---|']
for d,n in audit['layers'].items():rows.append(f"| {d} | {n} | {LAYER_INFO[d][1]} |")
rows+=['','## Block kinds','',str(audit['blockKinds']),'','## Complete source range and replay inventory','',
       'Exact ranges form disjoint, complete physical-line partitions; every record has one identity and one domain. File creation is immediately before its earliest block. Blank lines are attached to adjacent real syntax; class headers and direct methods are distinct; nested code remains within its outer block.']
for p,f in manifest.items():
    filled=sorted({b['domain'] for b in f['blocks']},key=list(DOMAIN_INFO).index)
    rows += ['',f"### {p}",f"Git blob `{sources[p]['sha']}`; primary **{f['primary']}**; layer **{f['layer']}**; membership {', '.join(filled)}; creation step **{pos['file:'+p]}**.",
             '', '| Lines | Step | Kind | Symbol | Domain |','|---|---:|---|---|---|']
    for b in f['blocks']:rows.append(f"| {b['start']}–{b['end']} | {pos[sid(p,b['start'],b['end'])]} | {b['kind']} | {b['name'].replace('|','/')} | {b['domain']} |")
rows+=['','## Excluded tracked files (none unreadable)','', '| Path | Blob | Reason |','|---|---|---|']
for p,x in excluded.items():rows.append(f"| {p} | `{x['sha']}` | {x['reason']} |")
rows+=['','## Dependency audit','',f"Static edge types: {audit['edgeKinds']}.",f"Separate prerequisites: {audit['constraintKinds']}.", "For every edge consumer -> target we check target step < consumer step. For every prerequisite before -> after we check before step < after step. Every edge is in project-data.js and every hard pair and detailed evidence in dependency-audit.json; the verifier checks all actual event positions. Runtime routes are separate, not construction edges.",'',
 '### Combined dependency strongly connected components','']
if not cycles:rows.append('No combined SCC containing more than one block.')
for i,group in enumerate(cycles,1):rows.append(f"- SCC {i}: "+'; '.join(f"{where(b)} (step {pos[b]})" for b in group))
rows+=['','### Residual static ordering exceptions','']
if not residual:rows.append('None.')
for e in residual:rows.append(f"- {e['kind']}; consumer step {pos[e['from']]} before target step {pos[e['to']]}; {e['evidence']}. Hard predecessors took priority; retained evidence, not a runtime order claim.")
rows+=['','### Mapped graph runtime routes (not replay)','', '```json',json.dumps(runtime_routes,indent=2),'```','','### Verified schema foreign-key context','']
for fk in schema_fks:rows.append(f"- {fk['from']} → {fk['to']}; {'approved endpoints' if fk['approved'] else 'one or both endpoints not approved'}; {fk['evidence']}. These are physical schema relationships, not additional source coordinates.")
rows+=['','### External or generated artifact references (no fake target blocks)','']
for ext in external:rows.append(f"- {ext['path']}:{ext['symbol']} → {ext['target']}: {ext['evidence']}. {ext['reason']}")
rows+=['','### Unresolved typed receiver/import references','']
if not unresolved:rows.append('No unresolved indexed typed/import references under supported resolver (external and dynamic resolution remains incomplete).')
for e in unresolved:rows.append(f"- {e['path']}:{e['line']} `{e['symbol']}`: {e['reason']}.")
rows+=['','## Prior release audit and progress migration','']
for v,x in migration.items():
    rows.append(f"- {x['tags']} ({x['releaseCommit']}): {x['oldEvents']} events, {x['prefixesVerified']} prefixes verified, {x['mappedBlocks']} mapped old coordinate IDs ({x['unchangedIds']} identical IDs), maximum {x['maximumAdditionalEvents']} additionally revealed events. {x['mappedPriorStatic']} mapped current static relationships: {x['priorStaticViolations']} previously misordered; {x['mappedPriorConstraints']} mapped current prerequisites: {x['priorConstraintViolations']} previously misordered. Prior file switches {x['priorFileSwitches']}.")
rows.append("The two original previews used numerical replay version 1 and the ungrouped/grouped Batch 6 releases used versions 3/4; session tags identify the exact legacy event lists. Old JSONL record IDs map to the containing grouped range, so resuming midway reveals the full group. Other IDs map by exact range or qualified symbol/path. New prefixes are the smallest prefix containing all distinct previously introduced mapped events. Additional events are counted against distinct mapped events. Prior relationship order uses the first old event mapped to each grouped range.")
rows+=['','## Limitations','']+['- '+x for x in audit['limitations']]
write('coverage.md','\n'.join(rows)+'\n')
def esc(v):return html.escape(str(v))
domain_rows=''.join(f"<tr><td>{esc(DOMAIN_INFO[d][0])}</td><td>{v['blocks']}</td><td>{v['primary']}</td><td>{v['members']}</td><td>{esc(DOMAIN_INFO[d][1])}</td></tr>" for d,v in counts.items())
file_rows=''.join(f"<tr><td>{esc(p)}</td><td>{len(f['blocks'])}</td><td>{pos['file:'+p]}</td><td>{esc(f['primary'])}</td><td>{esc(f['layer'])}</td><td>{esc(', '.join(sorted({b['domain'] for b in f['blocks']})))}</td></tr>" for p,f in manifest.items())
excl_rows=''.join(f"<tr><td>{esc(p)}</td><td>{esc(x['reason'])}</td></tr>" for p,x in excluded.items())
write('coverage.html',f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Day 04 source coverage</title><style>body{{font:15px system-ui;background:#222429;color:#e0e3e9;max-width:1100px;margin:32px auto;padding:0 16px}}a{{color:#a3d5ef}}table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{padding:8px;border-bottom:1px solid #484b53;text-align:left;vertical-align:top}}.scroll{{overflow:auto}}pre,code{{white-space:pre-wrap;overflow-wrap:anywhere}}h2{{margin-top:2rem}}</style><h1>Text-to-SQL Analytics Agent — source coverage</h1><p>V7 Code Coordinate IDE. <a href="index.html">Open simulation</a> · <a href="coverage.md">Detailed ranges and audit</a> · <a href="history-audit.md">Authored history</a></p><p>Exact pinned application <code>{revision}</code>. Reconstructed learning sequence, not within-commit chronology or runtime trace.</p><p><strong>{audit['files']} indexed / {audit['tracked']} tracked</strong> · {audit['blocks']} coordinates · {audit['steps']} replay events · {audit['domains']} functional domains · {covered}/{nonblank} nonblank source lines covered.</p><p>{len(edges)} evidence-backed directed pairs; {len(hard)} distinct structural/procedural/pedagogical constraints, {len(residual)} static ordering exceptions, zero hard violations. {audit['mixedFiles']} mixed-responsibility files. {audit['fileSwitches']} file switches. No live model benchmark claim.</p><h2>Domains</h2><div class="scroll"><table><tr><th>Responsibility</th><th>Blocks</th><th>Primary files</th><th>Member files</th><th>Description</th></tr>{domain_rows}</table></div><h2>Indexed files</h2><div class="scroll"><table><tr><th>Path</th><th>Blocks</th><th>Creation step</th><th>Primary domain</th><th>Technical layer</th><th>Domain memberships</th></tr>{file_rows}</table></div><h2>Excluded files</h2><div class="scroll"><table><tr><th>Path</th><th>Reason</th></tr>{excl_rows}</table></div><h2>Relationships and migration</h2><p>Every mapped source range, evidence pair, constraint, old-prefix mapping, unresolved reference, runtime route and residual exception is in <a href="coverage.md">the complete audit</a> and <a href="project-data.js">the generated data</a> · <a href="dependency-audit.json">dependency audit</a>.</p><ul>{''.join('<li>'+esc(x)+'</li>' for x in audit['limitations'])}</ul><p>See release acceptance and CI; live model evaluation remains Pending.</p></html>''')
print(json.dumps({k:v for k,v in audit.items() if k not in ['counts','excluded','residualEdges','cycles','unresolvedReferences','externalReferences','runtimeRoutes','schemaForeignKeys','migration','limitations']},indent=2))
