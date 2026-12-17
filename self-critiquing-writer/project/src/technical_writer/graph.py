"""Evidence-grounded writer loop, using actual LangGraph conditional edges.

One fresh admitted gateway per invocation. State is append-only, using frozen
contracts and tuples. Critic scores are control signals, not independent grades.
"""
from __future__ import annotations

from decimal import Decimal
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from langsmith import tracing_context
from pydantic import Field, ValidationError, model_validator

from .budget import BudgetError, ProviderFailure
from .contracts import (Contract, Draft, Critique, Revision, Evidence, EvidenceId, Lesson,
                        Round, RunReport, Seq, SourceId, Task)
from .evidence import GroundingError, safe_content, validate_query
from .prompts import RoleRequest, validate_critique
from .providers import AdmissionError, ProviderGateway, SearchRequest
from .registry import load_pinned_registry
from .settings import RunSettings

StopReason = Literal["quality_threshold", "diminishing_returns", "revision_cap", "budget", "failure"]
WriterPolicy = Literal["normal", "forced_rounds"]
Stage = Literal["initial_search", "actor", "critic", "revision_search", "revisor", "finalize"]


class SearchTrace(Contract):
    round: Round
    query: str
    status: Literal["retrieved", "duplicate_only", "empty", "failed", "budget", "no_queries"]
    evidence_ids: Seq[EvidenceId] = ()
    new_evidence_ids: Seq[EvidenceId] = ()
    rejected: int = Field(default=0, ge=0)
    duplicates: int = Field(default=0, ge=0)
    attempts: Seq[int] = ()
    detail: str = ""


class NodeTrace(Contract):
    stage: Stage
    round: Round
    status: Literal["ok", "failure", "budget"]
    detail: str = ""
    attempts: Seq[int] = ()


class Attribution(Contract):
    claim: int = Field(ge=1)
    reference: int = Field(ge=1)
    source_id: SourceId
    evidence_id: EvidenceId
    url: str
    title: str
    quote: str
    origin: Literal["scripted_fixture", "tavily_retrieval"]
    verification: Literal["retrieved_excerpt_match_only"]


class RoundHistory(Contract):
    draft: Draft
    critique: Critique | None
    revision: Revision | None
    attributions: Seq[Attribution]
    searches: Seq[SearchTrace]


class GraphResult(Contract):
    report: RunReport
    stop_detail: str
    rounds: Seq[RoundHistory]
    evidence: Seq[Evidence]
    searches: Seq[SearchTrace]
    nodes: Seq[NodeTrace]
    injected_lessons: Seq[Lesson]
    score_provenance: Literal["scripted_not_measured", "in_loop_critic_not_independent"]

    @model_validator(mode="after")
    def matched_history(self):
        r = self.report
        if tuple(x.draft for x in self.rounds) != r.drafts:
            raise ValueError("round history differs from report")
        if tuple(x.critique for x in self.rounds if x.critique is not None) != r.critiques:
            raise ValueError("critique history differs from report")
        if tuple(x.revision for x in self.rounds if x.revision is not None) != r.revisions:
            raise ValueError("revision history differs from report")
        if r.selected_round != best_round(r.critiques):
            raise ValueError("selection is not best evaluated round")
        if not self.nodes or self.nodes[-1].stage != "finalize":
            raise ValueError("missing finalization trace")
        return self

    @property
    def selected_draft(self) -> Draft | None:
        r = self.report
        return None if r.selected_round is None else r.drafts[r.selected_round]


class GraphState(TypedDict):
    task: Task
    lessons: tuple[Lesson, ...]
    drafts: tuple[Draft, ...]
    critiques: tuple[Critique, ...]
    revisions: tuple[Revision, ...]
    searches: tuple[SearchTrace, ...]
    nodes: tuple[NodeTrace, ...]
    new_evidence_ids: tuple[str, ...]
    round: int
    stop_reason: StopReason | None
    stop_detail: str
    result: GraphResult | None


def score_stop(critiques: tuple[Critique, ...], max_revisions: int) -> StopReason | None:
    """Threshold, then gain versus immediately previous score, then cap."""
    if not critiques:
        return None
    latest = critiques[-1]
    if latest.overall >= Decimal("8"):
        return "quality_threshold"
    if len(critiques) > 1 and latest.overall - critiques[-2].overall < Decimal("0.3"):
        return "diminishing_returns"
    if latest.round >= max_revisions:
        return "revision_cap"
    return None


def best_round(critiques: tuple[Critique, ...]) -> int | None:
    # Python max is stable for ties; input is chronological.
    return max(critiques, key=lambda c: c.overall).round if critiques else None


def initial_queries(task: Task, limit: int) -> tuple[str, ...]:
    # Deterministic planning, no hidden model call; bound by public task scope.
    return tuple(validate_query(q) for q in (task.task, *task.must_cover[:2])[:limit])


def _fault(exc: Exception) -> tuple[StopReason, str]:
    if isinstance(exc, BudgetError):
        return "budget", "budget_or_deadline_guard"
    if isinstance(exc, ProviderFailure):
        return "failure", exc.code
    if isinstance(exc, AdmissionError):
        return "failure", "admission_rejected"
    return "failure", "grounding_or_contract_rejected"


