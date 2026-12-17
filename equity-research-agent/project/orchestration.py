"""Actual LangGraph research phase with single-use local sessions and typed snapshots.

The logical executor receipts and original transport ledger are separate.
A research handoff is not a rendered ReportSpec or historical source replay.
"""
from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock
from time import monotonic
from typing import Literal, TypedDict

from langgraph.errors import GraphRecursionError
from langgraph.graph import StateGraph, START, END
from langsmith import tracing_context
from pydantic import Field, model_validator

from agent_model import ModelAttempt, ModelBudget
from data_contracts import Contract, Identity
from evidence_registry import EvidenceRegistry
from executor import StepReceipt, execute_step
from planner import PlannedResearch, PlannerOutcome, plan_research
from provider_adapters import FixtureAdapter
from provider_cache import DiskCache
from provider_contracts import RuntimePolicy
from provider_gateway import ProviderGateway
from replanner import Coverage, ReplanOutcome, checklist, finish_status, replan
from research_state import BudgetUsage, RunManifest
from tool_registry import RegistrySnapshot, ToolSuite

RECURSION_LIMIT=40  # 12 execute/replan pairs plus validation/plan/terminal/handoff
RunPhase=Literal["running","completed","partial","failed","exhausted","cancelled"]
Node=Literal["validate","plan","execute","replan","finish","fail","report_handoff","guard"]


class RunEvent(Contract):
    ordinal: int = Field(ge=1)
    node: Node
    transition: Literal["entered","returned","guarded"]
    code: str
    usage: BudgetUsage
    plan_id: Identity | None
    result_id: Identity | None


