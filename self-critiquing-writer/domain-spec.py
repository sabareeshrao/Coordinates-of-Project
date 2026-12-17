"""Educational classification for Day 06's pinned source (not upstream modules).
Each file is reviewed by responsibility; mixed blocks use qualified symbols.
"""
from pathlib import PurePosixPath

DOMAINS={
 "setup":("Project setup","Choose Python, pin the environment and set local configuration.","#65c9a8"),
 "baseline":("Original baseline","Verify archived reflection notebooks and their isolated environment without running providers.","#b7a0e8"),
 "tasks":("Task registry","Pin public technical questions, fixture evidence and exact task scope.","#e0b36d"),
 "contracts":("Writer contracts","Validate immutable drafts, critiques, revisions and shared typed records.","#73b6f0"),
 "rubric":("Rubric scoring","Calculate five-criterion scores and document the quality standard.","#f0a97c"),
 "evidence":("Evidence checks","Validate queries, source identities, citations and quoted excerpts; do not claim factual verification.","#8ae2bb"),
 "admission":("Provider admission","Authorize exact operations and enforce reviewed models, credentials and safe environment.","#e392a8"),
 "transports":("Provider adapters","Translate requests into structured OpenAI or Tavily operations, or scripted local fixtures.","#9cc9ff"),
 "budget":("Usage limits","Reserve attempts, tokens, time and cost; reconcile actual or missing usage.","#e5d27a"),
 "prompts":("Role prompts","Build distinct actor, critic, revisor, judge and extraction requests and validate wire replies.","#b9a5e7"),
 "graph":("Writer loop","Compile and run the bounded search-draft-critique-revision graph and keep the best evaluated draft.","#ff9d75"),
 "lesson":("Lesson extraction","Accept only generalizable acquisition lessons with grounded provenance and review status.","#8ed0a0"),
 "store":("Lesson storage","Persist atomic namespaced lesson stores, dedupe, review, freeze, reset and recover snapshots.","#d3a0ef"),
 "retrieval":("Lesson retrieval","Validate embeddings, select relevant approved lessons and inject them without held-out writes.","#76c9dd"),
 "judge":("Independent judge","Create blinded cases and validate independent ratings with separate usage.","#f1afdc"),
 "calibration":("Human calibration","Create human-scoring worksheets and compute agreement without inventing labels.","#ddcb91"),
 "experiment":("Experiment runner","Pin plans and run normal, forced and frozen memory schedules while preserving raw records.","#8ab4e8"),
 "live_eval":("Live evaluation","Bind explicit aggregate grants to scheduled writer and judge runs, and block incomplete preflight.","#fa9ea2"),
 "metrics":("Evaluation metrics","Summarize observed rounds, resource use, acceptance, paired lift and charts.","#9bd58e"),
 "workspace":("Local workspace","Configure and observe real writer jobs, enforce cancellation and bind results to input scope.","#a4a8f3"),
 "presentation":("Writer interface","Display grounded drafts, comparisons, progress, report downloads and accessible local controls.","#6cc8d6"),
 "verification":("Release checks","Run independent reproducibility audits, network-disabled regressions and CI/browser acceptance.","#f5b78d"),
 "guide":("Project guide","Explain local operation, architecture, evidence provenance and limitations.","#d0ca94"),
}
SECTIONS=[
 ("Foundations",["setup","baseline","tasks","contracts","rubric"]),
 ("Grounded writing",["evidence","admission","transports","budget","prompts","graph"]),
 ("Persistent memory",["lesson","store","retrieval"]),
 ("Measured evaluation",["judge","calibration","experiment","live_eval","metrics"]),
 ("Local application and checks",["workspace","presentation","verification","guide"]),
]
LAYERS={
 "Configuration":("#e5bf6e","Dependency, environment and local service settings."),
 "Archived baseline":("#b7a0e8","Isolated upstream archive verification and setup."),
 "Data":("#70cee0","Authored task and evidence fixtures; not measured results."),
 "Contracts":("#8ab4ef","Typed models, constraints and structured validators."),
 "Provider integration":("#e79ec3","Provider boundary, SDK adapters and provider metering."),
 "Graph orchestration":("#ebaa7e","Writer and memory workflow control."),
 "Persistence":("#b19be9","Local store and snapshot handling."),
 "Evaluation":("#8bd49f","Independent scoring, calibration and experimental measurement."),
 "User interface":("#72c9d9","Streamlit entrypoint, worker and safe rendering."),
 "Testing":("#f08080","Unit, regression, fixture, independent audit or browser test code."),
 "Automation":("#e2b96f","GitHub Actions or executable evaluation/verification tools."),
 "Documentation":("#d1c8a3","Human-readable project instructions and policy."),
 "Package":("#a6c7df","Package-level module declarations and shared setup."),
 "Other":("#9ba3b0","Unclassified technical role."),
}
MODULES={
 "__init__":("setup","Package"), "registry":("tasks","Contracts"), "rubric":("rubric","Contracts"),
 "contracts":("contracts","Contracts"), "settings":("admission","Configuration"), "budget":("budget","Provider integration"),
 "providers":("admission","Provider integration"), "prompts":("prompts","Contracts"), "evidence":("evidence","Contracts"),
 "fixtures":("transports","Testing"), "graph":("graph","Graph orchestration"), "graph_fixtures":("graph","Testing"),
 "embeddings":("retrieval","Provider integration"), "lesson_schema":("lesson","Contracts"), "lesson_extraction":("lesson","Graph orchestration"),
 "memory_store":("store","Persistence"), "memory":("retrieval","Graph orchestration"), "memory_fixtures":("lesson","Testing"),
 "judge":("judge","Evaluation"), "judge_contracts":("judge","Contracts"), "judge_fixtures":("judge","Testing"), "judge_metrics":("judge","Evaluation"),
 "calibration":("calibration","Evaluation"), "experiment":("experiment","Evaluation"), "experiment_fixtures":("experiment","Testing"),
 "experiment_live":("live_eval","Evaluation"), "experiment_metrics":("metrics","Evaluation"), "experiment_charts":("metrics","Evaluation"),
 "preflight":("admission","Automation"),
}
TESTS={
 "conftest":"verification","test_registry":"tasks","test_rubric":"rubric","test_settings":"admission","test_stack":"verification",
 "test_batch02_budget":"budget","test_batch02_contracts":"contracts","test_batch02_sdk":"transports","test_batch02_search":"evidence",
 "test_batch03_graph":"graph","test_batch04_memory":"store","test_batch05_judge":"judge","test_batch06_experiment":"experiment","test_batch07_workspace":"workspace",
}
DOCS={"README.md":"guide","NOTES.md":"baseline","rubric.md":"rubric","results.md":"metrics","evals/README.md":"tasks",
 "docs/provider-policy.md":"admission","docs/batch02-contracts.md":"contracts","docs/batch03-graph.md":"graph",
 "docs/batch04-memory.md":"retrieval","docs/batch05-judge.md":"judge","docs/batch06-evaluation.md":"experiment"}