def _check_preservation(previous: Draft, critique: Critique, revised: Draft) -> None:
    """A revised draft may remove targeted evidence, not unrelated valid citations.

    Check citation identity/quote, not semantic entailment. Directly targeted
    claims may be rewritten or removed; all other valid citations must survive.
    """
    protected = {citation for claim in previous.claims
                 if not any(issue.quote in claim.text for issue in critique.issues)
                 for citation in claim.citations}
    used = {citation for claim in revised.claims for citation in claim.citations}
    if not protected <= used:
        raise GroundingError("revision discarded unrelated valid evidence")


def compile_writer(gateway: ProviderGateway, *, policy: WriterPolicy = "normal"):
    """Compile the real graph; callers should use run_writer for fresh-run checks."""
    if policy not in ("normal", "forced_rounds"):
        raise AdmissionError("unknown_writer_policy")
    budget = gateway.settings.budget

    def attempts(before):
        return tuple(entry.attempt for entry in gateway.ledger.entries[before:])

    def guard():
        if gateway.ledger.blocked or gateway.ledger.remaining <= 0:
            raise BudgetError("ledger_or_deadline_guard")

    def finish_node(state, stage, before, patch, *, status="ok", detail=""):
        round_number = patch.get("round", state["round"])
        return {**patch, "nodes": (*state["nodes"], NodeTrace(
            stage=stage, round=round_number, status=status, detail=detail, attempts=attempts(before)))}

    def search_node(state, *, initial):
        stage = "initial_search" if initial else "revision_search"
        round_number = 0 if initial else state["drafts"][-1].round + 1
        before = len(gateway.ledger.entries)
        events = []
        phase_new = []
        try:
            guard()
            queries = initial_queries(state["task"], budget.initial_searches) if initial else state["critiques"][-1].search_queries
            if not queries:
                events.append(SearchTrace(round=round_number, query="", status="no_queries"))
            for query in queries:
                call_before = len(gateway.ledger.entries)
                seen = {e.evidence_id for e in gateway.evidence_records}
                try:
                    outcome = gateway.search(SearchRequest(task=state["task"], query=query,
                        round=round_number, max_results=budget.max_results_per_search))
                except (BudgetError, ProviderFailure, AdmissionError, GroundingError, ValidationError) as exc:
                    reason, detail = _fault(exc)
                    events.append(SearchTrace(round=round_number, query=query,
                        status="budget" if reason == "budget" else "failed",
                        detail=detail, attempts=attempts(call_before)))
                    raise
                ids = tuple(e.evidence_id for e in outcome.records)
                new = tuple(eid for eid in ids if eid not in seen)
                phase_new.extend(new)
                events.append(SearchTrace(round=round_number, query=query, evidence_ids=ids,
                    new_evidence_ids=new, rejected=outcome.rejected, duplicates=outcome.duplicates,
                    status="retrieved" if new else "empty" if outcome.empty else "duplicate_only",
                    attempts=attempts(call_before)))
            # Initial drafting requires evidence. For requested follow-up search,
            # fail closed rather than claim a research-backed revision without new evidence.
            detail = ("no_initial_evidence" if initial and not gateway.evidence_records else
                      "no_new_revision_evidence" if not initial and queries and not phase_new else "")
            patch = {"round": round_number, "searches": (*state["searches"], *events),
                     "new_evidence_ids": tuple(phase_new)}
            if detail:
                patch.update(stop_reason="failure", stop_detail=detail)
                return finish_node(state, stage, before, patch, status="failure", detail=detail)
            return finish_node(state, stage, before, patch)
        except (BudgetError, ProviderFailure, AdmissionError, GroundingError, ValidationError) as exc:
            reason, detail = _fault(exc)
            return finish_node(state, stage, before,
                {"round": round_number, "searches": (*state["searches"], *events),
                 "new_evidence_ids": tuple(phase_new), "stop_reason": reason, "stop_detail": detail},
                status=reason, detail=detail)

    def role_node(state, role):
        before = len(gateway.ledger.entries)
        try:
            guard()
            kwargs = dict(task=state["task"], role=role, round=state["round"],
                          evidence=gateway.evidence_records, max_words=budget.max_draft_words,
                          max_queries=budget.searches_per_revision)
            if role == "actor":
                kwargs["lessons"] = state["lessons"]
            else:
                kwargs["draft"] = state["drafts"][-1]
            if role == "revisor":
                kwargs["critique"] = state["critiques"][-1]
                kwargs["new_evidence_ids"] = state["new_evidence_ids"]
            result = gateway.model(RoleRequest(**kwargs))
            if role == "actor":
                gateway.attribution(result)
                patch = {"drafts": (*state["drafts"], result)}
            elif role == "critic":
                validate_critique(result, state["drafts"][-1], state["task"], budget.searches_per_revision)
                critiques = (*state["critiques"], result)
                stop = score_stop(critiques, budget.max_revisions)
                detail = stop or ""
                if policy == "forced_rounds":
                    # Benchmark only: never override the cap, evidence, budget or failure guards.
                    if result.round >= budget.max_revisions:
                        stop = detail = "revision_cap"
                    elif not result.issues:
                        stop, detail = "failure", "forced_no_grounded_issues"
                    else:
                        stop, detail = None, ""
                patch = {"critiques": critiques, "stop_reason": stop, "stop_detail": detail}
            else:
                _check_preservation(state["drafts"][-1], state["critiques"][-1], result.draft)
                gateway.attribution(result.draft)
                patch = {"drafts": (*state["drafts"], result.draft),
                         "revisions": (*state["revisions"], result)}
            return finish_node(state, role, before, patch)
        except (BudgetError, ProviderFailure, AdmissionError, GroundingError, ValidationError) as exc:
            reason, detail = _fault(exc)
            return finish_node(state, role, before, {"stop_reason": reason, "stop_detail": detail},
                               status=reason, detail=detail)

    def finalize(state):
        nodes = (*state["nodes"], NodeTrace(stage="finalize", round=state["round"], status="ok"))
        report = RunReport(task_id=state["task"].id, task_fingerprint=state["task"].fingerprint(),
            mode=gateway.settings.mode, drafts=state["drafts"], critiques=state["critiques"],
            revisions=state["revisions"], selected_round=best_round(state["critiques"]),
            stop_reason=state["stop_reason"] or "failure", usage=gateway.ledger.summary())
        rounds = tuple(RoundHistory(draft=draft,
            critique=state["critiques"][i] if i < len(state["critiques"]) else None,
            revision=state["revisions"][i-1] if i else None,
            attributions=tuple(Attribution(**row) for row in gateway.attribution(draft)),
            searches=tuple(event for event in state["searches"] if event.round == i))
            for i, draft in enumerate(state["drafts"]))
        result = GraphResult(report=report, stop_detail=state["stop_detail"] or "unexpected_terminal_state",
            rounds=rounds, evidence=gateway.evidence_records, searches=state["searches"], nodes=nodes,
            injected_lessons=state["lessons"],
            score_provenance="scripted_not_measured" if gateway.settings.mode == "offline" else "in_loop_critic_not_independent")
        return {"nodes": nodes, "result": result}

    graph = StateGraph(GraphState)
    graph.add_node("initial_search", lambda s: search_node(s, initial=True))
    graph.add_node("actor", lambda s: role_node(s, "actor"))
    graph.add_node("critic", lambda s: role_node(s, "critic"))
    graph.add_node("revision_search", lambda s: search_node(s, initial=False))
    graph.add_node("revisor", lambda s: role_node(s, "revisor"))
    graph.add_node("finalize", finalize)
    graph.add_edge(START, "initial_search")
    for current, following in (("initial_search", "actor"), ("actor", "critic"),
                               ("critic", "revision_search"), ("revision_search", "revisor"),
                               ("revisor", "critic")):
        graph.add_conditional_edges(current, lambda s: "stop" if s["stop_reason"] else "continue",
                                    {"stop": "finalize", "continue": following})
    graph.add_edge("finalize", END)
    return graph.compile()