class ResearchSnapshot(Contract):
    """Serializable bounded research-phase state; source facts live in the ledger."""
    manifest: RunManifest
    planner: PlannerOutcome | None
    plans: tuple[PlannedResearch, ...]
    steps: tuple[StepReceipt, ...]
    replans: tuple[ReplanOutcome, ...]
    attempts: tuple[ModelAttempt, ...]
    events: tuple[RunEvent, ...]
    usage: BudgetUsage
    coverage: tuple[Coverage, ...]
    status: RunPhase
    reason: str | None
    reported_token_limit: int | None
    reported_tokens: int | None
    usage_missing_calls: int
    report_handoff: bool
    quarantined: bool

    @model_validator(mode="after")
    def reconcile(self):
        m=self.manifest; b=m.budget; u=self.usage
        calls=[p.request for r in self.steps for p in r.proposals if p.request]
        actual_attempts=list(self.planner.attempts if self.planner else ())
        actual_attempts.extend(a for r in self.steps for a in r.attempts)
        actual_attempts.extend(a for o in self.replans for a in o.attempts)
        actual_attempts.sort(key=lambda a:a.ordinal)
        if tuple(actual_attempts)!=self.attempts or [a.ordinal for a in self.attempts]!=list(range(1,len(self.attempts)+1)):
            raise ValueError("Unreconciled model inventory")
        if ([c.ordinal for c in calls]!=list(range(1,len(calls)+1)) or
            (u.executed_steps,u.admitted_tool_calls,u.model_calls,u.validation_retries)!=
            (len(self.steps),len(calls),len(self.attempts),sum(a.validation_retry for a in self.attempts))):
            raise ValueError("Unreconciled run usage")
        if (u.executed_steps>b.max_plan_steps or u.admitted_tool_calls>b.max_total_tool_calls or
            u.model_calls>b.max_model_calls or u.validation_retries>b.max_validation_retries or
            any(len(r.result.call_ids)>b.max_step_tool_calls for r in self.steps)):
            raise ValueError("Run budget exceeded")
        if self.plans!=(tuple([self.planner.planned]) if self.planner and self.planner.planned else ()) + tuple(
            r.replacement for r in self.replans if r.replacement):
            raise ValueError("Plan history does not match decisions")
        if [p.plan.revision for p in self.plans]!=list(range(len(self.plans))):
            raise ValueError("Plan revisions must append")
        history={}; active=self.plans[0] if self.plans else None
        completed=set(); executed=set()
        if len(self.replans)>len(self.steps) or len(self.steps)-len(self.replans)>1:
            raise ValueError("Missing or excess replanner lifecycle")
        for i,r in enumerate(self.steps):
            if not active: raise ValueError("No active plan")
            for s in active.plan.steps:
                if s.step_id in history and history[s.step_id]!=s:
                    raise ValueError("Step definition changed")
                history[s.step_id]=s
            remaining=[s for s in active.plan.steps if s.step_id not in executed]
            if not remaining: raise ValueError("No remaining step")
            s=remaining[0]
            if (r.result.run_id,r.result.plan_id,r.result.step_id,r.result.output_kind)!=(m.run_id,active.plan.plan_id,s.step_id,s.expected_output) or not set(s.prerequisite_result_ids)<=completed:
                raise ValueError("Execution not next eligible planned step")
            if any(c.run_id!=m.run_id or c.step_id!=s.step_id or c.tool not in s.tool_hints
                   for c in (p.request for p in r.proposals if p.request)):
                raise ValueError("Dispatch not authorized by step")
            executed.add(s.step_id)
            if r.result.status=="completed": completed.add(r.result.result_id)
            if i<len(self.replans):
                o=self.replans[i]; d=o.decision
                if o.after_result_id!=r.result.result_id or (d and (d.run_id!=m.run_id or d.current_plan_id!=active.plan.plan_id)):
                    raise ValueError("Replan does not follow exact step")
                if o.replacement:
                    if o.replacement.plan.revision!=active.plan.revision+1 or set(o.replacement.plan.prior_result_ids)!=completed or len(executed)+len(o.replacement.plan.steps)>b.max_plan_steps:
                        raise ValueError("Invalid revised budget or completed prerequisite inventory")
                    if any(s.step_id in executed or (s.step_id in history and s!=history[s.step_id]) for s in o.replacement.plan.steps):
                        raise ValueError("Repeated or redefined completed step")
                    active=o.replacement
                if (not d or d.action=="finish") and i!=len(self.steps)-1:
                    raise ValueError("Execution after failed/finish decision")
        if self.coverage!=checklist(self.plans,self.steps):
            raise ValueError("Coverage does not match credited results")
        missing=sum(a.usage is None for a in self.attempts)
        tokens=sum(a.usage.total_tokens for a in self.attempts if a.usage) if self.attempts and not missing else None
        if (self.usage_missing_calls,self.reported_tokens)!=(missing,tokens):
            raise ValueError("Token totals unavailable or inconsistent")
        if self.reported_token_limit is not None and self.reported_token_limit<=0:
            raise ValueError("Invalid token limit")
        if (self.status in ("running","completed"))!=(self.reason is None):
            raise ValueError("Terminal reason mismatch")
        allowed_reasons={"running":{None},"completed":{None},"partial":{"unmet_sections"},
            "failed":{"model_identity_mismatch","model_unavailable","rate_limit","permanent_source_error","invalid_tool_output","no_credited_sections"},
            "exhausted":{"deadline","model_budget","tool_budget","step_budget","reported_token_budget","recursion_limit","validation_exhausted"},
            "cancelled":{"cancelled"}}
        if self.reason not in allowed_reasons[self.status] or (self.reason=="no_credited_sections" and any(c.evidence_ids for c in self.coverage)):
            raise ValueError("Terminal code contradicts research outcome")
        if self.status in ("completed","partial") and (self.status!=finish_status(self.coverage) or self.quarantined or not self.replans or not self.replans[-1].decision or self.replans[-1].decision.finish_status!=self.status):
            raise ValueError("False complete or partial research claim")
        if self.status in ("completed","partial") and u.elapsed_ms>b.max_wall_seconds*1000:
            raise ValueError("Successful research cannot exceed deadline")
        if self.report_handoff and (self.status not in ("completed","partial") or self.quarantined):
            raise ValueError("Unsafe report handoff")
        prior=BudgetUsage()
        for i,e in enumerate(self.events,1):
            if e.ordinal!=i or any(getattr(e.usage,k)<getattr(prior,k) or getattr(e.usage,k)>getattr(u,k) for k in BudgetUsage.model_fields):
                raise ValueError("Nonmonotonic event accounting")
            prior=e.usage
        if self.events and any(getattr(prior,k)!=getattr(u,k) for k in BudgetUsage.model_fields if k!="elapsed_ms"):
            raise ValueError("Final event counts must match snapshot")
        return self