def classify(p):
 if p.startswith("src/technical_writer/"):return MODULES[PurePosixPath(p).stem]
 if p.startswith("tests/"):return (TESTS[PurePosixPath(p).stem],"Testing")
 if p.startswith("baseline/"):return ("baseline","Archived baseline" if not p.endswith(".md") else "Documentation")
 if p in DOCS:return (DOCS[p],"Documentation")
 if p in (".env.example",".gitignore",".python-version","pyproject.toml",".streamlit/config.toml"):return ("setup","Configuration")
 if p.startswith("evals/"):return ("tasks","Data")
 if p=="app.py":return ("workspace","User interface")
 if p=="ui/runtime.py":return ("workspace","User interface")
 if p.startswith("ui/"):return ("presentation","User interface")
 if p==".github/workflows/self-critiquing-writer.yml":return ("verification","Automation")
 if p.startswith("tools/"):
  name=PurePosixPath(p).stem
  if name=="browser_batch07":return ("presentation","Testing")
  if name=="calibrate_batch05":return ("calibration","Automation")
  if name.startswith("audit_"):return ("verification","Testing")
  if name.startswith("probe_"):
   return ({"batch02":"contracts","batch03":"graph","batch04":"retrieval","batch05":"judge","batch06":"experiment","batch07":"workspace"}[name.split("_")[1]],"Automation")
 raise ValueError("Unreviewed file "+p)