def run_writer(gateway: ProviderGateway, *, lessons: tuple[Lesson, ...] = (),
               policy: WriterPolicy = "normal") -> GraphResult:
    """Invoke one bounded run. No persisted lessons or provider authorization here."""
    if policy not in ("normal", "forced_rounds"):
        raise AdmissionError("unknown_writer_policy")
    if any(e.operation != "embedding" for e in gateway.ledger.entries) or gateway.evidence_records or getattr(gateway, "_writer_started", False):
        raise AdmissionError("writer_requires_fresh_gateway")
    if len(lessons) > 5 or len({lesson.id for lesson in lessons}) != len(lessons):
        raise AdmissionError("invalid_injected_lesson_count_or_duplicates")
    from .lesson_schema import validate_injected_lesson
    try:
        for lesson in lessons:
            validate_injected_lesson(Lesson.model_validate(lesson),gateway.task)
    except (ValueError,GroundingError):
        raise AdmissionError("unsafe_injected_lesson") from None
    gateway._writer_started = True
    initial: GraphState = {"task": gateway.task, "lessons": tuple(lessons), "drafts": (),
        "critiques": (), "revisions": (), "searches": (), "nodes": (), "new_evidence_ids": (),
        "round": 0, "stop_reason": None, "stop_detail": "", "result": None}
    # LangSmith tracing is explicitly disabled even if the shell enabled it.
    with tracing_context(enabled=False):
        result = compile_writer(gateway, policy=policy).invoke(initial, config={"recursion_limit": 32})["result"]
    if result is None:
        raise RuntimeError("writer_graph_did_not_finalize")
    gateway._writer_result = result
    return result


def run_offline(task_id: str, *, settings: RunSettings | None = None,
                lessons: tuple[Lesson, ...] = ()) -> GraphResult:
    task = load_pinned_registry()[task_id]
    return run_writer(ProviderGateway.offline(task, settings, graph_fixtures=True), lessons=lessons)