class RunTrace(Contract):
    state: ResearchSnapshot
    ledger: RegistrySnapshot

    @model_validator(mode="after")
    def shape(self):
        if self.state.manifest.dataset_sha256!=self.ledger.dataset_sha256:
            raise ValueError("Mixed run and dataset")
        ids=tuple(t for r in self.state.steps for t in r.verified_tool_ids)
        actual=tuple(t.tool_id for t in self.ledger.tools)
        if (not self.state.quarantined and ids!=actual) or (self.state.quarantined and ids!=actual[:len(ids)]):
            raise ValueError("Unaccounted ledger; quarantine must be explicit")
        if not self.state.events or self.state.events[-1].node not in ("report_handoff","guard"):
            raise ValueError("Missing terminal trace event")
        if self.state.report_handoff!=(self.state.status in ("completed","partial") and not self.state.quarantined):
            raise ValueError("Terminal report handoff mismatch")
        if self.state.status=="running":
            raise ValueError("Trace must be terminal")
        end=self.state.events[-1]
        if end.node=="report_handoff":
            if end.transition!="returned" or end.code!=("ready" if self.state.report_handoff else "withheld"):
                raise ValueError("Terminal handoff event contradicts state")
            terminal=next((e for e in reversed(self.state.events[:-1]) if e.node in ("finish","fail") and e.transition=="returned"),None)
            if not terminal or (terminal.code!=self.state.status and self.state.reason not in ("deadline","cancelled")):
                raise ValueError("Terminal graph event contradicts state")
        elif self.state.reason!="recursion_limit" or end.code!="recursion_limit":
            raise ValueError("Wrong outer guard status")
        return self


class GraphState(TypedDict):
    research: ResearchSnapshot
    route: str