# When a physical module has materially distinct responsibilities, the qualified
# class or individual symbol takes precedence. Fields inherit their owner.
MIXED={
 "contracts":{
 "Criterion":"rubric","Score":"rubric","RubricScores":"rubric","Evidence":"evidence","Citation":"evidence",
 "SourceId":"evidence","EvidenceId":"evidence","Lesson":"lesson","JudgeAssessment":"judge",
 "Units":"budget","UsageEntry":"budget","UsageSummary":"budget","RunReport":"graph"},
 "settings":{"BudgetLimits":"budget"},
 "budget":{"ModelSpec":"admission","RolePlan":"admission","ProviderFailure":"transports"},
 "providers":{"SearchRequest":"evidence","SearchOutcome":"evidence","convert_sources":"evidence",
 "TransportResponse":"transports","ModelTransport":"transports","SearchTransport":"transports",
 "OfflineModels":"transports","OfflineSearch":"transports","_OpenAIModels":"transports","_TavilySearch":"transports","_translate":"transports",
 "_usage":"budget","_credits":"budget","ProviderGateway._attempt":"budget",
 "ProviderGateway.model":"transports","ProviderGateway.embed":"retrieval","ProviderGateway.search":"evidence",
 "ProviderGateway.evidence_records":"evidence","ProviderGateway.attribution":"evidence"},
 "graph":{"Attribution":"evidence","_check_preservation":"evidence","score_stop":"rubric","best_round":"rubric"},
 "fixtures":{"load_corpus":"tasks","search_fixture":"tasks"},
 "graph_fixtures":{"load_graph_corpus":"tasks","GraphOfflineSearch":"evidence"},
 "embeddings":{"_OpenAIEmbeddings":"transports"},
 "memory":{"run_with_memory":"retrieval"},
 "memory_store":{"MemoryConfig":"store"},
 "prompts":{"validate_critique":"evidence","CitationWire":"evidence","JudgeWire":"judge","JudgeNoteWire":"judge","IndependentJudgeWire":"judge","LessonWire":"lesson","LessonsWire":"lesson"},
 "judge":{"RUBRIC_SHA256":"rubric","default_judge_spec":"admission"},
 "judge_metrics":{"compare_cases":"calibration","compare_passes":"judge"},
 "experiment":{"source_pins":"verification","ScoredDraft":"judge","stable_projection":"metrics","evaluate_run":"experiment"},
 "experiment_live":{"approval_matches":"admission","settings_for":"admission","JudgeGrant":"judge"},
}
UI_MIX={
 "ui/runtime.py":{"LocalLiveBundle":"admission","read_live_bundle":"admission","settings_for_live":"admission","live_status":"admission","consume_live_grant":"admission",
 "local_store":"store","frozen_ids":"store","diff_text":"presentation","export_json":"presentation","export_markdown":"presentation"},
 "ui/views.py":{"unit_label":"metrics","usage_view":"metrics","evidence_view":"evidence","rubric_view":"rubric","score_trend":"metrics","memory_run_view":"retrieval","_mutation":"store","memory_manager":"store","evaluation_view":"metrics"},
 "ui/safe_render.py":{"safe_source_url":"evidence"},
}
TEST_PREFIX={
 "test_batch02_budget":[("test_live_","admission"),("test_mocked_live","admission"),("test_malformed_usage","budget"),("test_malformed_credits","budget")],
 "test_batch02_contracts":[("test_strict_rubric","rubric"),("test_exact_criterion","rubric"),("test_draft_attribution","evidence"),("test_invented_quotes","evidence"),("test_missing_and_fabricated","evidence"),("test_wrong_evidence","evidence"),("test_forged_evidence","evidence"),("test_cross_task","admission"),("test_critic_validates","prompts"),("test_role_judge","prompts"),("test_lesson_provenance","lesson"),("test_held_out","lesson"),("test_model_inline","evidence"),("test_public_constructor","admission")],
 "test_batch03_graph":[("test_stop_precedence","rubric"),("test_prompt_roles","prompts"),("test_search_failure","evidence"),("test_model_budget","budget"),("test_deadline","budget"),("test_provider_overrun","budget"),("test_search_retry","budget"),("test_token_budget","budget"),("test_unsafe_lessons","lesson"),("test_actor_grounding","evidence"),("test_revision_rejects","evidence")],
 "test_batch04_memory":[("test_actual_acquisition","lesson"),("test_unsafe_or","lesson"),("test_candidate","lesson"),("test_no_recurrence","lesson"),("test_extraction","lesson"),("test_frozen_held","retrieval"),("test_memory_off","retrieval"),("test_held_out","retrieval"),("test_retrieval","retrieval"),("test_invalid_embedding","retrieval"),("test_embedding","retrieval"),("test_live_embedding","admission"),("test_unrelated","lesson"),("test_off_rejects","retrieval"),("test_missing_embedding_price","budget"),("test_failed_extraction","lesson")],
 "test_batch05_judge":[("test_worksheet","calibration"),("test_empty_template","calibration"),("test_actual_label","calibration"),("test_mock_complete","calibration"),("test_reject_invalid_human","calibration"),("test_agreement","calibration"),("test_spearman","calibration"),("test_comparison","calibration"),("test_calibration","calibration"),("test_live_mode","admission"),("test_live_shaped","admission")],
 "test_batch06_experiment":[("test_actual_complete_metrics","metrics"),("test_distribution","metrics"),("test_paired_bootstrap","metrics"),("test_actual_timing","metrics"),("test_live_","live_eval"),("test_memory_missing","metrics"),("test_judge_mismatched","live_eval")],
 "test_batch07_workspace":[("test_memory_ui","store"),("test_review_compare","store"),("test_safe_markdown","presentation"),("test_actual_evaluation","metrics"),("test_live_admission","admission")],
 "test_settings":[("test_budget","budget"),("test_can_select","budget")],
}
def domain_for(p,name):
 default,_=classify(p)
 if p.startswith("src/technical_writer/"):
  rules=MIXED.get(PurePosixPath(p).stem,{})
 elif p in UI_MIX:rules=UI_MIX[p]
 else:rules={}
 for k in sorted(rules,key=len,reverse=True):
  if name==k or name.startswith(k+"."):return rules[k]
 if p.startswith("tests/"):
  for prefix,d in TEST_PREFIX.get(PurePosixPath(p).stem,()):
   if name.startswith(prefix):return d
 if p=="README.md":
  for phrase,domain in [("Batch 02","contracts"),("Batch 03","graph"),("Batch 04","retrieval"),("Batch 05","judge"),("Batch 06","experiment"),("Batch 07","workspace")]:
   if name.startswith(phrase):return domain
 if p==".streamlit/config.toml" and name=="[theme]":return "presentation"
 return default

