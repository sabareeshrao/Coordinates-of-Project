"""Structured remaining-plan revisions, grounded in already admitted records."""
from __future__ import annotations

from typing import Literal
from pydantic import Field, model_validator

from agent_model import ModelAttempt
from data_contracts import Contract, Identity, Observation, ShortText, stable_id
from planner import PlannedResearch, dependencies_for, policy_for, review_date
from research_state import Plan, ReplanDecision, Step, REQUIRED_SECTIONS, SectionName


class Coverage(Contract):
    section: SectionName
    status: Literal["available", "partial", "unavailable"]
    evidence_ids: tuple[Identity, ...] = ()
    reason: ShortText | None = None

    @model_validator(mode="after")
    def shape(self):
        if (self.status == "unavailable") != (not self.evidence_ids):
            raise ValueError("Coverage must reflect actual credited evidence")
        if (self.status == "available") != (self.reason is None):
            raise ValueError("Incomplete coverage needs reason")
        return self


def checklist(plans, receipts):
    """A research coverage checklist, NOT a generated/validated final report."""
    groups = {s.step_id: group for p in plans for s, group in zip(p.plan.steps, p.sections, strict=True)}
    result=[]
    for name in REQUIRED_SECTIONS:
        relevant=[r for r in receipts if name in groups[r.result.step_id] and r.result.evidence_ids]
        evidence=tuple(sorted({e for r in relevant for e in r.result.evidence_ids}))
        # Cross-cutting sections are supported by actual verified typed evidence;
        # a dated margin investigation adds risk evidence, not a primary section.
        status=("available" if any(r.result.status=="completed" for r in relevant)
            else "partial" if evidence else "unavailable")
        result.append(Coverage(section=name,status=status,evidence_ids=evidence,
            reason=None if status=="available" else "incomplete_verified_evidence" if evidence else "no_credited_evidence"))
    return tuple(result)


def finish_status(coverage):
    return ("completed" if all(c.status=="available" for c in coverage)
        else "partial" if any(c.evidence_ids for c in coverage) else "failed")


class ReplanDraft(Contract):
    action: Literal["continue", "modify", "finish"]
    remaining_keys: tuple[ShortText, ...] = Field(max_length=12)
    reason: Literal["continue_remaining", "reorder_remaining", "investigate_prior_margins",
                    "remove_blocked_dependencies", "finish_coverage_review"]

    @model_validator(mode="after")
    def shape(self):
        if (self.action=="modify") != bool(self.remaining_keys):
            raise ValueError("Only modification supplies a nonempty remaining plan")
        if len(set(self.remaining_keys))!=len(self.remaining_keys):
            raise ValueError("Repeated step")
        allowed={"continue":{"continue_remaining"},"modify":{"reorder_remaining","investigate_prior_margins","remove_blocked_dependencies"},
            "finish":{"finish_coverage_review"}}
        if self.reason not in allowed[self.action]:
            raise ValueError("Reason disagrees with action")
        return self


class ReplanOutcome(Contract):
    after_result_id: Identity
    decision: ReplanDecision | None
    replacement: PlannedResearch | None
    attempts: tuple[ModelAttempt, ...]
    amendment_evidence_ids: tuple[Identity, ...] = ()
    blocked_step_ids: tuple[Identity, ...] = ()

    @model_validator(mode="after")
    def shape(self):
        if (self.replacement is not None)!=(self.decision is not None and self.decision.action=="modify"):
            raise ValueError("Replacement requires accepted modification")
        if self.decision and self.decision.after_result_id!=self.after_result_id:
            raise ValueError("Wrong decision result")
        if self.replacement and self.replacement.plan.plan_id!=self.decision.replacement_plan_id:
            raise ValueError("Wrong replacement identity")
        if self.amendment_evidence_ids and not self.replacement:
            raise ValueError("No evidence trigger without amendment")
        return self


def options(planned, receipts, registry):
    executed={r.result.step_id:r.result for r in receipts}
    done={r.result.result_id for r in receipts if r.result.status=="completed"}
    unavailable={r.result.result_id for r in receipts if r.result.status!="completed"}
    remaining=[s for s in planned.plan.steps if s.step_id not in executed]
    viable=[]; blocked=[]
    for s in remaining:
        if set(s.prerequisite_result_ids)&unavailable:
            blocked.append(s.step_id)
            unavailable.add(stable_id("stepresult",s.run_id,s.step_id))
        else:
            viable.append(s)
    # Only a completed revenue prerequisite can authorize new dated work.
    revenue_id=stable_id("stepresult",planned.plan.run_id,stable_id("step",planned.plan.run_id,"historical_revenue"))
    candidates={}
    if revenue_id in done:
        receipt=next(r for r in receipts if r.result.result_id==revenue_id)
        by_date={}
        for tid in receipt.verified_tool_ids:
            for obj,e in registry.uses[tid].values():
                if isinstance(obj,Observation) and obj.context.metric in ("revenue","gross_profit","operating_income","net_income"):
                    if obj.context.security_id==registry.manifest.target_id:
                        by_date.setdefault(obj.context.basis.end,{})[obj.context.metric]=e.evidence_id
        # Existing margins step covers the latest fiscal observation. Past
        # periods can be distinct additional investigations, without redoing it.
        dates=sorted(by_date)
        for on in dates[:-1]:
            values=by_date[on]
            key="margin_review_"+on.isoformat()
            if set(values)=={"revenue","gross_profit","operating_income","net_income"} and stable_id("step",planned.plan.run_id,key) not in executed:
                candidates[key]=tuple(sorted(values.values()))
    return remaining,viable,tuple(blocked),candidates