class ResearchSession:
    """One local run, one private cache, one ledger, one budget. No resume API.

    A fresh manifest with a distinct run_key is required for each new run.
    Cancellation drains the blocking call before a terminal snapshot.
    """
    def __init__(self, manifest, model, *, fixture=None, runner=None, cancel=None,
                 reported_token_limit=None, recursion_limit=RECURSION_LIMIT):
        self.manifest=RunManifest.model_validate_json(manifest.model_dump_json())
        self.model=model; self.fixture=fixture; self.runner=runner
        self.budget=ModelBudget(self.manifest.budget,cancel=cancel,reported_token_limit=reported_token_limit)
        if type(recursion_limit) is not int or not 1<=recursion_limit<=RECURSION_LIMIT:
            raise ValueError("Invalid graph recursion limit")
        self.recursion_limit=recursion_limit; self._lock=Lock(); self._used=False
        self.planner=None; self.plans=(); self.steps=(); self.replans=(); self.events=()
        self.status="running"; self.reason=None; self.handoff=False; self.registry=None

    def usage(self):
        return BudgetUsage(executed_steps=len(self.steps),admitted_tool_calls=self.registry.call_count if self.registry else 0,
            model_calls=len(self.budget.attempts),validation_retries=sum(a.validation_retry for a in self.budget.attempts),
            elapsed_ms=int((monotonic()-self.budget.started)*1000))

    def snapshot(self):
        missing=sum(a.usage is None for a in self.budget.attempts)
        return ResearchSnapshot(manifest=self.manifest,planner=self.planner,plans=self.plans,steps=self.steps,
            replans=self.replans,attempts=tuple(self.budget.attempts),events=self.events,usage=self.usage(),
            status=self.status,reason=self.reason,coverage=checklist(self.plans,self.steps),
            reported_token_limit=self.budget.reported_token_limit,
            reported_tokens=sum(a.usage.total_tokens for a in self.budget.attempts if a.usage) if self.budget.attempts and not missing else None,
            usage_missing_calls=missing,report_handoff=self.handoff,quarantined=bool(self.registry and self.registry.poisoned))

    def enter(self,state,node,code):
        # The graph carries the immutable accounting prefix; service handles
        # stay session-local and cannot diverge from the graph's inputs.
        previous=state["research"]
        if (state["route"]!=node or previous.manifest!=self.manifest or previous.plans!=self.plans
            or previous.steps!=self.steps or previous.replans!=self.replans or previous.events!=self.events
            or previous.attempts!=tuple(self.budget.attempts) or previous.status!=self.status
            or previous.usage.model_dump(exclude={"elapsed_ms"})!=self.usage().model_dump(exclude={"elapsed_ms"})):
            raise ValueError("Graph state and run-local accounting diverged")
        self.event(node,"entered",code)

    def event(self,node,transition,code):
        self.events=(*self.events,RunEvent(ordinal=len(self.events)+1,node=node,transition=transition,code=code,
            usage=self.usage(),plan_id=self.plans[-1].plan.plan_id if self.plans else None,
            result_id=self.steps[-1].result.result_id if self.steps else None))

    def output(self,node,route,code):
        self.event(node,"returned",code)
        return {"research":self.snapshot(),"route":route}

    def stop(self):
        reason=self.budget.stop_reason
        if reason: return reason
        if self.registry.call_count>=self.manifest.budget.max_total_tool_calls: return "tool_budget"
        return None

    def stop_as(self,reason):
        self.reason=reason
        self.status=("cancelled" if reason=="cancelled" else "exhausted" if reason in
            ("deadline","model_budget","tool_budget","step_budget","reported_token_budget","recursion_limit","validation_exhausted") else "failed")

    def validate_node(self,state):
        self.enter(state,"validate","initial")
        if self.manifest.model!=self.model.name:
            self.stop_as("model_identity_mismatch")
        elif self.budget.stop_reason:
            self.stop_as(self.budget.stop_reason)
        return self.output("validate","plan" if self.status=="running" else "fail",self.reason or "validated")

    def plan_node(self,state):
        self.enter(state,"plan","initial_plan")
        self.planner=plan_research(self.manifest,self.registry.suite.bundle,self.model,self.budget)
        if self.planner.planned: self.plans=(self.planner.planned,)
        if self.stop(): self.stop_as(self.stop())
        elif not self.plans:
            last=self.budget.attempts[-1].status if self.budget.attempts else "unavailable"
            self.stop_as("rate_limit" if last=="rate_limit" else "validation_exhausted" if last=="invalid" else "model_unavailable")
        return self.output("plan","execute" if self.status=="running" else "fail",self.reason or "plan_accepted")

    def execute_node(self,state):
        self.enter(state,"execute","next_step")
        if self.stop():
            self.stop_as(self.stop())
            return self.output("execute","fail",self.reason)
        if len(self.steps)>=self.manifest.budget.max_plan_steps:
            self.stop_as("step_budget")
            return self.output("execute","fail",self.reason)
        planned=self.plans[-1]
        done={r.result.step_id for r in self.steps}
        step=next(s for s in planned.plan.steps if s.step_id not in done)
        receipt=execute_step(planned,step.step_id,self.registry,self.model,self.budget)
        self.steps=(*self.steps,receipt)
        if self.registry.poisoned: self.stop_as("invalid_tool_output")
        elif self.stop(): self.stop_as(self.stop())
        elif receipt.termination in ("model_unavailable","rate_limit","validation_exhausted","permanent_source_error"):
            self.stop_as(receipt.termination)
        else:
            errors={d for p in receipt.proposals for d in p.diagnostics}
            if errors&{"permission","authentication","live_disabled","rate_limit","quota","cancelled"}:
                self.stop_as("rate_limit" if "rate_limit" in errors else "permanent_source_error" if errors&{"permission","authentication","live_disabled","quota"} else "cancelled")
        return self.output("execute","replan" if self.status=="running" else "fail",self.reason or receipt.result.status)

    def replan_node(self,state):
        self.enter(state,"replan","after_step")
        if self.stop():
            self.stop_as(self.stop())
            return self.output("replan","fail",self.reason)
        outcome=replan(self.plans,self.steps,self.registry,self.model,self.budget)
        self.replans=(*self.replans,outcome)
        if outcome.replacement:
            self.plans=(*self.plans,outcome.replacement)
            # Only the validated graph transition can adopt a new immutable plan.
            # Same registry, budget and receipts; executor still rejects arbitrary swaps.
            self.registry.planned=outcome.replacement
        if not outcome.decision:
            last=self.budget.attempts[-1].status if outcome.attempts else "unavailable"
            self.stop_as(self.stop() or ("rate_limit" if last=="rate_limit" else "validation_exhausted" if last=="invalid" else "model_unavailable"))
            route="fail"
        elif self.budget.cancel.is_set() or self.budget.remaining_seconds<=0 or self.budget.token_stop:
            self.stop_as(self.budget.stop_reason); route="fail"
        elif outcome.decision.action=="finish":
            route="finish"
        elif len(self.steps)>=self.manifest.budget.max_plan_steps:
            self.stop_as("step_budget"); route="fail"
        elif self.stop():
            self.stop_as(self.stop()); route="fail"
        else: route="execute"
        return self.output("replan",route,self.reason or outcome.decision.action)

    def finish_node(self,state):
        self.enter(state,"finish","coverage_review")
        if self.budget.cancel.is_set() or self.budget.remaining_seconds<=0:
            self.stop_as("cancelled" if self.budget.cancel.is_set() else "deadline")
        else:
            self.status=finish_status(checklist(self.plans,self.steps))
            self.reason=None if self.status=="completed" else "unmet_sections" if self.status=="partial" else "no_credited_sections"
        return self.output("finish","report_handoff",self.status)

    def fail_node(self,state):
        self.enter(state,"fail",self.reason)
        return self.output("fail","report_handoff",self.status)

    def handoff_node(self,state):
        self.enter(state,"report_handoff","research_only")
        if self.budget.cancel.is_set() or self.budget.remaining_seconds<=0:
            self.stop_as("cancelled" if self.budget.cancel.is_set() else "deadline")
        self.handoff=self.status in ("completed","partial") and not self.registry.poisoned
        return self.output("report_handoff","end","ready" if self.handoff else "withheld")

    def _compile(self):
        graph=StateGraph(GraphState)
        for name,fn in (("validate",self.validate_node),("plan",self.plan_node),("execute",self.execute_node),
            ("replan",self.replan_node),("finish",self.finish_node),("fail",self.fail_node),("report_handoff",self.handoff_node)):
            graph.add_node(name,fn)
        graph.add_edge(START,"validate")
        for name,routes in (("validate",("plan","fail")),("plan",("execute","fail")),
            ("execute",("replan","fail")),("replan",("execute","finish","fail"))):
            graph.add_conditional_edges(name,lambda s:s["route"],{route:route for route in routes})
        graph.add_edge("finish","report_handoff"); graph.add_edge("fail","report_handoff")
        graph.add_edge("report_handoff",END)
        return graph.compile()

    def run(self):
        with self._lock:
            if self._used: raise ValueError("Research session is single-use; resume/restart is not supported")
            self._used=True
        with TemporaryDirectory(prefix="equity-research-run-") as root:
            policy=RuntimePolicy(backoff_seconds=0)
            fixture=self.fixture or FixtureAdapter.from_generated()
            suite=ToolSuite(ProviderGateway(policy=policy,cache=DiskCache(policy,Path(root)),fixture=fixture,runner=self.runner))
            self.registry=EvidenceRegistry(self.manifest,suite)
            try:
                with tracing_context(enabled=False):
                    self._compile().invoke({"research":self.snapshot(),"route":"validate"},
                        config={"recursion_limit":self.recursion_limit})
            except GraphRecursionError:
                self.stop_as("recursion_limit")
                self.handoff=False
                self.event("guard","guarded","recursion_limit")
            # All synchronous calls have returned; source workers are drained
            # by the gateway before it publishes a terminal transport audit.
            return RunTrace(state=self.snapshot(),ledger=suite.snapshot())