COMMENTS={
 ("src/technical_writer/graph.py","compile_writer"):"Compile the actual conditional search, actor, critic, revision and finalize nodes with bounded stopping.",
 ("src/technical_writer/graph.py","run_writer"):"Run a fresh admitted graph with validated, relevant lessons and return its typed report.",
 ("src/technical_writer/providers.py","ProviderGateway.live"):"Construct a live gateway only after exact task, environment, cost and authorization checks.",
 ("src/technical_writer/providers.py","ProviderGateway._attempt"):"Reserve usage before dispatch, reconcile each result, and retry only inside the bounded policy.",
 ("src/technical_writer/memory.py","run_with_memory"):"Retrieve eligible lessons, execute the writer and extract acquisition lessons only when allowed.",
 ("src/technical_writer/memory_store.py","JsonLessonStore.review"):"Apply an explicit operator decision only against the displayed snapshot digest.",
 ("src/technical_writer/experiment.py","run_offline_experiment"):"Run the pinned normal, forced, acquisition and held-out frozen schedules with scripted adapters.",
 ("src/technical_writer/experiment_live.py","live_preflight"):"Check exact aggregate authorization before creating any live experiment client.",
 ("ui/runtime.py","WorkspaceJob._execute"):"Run the real graph in a local worker with callback progress, cancellation guards and separate judge records.",
 ("ui/runtime.py","WorkspaceJob.cancel"):"Request cooperative cancellation; an in-flight operation can finish.",
 ("ui/views.py","result_view"):"Present the selected draft, stop reason, round history, usage and downloads from the validated result.",
 ("ui/views.py","memory_manager"):"Inspect active lessons and allow explicit review, freeze or reset without editing frozen snapshots.",
}
