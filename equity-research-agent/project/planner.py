"""Initial structured planner. No execution, replan or report synthesis."""
from __future__ import annotations

from typing import Literal
from datetime import date
from pydantic import Field, model_validator

from agent_model import ModelAttempt, ModelBudget
from data_contracts import Contract, Identity, ToolName, stable_id
from research_state import (BudgetUsage, Plan, ResearchState, RunManifest, SectionName,
    OutputKind, Step, REQUIRED_SECTIONS)
from tool_registry import bundle_hash, pinned_bundle_hash

# Primary research topics have deterministic contracts and permitted tools.
# The two cross-cutting sections may be attached to a primary step, or investigated
# explicitly with source tools. No model-authored commands or prose goals.
POLICY = {
    "business_overview": ("metadata", ("get_financials",), "Retrieve verified issuer business metadata."),
    "historical_revenue": ("financials", ("get_financials", "python_calc"), "Retrieve annual revenue and calculate growth across verified fiscal intervals."),
    "margins": ("calculations", ("python_calc",), "Calculate latest eligible gross, operating and net margins from verified annual statements."),
    "price_vs_benchmark": ("prices", ("get_price_history", "python_calc"), "Retrieve target and benchmark prices and calculate aligned price-only returns and difference."),
    "peer_valuation": ("peers", ("get_peers_metrics",), "Retrieve approved peers and compare eligible historical valuation measures."),
    "recent_news_catalysts": ("news", ("search_news",), "Retrieve attributable recent articles; note uncertainty, not causal predictions."),
    "risks_limitations": ("evidence", ("get_financials",), "Inspect financial coverage and source limitations without predicting outcomes."),
    "data_provenance": ("evidence", ("get_financials",), "Inspect actual source capture, cutoff and observation provenance."),
}
PRIMARY = set(REQUIRED_SECTIONS[:6])
CROSS = set(REQUIRED_SECTIONS[6:])
DEPENDENCIES = {"margins": ("historical_revenue",)}


def review_date(key):
    """A distinct past fiscal-period margin investigation; never free-form."""
    if key.startswith("margin_review_"):
        try:
            value = date.fromisoformat(key.removeprefix("margin_review_"))
            if key == "margin_review_" + value.isoformat():
                return value
        except ValueError:
            pass
    return None


def policy_for(key):
    if key in POLICY:
        return POLICY[key]
    on = review_date(key)
    if on is None:
        raise ValueError("Unknown step topic")
    return ("calculations", ("python_calc",),
            f"Calculate reported gross, operating and net margins for fiscal period ending {on.isoformat()}.")


def dependencies_for(key):
    return ("historical_revenue",) if review_date(key) else DEPENDENCIES.get(key, ())


class StepDraft(Contract):
    key: SectionName
    sections: tuple[SectionName, ...] = Field(min_length=1, max_length=3)
    tool_hints: tuple[ToolName, ...] = Field(min_length=1, max_length=5)
    expected_output: OutputKind
    prerequisite_keys: tuple[SectionName, ...] = Field(max_length=2)


class PlanDraft(Contract):
    steps: tuple[StepDraft, ...] = Field(min_length=6, max_length=10)


class PlannedResearch(Contract):
    plan: Plan
    sections: tuple[tuple[SectionName, ...], ...]

    @model_validator(mode="after")
    def coverage(self):
        if len(self.sections) != len(self.plan.steps):
            raise ValueError("Initial plan coverage mismatch")
        keys = [s.step_key for s in self.plan.steps]
        if (self.plan.revision == 0 and not PRIMARY <= set(keys)) or len(keys) != len(set(keys)):
            raise ValueError("Missing or duplicated primary topic")
        flattened = [name for group in self.sections for name in group]
        if self.plan.revision == 0 and sorted(flattened) != sorted(REQUIRED_SECTIONS):
            raise ValueError("Exactly eight report sections must be covered once")
        for step, group in zip(self.plan.steps, self.sections, strict=True):
            key = step.step_key
            if review_date(key):
                if self.plan.revision == 0 or group != ("risks_limitations",):
                    raise ValueError("Historical investigation requires amendment")
            elif key not in POLICY or not group or key not in group or set(group)-{key}-CROSS:
                raise ValueError("Unsupported section assignment")
            output, tools, goal = policy_for(key)
            required = tuple(stable_id("stepresult", self.plan.run_id,
                stable_id("step", self.plan.run_id, dep)) for dep in dependencies_for(key))
            if (step.goal, step.expected_output, step.tool_hints, step.prerequisite_result_ids) != (goal, output, tools, required):
                raise ValueError("Step policy or prerequisite mismatch")
        return self