def validate_change(draft, planned, receipts, registry, coverage):
    m=registry.manifest; run=m.run_id
    remaining,viable,blocked,candidates=options(planned,receipts,registry)
    after=receipts[-1].result.result_id
    fields=dict(decision_id=stable_id("decision",run,after),run_id=run,after_result_id=after,
        current_plan_id=planned.plan.plan_id,action=draft.action,reason=draft.reason)
    if draft.action=="finish":
        return ReplanDecision(**fields,finish_status=finish_status(coverage)),None,(),blocked
    if draft.action=="continue":
        if not remaining or remaining[0].step_id in blocked:
            raise ValueError("No eligible next step")
        return ReplanDecision(**fields),None,(),blocked
    keys=draft.remaining_keys
    existing={s.step_key:s for s in viable}
    # A modification cannot silently discard eligible future sections. Blocked
    # dependencies remain explicit in the recorded checklist and decision.
    if not set(existing)<=set(keys) or set(keys)-set(existing)-set(candidates):
        raise ValueError("Unknown, completed, blocked or dropped eligible step")
    if len(receipts)+len(keys)>m.budget.max_plan_steps:
        raise ValueError("Total execution cap, not a fresh plan cap")
    if keys==tuple(s.step_key for s in remaining):
        raise ValueError("No-progress replacement")
    new_keys=set(keys)-set(existing)
    if (draft.reason=="investigate_prior_margins")!=bool(new_keys):
        raise ValueError("Investigation reason requires new evidence-backed periods")
    if draft.reason=="remove_blocked_dependencies" and not blocked:
        raise ValueError("No blocked dependency to remove")
    groups={s.step_id:g for s,g in zip(planned.plan.steps,planned.sections,strict=True)}
    steps=[]; sections=[]; trigger=[]
    for key in keys:
        if key in existing:
            s=existing[key]; group=groups[s.step_id]
        else:
            output,tools,goal=policy_for(key)
            s=Step(step_id=stable_id("step",run,key),run_id=run,step_key=key,goal=goal,
                expected_output=output,tool_hints=tools,prerequisite_result_ids=tuple(
                    stable_id("stepresult",run,stable_id("step",run,dep)) for dep in dependencies_for(key)))
            group=("risks_limitations",); trigger.extend(candidates[key])
        steps.append(s); sections.append(group)
    revision=planned.plan.revision+1
    new=PlannedResearch(plan=Plan(plan_id=stable_id("plan",run,revision),run_id=run,revision=revision,
        prior_result_ids=tuple(r.result.result_id for r in receipts if r.result.status=="completed"),
        steps=tuple(steps)),sections=tuple(sections))
    return ReplanDecision(**fields,replacement_plan_id=new.plan.plan_id),new,tuple(sorted(set(trigger))),blocked


def replan(plans, receipts, registry, model, budget):
    planned=plans[-1]; coverage=checklist(plans,receipts)
    remaining,viable,blocked,candidates=options(planned,receipts,registry)
    before=len(budget.attempts)
    # No raw prose or full transcript. Relevant quantities/dates from the
    # completed revenue step are sufficient to decide on a dated investigation.
    revenue=next((r for r in receipts if r.result.step_id==stable_id("step",registry.manifest.run_id,"historical_revenue")),None)
    fiscal=[]
    if revenue and revenue.result.status=="completed":
        for tid in revenue.verified_tool_ids:
            for obj,e in registry.uses[tid].values():
                if isinstance(obj,Observation) and obj.context.metric in ("revenue","gross_profit","operating_income","net_income"):
                    fiscal.append({"metric":obj.context.metric,"period":obj.context.basis.end.isoformat(),
                        "quantity":obj.quantity.model_dump(mode="json"),"evidence_id":e.evidence_id})
    payload={"after_result_id":receipts[-1].result.result_id,"last_status":receipts[-1].result.status,
        "coverage":[c.model_dump(mode="json",exclude={"evidence_ids"}) for c in coverage],
        "remaining_keys":[s.step_key for s in remaining],"eligible_keys":[s.step_key for s in viable],
        "blocked_step_ids":blocked,"candidate_investigations":candidates,"fiscal_observations":fiscal,
        "remaining_step_budget":registry.manifest.budget.max_plan_steps-len(receipts)}
    value=budget.ask(model,ReplanDraft,"replanner",
        "Choose continue, modify remaining steps, or finish educational research. Only listed keys; "
        "preserve every eligible core step on modification and order prerequisites first. "
        "Optional past margin investigations must be supported by the supplied fiscal data. "
        "Finish status and coverage are determined by code; never author numbers, advice or instructions.",
        payload,lambda d:validate_change(d,planned,receipts,registry,coverage))
    d,p,e,b=value if value else (None,None,(),blocked)
    return ReplanOutcome(after_result_id=receipts[-1].result.result_id,decision=d,replacement=p,
        attempts=tuple(budget.attempts[before:]),amendment_evidence_ids=e,blocked_step_ids=b)