class PlannerOutcome(Contract):
    status: Literal["completed", "failed"]
    planned: PlannedResearch | None
    attempts: tuple[ModelAttempt, ...]
    reason: Literal["model_or_validation_unavailable"] | None

    @model_validator(mode="after")
    def shape(self):
        if (self.status=="completed") != (self.planned is not None and self.reason is None):
            raise ValueError("Inconsistent planner outcome")
        if self.status=="failed" and (self.planned is not None or self.reason is None):
            raise ValueError("Failed planner cannot supply a plan")
        return self


def validate_manifest(manifest, bundle):
    manifest = RunManifest.model_validate_json(manifest.model_dump_json())
    if (manifest.mode!="fictional" or manifest.architecture!="plan_and_execute" or
        manifest.dataset_sha256!=bundle_hash(bundle) or manifest.dataset_sha256!=pinned_bundle_hash() or
        manifest.budget.max_plan_steps<6):
        raise ValueError("Requires current pinned fictional planning run with sufficient plan budget")
    ResearchState(manifest=manifest, data=bundle, status="pending", usage=BudgetUsage())
    return manifest


def materialize(draft, manifest):
    if len(draft.steps)>manifest.budget.max_plan_steps:
        raise ValueError("Plan exceeds run budget")
    steps = []
    for d in draft.steps:
        spec = POLICY[d.key]
        if d.prerequisite_keys!=DEPENDENCIES.get(d.key, ()) or d.tool_hints!=spec[1] or d.expected_output!=spec[0]:
            raise ValueError("Invalid tool, output or dependency for topic")
        steps.append(Step(step_id=stable_id("step",manifest.run_id,d.key), run_id=manifest.run_id,
            step_key=d.key, goal=spec[2], tool_hints=d.tool_hints, expected_output=d.expected_output,
            prerequisite_result_ids=tuple(stable_id("stepresult",manifest.run_id,stable_id("step",manifest.run_id,k))
                for k in d.prerequisite_keys)))
    plan = Plan(plan_id=stable_id("plan",manifest.run_id,0),run_id=manifest.run_id,revision=0,steps=tuple(steps))
    return PlannedResearch(plan=plan,sections=tuple(d.sections for d in draft.steps))


def plan_research(manifest, bundle, model, budget: ModelBudget):
    manifest=validate_manifest(manifest,bundle)
    if budget.budget!=manifest.budget:
        raise ValueError("Model budget does not match run")
    before=len(budget.attempts)
    symbols={s.security_id:s.symbol for s in bundle.securities}
    payload={"target":symbols[manifest.target_id],"peers":[symbols[p] for p in manifest.peer_ids],
        "benchmark":symbols.get(manifest.benchmark_id),"as_of":manifest.as_of.isoformat(),
        "required_sections":REQUIRED_SECTIONS,"policy":POLICY,"dependencies":DEPENDENCIES,
        "max_steps":min(10,manifest.budget.max_plan_steps)}
    planned=budget.ask(model,PlanDraft,"planner",
        "Choose an ordered initial educational research plan of 6–10 meaningful steps. "
        "Use all six primary topics exactly once; assign risks_limitations and data_provenance exactly once "
        "as cross-cutting sections or dedicated steps. Use exact allowed hints, expected output and prerequisites. "
        "Dependencies must precede consumers. Only structured planning; no facts, instructions, recommendations or calls.",
        payload,lambda draft:materialize(draft,manifest))
    return PlannerOutcome(status="completed" if planned else "failed",planned=planned,
        attempts=tuple(budget.attempts[before:]),reason=None if planned else "model_or_validation_unavailable")
