"""Agent and reporting state validation, without implementing models, graph or execution."""
from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal

from pydantic import Field, field_validator, model_validator

from data_contracts import (
    Contract, DataBundle, Digest, Identity, MetricContext, Mode, Quantity, SCHEMA_VERSION,
    ShortText, Text, ToolName, canonical_json, digest_text, distinct, index_unique,
    lookup, parse_canonical_json, require_id, stable_id, utc,
)

RunStatus = Literal["pending", "running", "completed", "partial", "failed", "cancelled", "exhausted"]
SectionName = Literal["business_overview", "historical_revenue", "margins", "price_vs_benchmark",
                      "peer_valuation", "recent_news_catalysts", "risks_limitations", "data_provenance"]
REQUIRED_SECTIONS = ("business_overview", "historical_revenue", "margins", "price_vs_benchmark",
                     "peer_valuation", "recent_news_catalysts", "risks_limitations", "data_provenance")
OutputKind = Literal["metadata", "financials", "prices", "peers", "news", "calculations", "evidence"]


class Budget(Contract):
    max_plan_steps: Annotated[int, Field(ge=1, le=12)] = 12
    max_step_tool_calls: Annotated[int, Field(ge=1, le=6)] = 6
    max_total_tool_calls: Annotated[int, Field(ge=1, le=72)] = 60
    max_model_calls: Annotated[int, Field(ge=1, le=100)] = 40
    max_validation_retries: Annotated[int, Field(ge=0, le=20)] = 6
    max_wall_seconds: Annotated[int, Field(ge=1, le=3600)] = 300

    @model_validator(mode="after")
    def coherent(self):
        if self.max_step_tool_calls > self.max_total_tool_calls:
            raise ValueError("Step tool-call cap cannot exceed whole-run cap")
        return self


class BudgetUsage(Contract):
    executed_steps: Annotated[int, Field(ge=0)] = 0
    admitted_tool_calls: Annotated[int, Field(ge=0)] = 0
    model_calls: Annotated[int, Field(ge=0)] = 0
    validation_retries: Annotated[int, Field(ge=0)] = 0
    elapsed_ms: Annotated[int, Field(ge=0)] = 0


class RunManifest(Contract):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    run_id: Identity
    run_key: ShortText
    mode: Mode
    architecture: Literal["plan_and_execute", "react"]
    target_id: Identity
    peer_ids: Annotated[tuple[Identity, ...], Field(max_length=3)]
    benchmark_id: Identity | None
    as_of: datetime
    created_at: datetime
    dataset_sha256: Digest | None
    model: ShortText | None
    budget: Budget

    _utc = field_validator("as_of", "created_at")(utc)

    @model_validator(mode="after")
    def identity(self):
        distinct(self.peer_ids, "peer ID")
        if self.target_id in self.peer_ids or self.benchmark_id in (self.target_id, *self.peer_ids):
            raise ValueError("Target, peers and benchmark cannot overlap")
        if self.as_of > self.created_at:
            raise ValueError("Research cutoff cannot follow run creation")
        if self.mode == "fictional" and self.dataset_sha256 is None:
            raise ValueError("Fictional run requires identified dataset")
        require_id(self.run_id, stable_id("run", self.run_key, self.architecture, self.mode, self.target_id,
                                         self.as_of.isoformat()))
        return self


class ToolRequest(Contract):
    call_id: Identity
    run_id: Identity
    ordinal: Annotated[int, Field(ge=1, le=72)]
    step_id: Identity | None
    tool: ToolName
    arguments_json: Annotated[str, Field(min_length=2, max_length=20000)]
    arguments_sha256: Digest
    requested_at: datetime

    _utc = field_validator("requested_at")(utc)

    @model_validator(mode="after")
    def identity(self):
        args = parse_canonical_json(self.arguments_json)
        if not isinstance(args, dict) or self.arguments_sha256 != digest_text(self.arguments_json):
            raise ValueError("Tool arguments must be an identified canonical JSON object")
        require_id(self.call_id, stable_id("call", self.run_id, self.ordinal))
        return self


class ToolResult(Contract):
    call_id: Identity
    status: Literal["completed", "partial", "failed", "blocked", "cancelled"]
    ended_at: datetime
    provenance_ids: tuple[Identity, ...] = ()
    record_ids: tuple[Identity, ...] = ()
    reason: Text | None = None
    cache_hit: bool = False

    _utc = field_validator("ended_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        distinct(self.provenance_ids, "tool provenance")
        distinct(self.record_ids, "tool result records")
        if self.status == "completed":
            if self.reason is not None or not self.provenance_ids and not self.record_ids:
                raise ValueError("Completed tool needs traceable result/provenance")
        elif self.reason is None:
            raise ValueError("Noncompleted tool requires a reason")
        if self.status in ("failed", "blocked", "cancelled") and self.record_ids:
            raise ValueError("Terminal unsuccessful tool cannot assert produced records")
        if self.cache_hit and (not self.provenance_ids or self.status not in ("completed", "partial")):
            raise ValueError("Cache hit requires usable saved provenance")
        if self.status == "blocked" and (self.provenance_ids or self.cache_hit):
            raise ValueError("Blocked call cannot claim a retrieval or cache hit")
        return self


class Step(Contract):
    step_id: Identity
    run_id: Identity
    step_key: ShortText
    goal: Text
    tool_hints: Annotated[tuple[ToolName, ...], Field(min_length=1, max_length=5)]
    expected_output: OutputKind
    prerequisite_result_ids: tuple[Identity, ...] = ()

    @model_validator(mode="after")
    def identity(self):
        require_id(self.step_id, stable_id("step", self.run_id, self.step_key))
        distinct(self.tool_hints, "tool hint")
        distinct(self.prerequisite_result_ids, "step prerequisite")
        if stable_id("stepresult", self.run_id, self.step_id) in self.prerequisite_result_ids:
            raise ValueError("Step cannot depend on itself")
        return self


class Plan(Contract):
    plan_id: Identity
    run_id: Identity
    revision: Annotated[int, Field(ge=0, le=12)]
    steps: Annotated[tuple[Step, ...], Field(max_length=12)]
    prior_result_ids: tuple[Identity, ...] = ()

    @model_validator(mode="after")
    def shape(self):
        if self.revision == 0 and (not 6 <= len(self.steps) <= 10 or self.prior_result_ids):
            raise ValueError("Initial plan must have 6–10 steps and no prior results")
        if self.revision > 0 and not self.steps:
            raise ValueError("Use finish decision, not an empty replacement plan")
        index_unique(self.steps, "step_id")
        distinct(self.prior_result_ids, "prior result")
        known = set(self.prior_result_ids)
        for step in self.steps:
            if step.run_id != self.run_id or not set(step.prerequisite_result_ids) <= known:
                raise ValueError("Unknown, cyclic, cross-run or out-of-order prerequisite")
            result = stable_id("stepresult", self.run_id, step.step_id)
            if result in known:
                raise ValueError("Cannot repeat already completed plan step")
            known.add(result)
        require_id(self.plan_id, stable_id("plan", self.run_id, self.revision))
        return self


class StepResult(Contract):
    result_id: Identity
    run_id: Identity
    step_id: Identity
    plan_id: Identity
    status: Literal["completed", "partial", "failed", "cancelled"]
    output_kind: OutputKind
    call_ids: tuple[Identity, ...]
    evidence_ids: tuple[Identity, ...] = ()
    reason: Text | None = None
    started_at: datetime
    ended_at: datetime

    _utc = field_validator("started_at", "ended_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        require_id(self.result_id, stable_id("stepresult", self.run_id, self.step_id))
        distinct(self.call_ids, "step tool calls")
        distinct(self.evidence_ids, "step evidence")
        if self.started_at > self.ended_at:
            raise ValueError("Invalid step time interval")
        if self.status == "completed":
            if self.reason is not None or not self.call_ids:
                raise ValueError("Completed step needs executed tool call")
        elif self.reason is None:
            raise ValueError("Noncompleted step requires reason")
        if self.status in ("failed", "cancelled") and self.evidence_ids:
            raise ValueError("Failed step cannot claim credited evidence")
        return self


class ReplanDecision(Contract):
    decision_id: Identity
    run_id: Identity
    after_result_id: Identity
    current_plan_id: Identity
    action: Literal["continue", "modify", "finish"]
    replacement_plan_id: Identity | None = None
    reason: Text
    finish_status: Literal["completed", "partial", "failed"] | None = None

    @model_validator(mode="after")
    def shape(self):
        if (self.action == "modify") != (self.replacement_plan_id is not None):
            raise ValueError("Only modify can have a replacement plan")
        if (self.action == "finish") != (self.finish_status is not None):
            raise ValueError("Only finish can give terminal status")
        if self.replacement_plan_id == self.current_plan_id:
            raise ValueError("Replacement plan must be different")
        require_id(self.decision_id, stable_id("decision", self.run_id, self.after_result_id))
        return self


class ModelClaim(Contract):
    claim_id: Identity
    run_id: Identity
    text: Text
    evidence_ids: tuple[Identity, ...] = ()
    review: Literal["proposed", "accepted_qualitative", "withheld"]
    reason: Text | None = None

    @model_validator(mode="after")
    def shape(self):
        distinct(self.evidence_ids, "claim evidence")
        if self.review == "accepted_qualitative" and not self.evidence_ids:
            raise ValueError("Qualitative review requires evidence")
        if (self.review == "withheld") != (self.reason is not None):
            raise ValueError("Withheld claim needs a reason")
        require_id(self.claim_id, stable_id("claim", self.run_id, self.text, list(self.evidence_ids)))
        return self


class FigureReference(Contract):
    figure_id: Identity
    record_id: Identity
    evidence_id: Identity
    context: MetricContext
    quantity: Quantity
    decimal_places: Annotated[int, Field(ge=0, le=12)]

    @model_validator(mode="after")
    def identity(self):
        require_id(self.figure_id, stable_id("fig", self.record_id, self.evidence_id,
                                             self.context.model_dump(mode="json"), self.decimal_places))
        return self


class ReportSection(Contract):
    name: SectionName
    status: Literal["available", "partial", "unavailable"]
    claim_ids: tuple[Identity, ...] = ()
    figure_ids: tuple[Identity, ...] = ()
    evidence_ids: tuple[Identity, ...] = ()
    reason: Text | None = None

    @model_validator(mode="after")
    def shape(self):
        for values in (self.claim_ids, self.figure_ids, self.evidence_ids):
            distinct(values, "section references")
        if self.status == "available":
            if self.reason is not None or not self.evidence_ids:
                raise ValueError("Available section needs evidence, no unavailable reason")
        elif self.reason is None:
            raise ValueError("Every partial/unavailable section requires a reason")
        if self.status == "partial" and not self.evidence_ids:
            raise ValueError("Partial section requires some approved evidence")
        if self.status == "unavailable" and any((self.claim_ids, self.figure_ids, self.evidence_ids)):
            raise ValueError("Unavailable section cannot claim approved evidence or figures")
        return self


class ReportSpec(Contract):
    run_id: Identity
    status: Literal["completed", "partial", "failed"]
    sections: tuple[ReportSection, ...]
    figures: tuple[FigureReference, ...] = ()
    disclaimer: Literal["Educational research only; not investment advice."] = "Educational research only; not investment advice."

    @model_validator(mode="after")
    def shape(self):
        if tuple(s.name for s in self.sections) != REQUIRED_SECTIONS:
            raise ValueError("Exactly eight unique sections in required order")
        figures = index_unique(self.figures, "figure_id")
        used = {key for s in self.sections for key in s.figure_ids}
        if set(figures) != used:
            raise ValueError("Report figures and section references must reconcile")
        complete = all(s.status == "available" for s in self.sections)
        if (self.status == "completed") != complete:
            raise ValueError("Completed report must have all eight available sections")
        if self.status == "failed" and any(s.status != "unavailable" for s in self.sections):
            raise ValueError("Failed report cannot claim available sections")
        if self.status == "partial" and all(s.status == "unavailable" for s in self.sections):
            raise ValueError("Report with no available/partial section is failed")
        return self


class ResearchState(Contract):
    manifest: RunManifest
    data: DataBundle
    status: RunStatus
    usage: BudgetUsage
    plans: tuple[Plan, ...] = ()
    requests: tuple[ToolRequest, ...] = ()
    tool_results: tuple[ToolResult, ...] = ()
    step_results: tuple[StepResult, ...] = ()
    decisions: tuple[ReplanDecision, ...] = ()
    claims: tuple[ModelClaim, ...] = ()
    report: ReportSpec | None = None
    reason: Text | None = None

    @model_validator(mode="after")
    def reconcile(self):
        m, data = self.manifest, self.data
        if m.mode != data.mode or m.as_of != data.as_of:
            raise ValueError("Run and data snapshot mode/cutoff mismatch")
        securities = index_unique(data.securities, "security_id")
        if lookup(securities, m.target_id, "target").kind != "issuer":
            raise ValueError("Target must be issuer")
        if any(lookup(securities, p, "peer").kind != "issuer" for p in m.peer_ids):
            raise ValueError("Peers must be issuers")
        if m.benchmark_id is not None and lookup(securities, m.benchmark_id, "benchmark").kind != "benchmark":
            raise ValueError("Benchmark must have benchmark identity")
        reqs = index_unique(self.requests, "call_id")
        results = index_unique(self.tool_results, "call_id")
        plans = index_unique(self.plans, "plan_id")
        step_results = index_unique(self.step_results, "result_id")
        distinct([r.step_id for r in self.step_results], "executed step")
        index_unique(self.decisions, "decision_id")
        claims = index_unique(self.claims, "claim_id")
        evidence = index_unique(data.evidence, "evidence_id")
        provenance = index_unique(data.provenance, "provenance_id")
        record_index = {
            **index_unique(data.observations, "observation_id"),
            **index_unique(data.calculations, "calculation_id"),
            **index_unique(data.news, "news_id"),
            **index_unique(data.actions, "action_id"),
            **index_unique(data.businesses, "business_id"),
        }
        if m.architecture == "react" and (self.plans or self.step_results or self.decisions):
            raise ValueError("Plain ReAct cannot claim planning events")
        if [p.revision for p in self.plans] != list(range(len(self.plans))):
            raise ValueError("Plan revisions must be contiguous")
        all_steps = {}
        for p in self.plans:
            if p.run_id != m.run_id or len(p.steps) > m.budget.max_plan_steps:
                raise ValueError("Plan belongs to wrong run or exceeds budget")
            for step in p.steps:
                if step.step_id in all_steps and all_steps[step.step_id] != step:
                    raise ValueError("Stable step identity cannot change meaning")
                all_steps[step.step_id] = step
            for result_id in p.prior_result_ids:
                prior = lookup(step_results, result_id, "prior result")
                if lookup(plans, prior.plan_id, "prior result plan").revision >= p.revision or prior.status != "completed":
                    raise ValueError("Replacement plan prior results must be completed in earlier revision")
        if len({r.ordinal for r in self.requests}) != len(reqs) or sorted(r.ordinal for r in self.requests) != list(range(1, len(reqs)+1)):
            raise ValueError("Call ordinals must be unique and contiguous within run")
        calls_by_step = {}
        for req in self.requests:
            if req.run_id != m.run_id or req.requested_at < m.created_at:
                raise ValueError("Tool call wrong run or before creation")
            if m.architecture == "plan_and_execute":
                step = lookup(all_steps, req.step_id, "call step")
                if req.tool not in step.tool_hints:
                    raise ValueError("Tool request outside declared step hints")
                calls_by_step.setdefault(step.step_id, set()).add(req.call_id)
            elif req.step_id is not None:
                raise ValueError("Plain ReAct request cannot have step ID")
        for r in self.tool_results:
            req = lookup(reqs, r.call_id, "tool request")
            if r.ended_at < req.requested_at:
                raise ValueError("Tool result precedes request")
            for pid in r.provenance_ids:
                p = lookup(provenance, pid, "tool provenance")
                if p.call_id != r.call_id or p.recorded_at > r.ended_at or p.recorded_at < req.requested_at:
                    raise ValueError("Tool provenance belongs to wrong call/time")
                if r.cache_hit != (p.origin == "cache_hit"):
                    raise ValueError("Cache-hit marker and provenance disagree")
            for rid in r.record_ids:
                record = lookup(record_index, rid, "tool result record")
                if hasattr(record, "provenance_id"):
                    original = lookup(provenance, record.provenance_id, "record provenance")
                    captures = [provenance[pid] for pid in r.provenance_ids]
                    if not any(p.payload_id == original.payload_id and p.source_id == original.source_id for p in captures):
                        raise ValueError("Tool result cannot claim unrelated source record")
        for p in data.provenance:
            if p.call_id is not None:
                lookup(reqs, p.call_id, "provenance request")
                if p.call_id in results and p.provenance_id not in results[p.call_id].provenance_ids:
                    raise ValueError("Terminal call did not account for provenance")
            if p.origin == "fixture_authored" and m.mode != "fictional":
                raise ValueError("Fixture provenance cannot enter live run")
        completed = set()
        for result in self.step_results:
            step = lookup(all_steps, result.step_id, "result step")
            plan = lookup(plans, result.plan_id, "result plan")
            if result.run_id != m.run_id or step not in plan.steps or result.output_kind != step.expected_output:
                raise ValueError("Step result does not match run/plan/expected output")
            if not set(step.prerequisite_result_ids) <= completed:
                raise ValueError("Step executed before successful prerequisites")
            if set(result.call_ids) != calls_by_step.get(step.step_id, set()):
                raise ValueError("Step result must account for all admitted calls")
            tool_results = [lookup(results, rid, "completed tool result") for rid in result.call_ids]
            if any(reqs[r.call_id].requested_at < result.started_at or r.ended_at > result.ended_at for r in tool_results):
                raise ValueError("Tool calls outside step interval")
            if result.status == "completed" and not any(r.status == "completed" for r in tool_results):
                raise ValueError("Completed step needs a successful tool result; earlier failures remain recorded")
            produced = {rid for r in tool_results for rid in r.record_ids}
            for eid in result.evidence_ids:
                if lookup(evidence, eid, "step evidence").record_id not in produced:
                    raise ValueError("Step claims evidence outside its produced records")
            if result.status == "completed":
                completed.add(result.result_id)
        decision_by_result = {}
        for d in self.decisions:
            result = lookup(step_results, d.after_result_id, "replan result")
            plan = lookup(plans, d.current_plan_id, "decision plan")
            if d.run_id != m.run_id or result.plan_id != plan.plan_id:
                raise ValueError("Replan decision references inconsistent run/step plan")
            decision_by_result[result.result_id] = d
            if d.action == "modify":
                replacement = lookup(plans, d.replacement_plan_id, "replacement plan")
                if replacement.revision != plan.revision + 1:
                    raise ValueError("Replacement plan must advance revision once")
                through_result = self.step_results[:self.step_results.index(result)+1]
                expected_prior = {r.result_id for r in through_result if r.status == "completed"}
                if set(replacement.prior_result_ids) != expected_prior:
                    raise ValueError("Replacement plan must preserve completed result inventory")
            if d.action == "finish" and (result != self.step_results[-1] or d.finish_status != self.status):
                raise ValueError("Finish decision and run status/order disagree")
        ordered_steps = self.step_results
        for index, result in enumerate(ordered_steps):
            plan = plans[result.plan_id]
            if index == 0 and plan.revision != 0:
                raise ValueError("First execution must start from initial plan")
            if index:
                previous = ordered_steps[index-1]
                decision = lookup(decision_by_result, previous.result_id, "previous step replan")
                intended = decision.replacement_plan_id if decision.action == "modify" else decision.current_plan_id
                if decision.action == "finish" or result.plan_id != intended:
                    raise ValueError("Step execution does not follow recorded replan")
            already = {r.step_id for r in ordered_steps[:index]}
            remaining = [step.step_id for step in plan.steps if step.step_id not in already]
            if not remaining or remaining[0] != result.step_id:
                raise ValueError("Step result is not next in current ordered plan")
        modified = [d.replacement_plan_id for d in self.decisions if d.action == "modify"]
        if set(modified) != {p.plan_id for p in self.plans[1:]} or len(modified) != len(set(modified)):
            raise ValueError("Every replacement plan needs exactly one modification decision")
        budget, usage = m.budget, self.usage
        if usage.validation_retries > usage.model_calls:
            raise ValueError("Validation retries cannot exceed model calls")
        if usage.admitted_tool_calls != len(reqs) or usage.executed_steps != len(step_results):
            raise ValueError("Usage counts must reconcile with admitted calls and saved step results")
        if (len(reqs) > budget.max_total_tool_calls or usage.executed_steps > budget.max_plan_steps
                or any(len(calls) > budget.max_step_tool_calls for calls in calls_by_step.values())
                or usage.model_calls > budget.max_model_calls or usage.validation_retries > budget.max_validation_retries
                or usage.elapsed_ms > budget.max_wall_seconds * 1000 and self.status not in ("exhausted", "cancelled", "failed")):
            raise ValueError("Run budget exceeded without valid terminal state")
        # Model judgments remain separate; only accepted qualitative references can enter a report.
        for c in self.claims:
            if c.run_id != m.run_id:
                raise ValueError("Claim belongs to wrong run")
            for eid in c.evidence_ids:
                lookup(evidence, eid, "claim evidence")
        if self.report is not None:
            if self.report.run_id != m.run_id or self.report.status != self.status:
                raise ValueError("Report and terminal run status must agree")
            figures = index_unique(self.report.figures, "figure_id")
            for f in self.report.figures:
                e = lookup(evidence, f.evidence_id, "figure evidence")
                if e.kind not in ("observation", "calculation") or e.record_id != f.record_id:
                    raise ValueError("Figure evidence does not identify numeric record")
                r = lookup(record_index, f.record_id, "figure record")
                if r.context != f.context or r.quantity != f.quantity or r.status != "available":
                    raise ValueError("Figure quantity/context differs from approved value")
            for section in self.report.sections:
                for eid in section.evidence_ids:
                    lookup(evidence, eid, "section evidence")
                for cid in section.claim_ids:
                    c = lookup(claims, cid, "section claim")
                    if c.review != "accepted_qualitative" or not set(c.evidence_ids) <= set(section.evidence_ids):
                        raise ValueError("Unapproved or ungrounded claim")
                for fid in section.figure_ids:
                    f = lookup(figures, fid, "section figure")
                    if f.evidence_id not in section.evidence_ids:
                        raise ValueError("Section lacks figure's evidence")
        if self.status in ("pending", "running", "completed"):
            if self.reason is not None:
                raise ValueError("Pending/running/completed run cannot claim failure reason")
        elif self.reason is None:
            raise ValueError("Noncomplete terminal run requires reason")
        if self.status == "pending" and (self.plans or self.requests or self.step_results or self.report or self.claims or self.usage.model_calls or self.usage.validation_retries):
            raise ValueError("Pending run cannot contain work")
        if self.status in ("completed", "partial") and (self.report is None or self.report.status != self.status):
            raise ValueError("Completed/partial run requires matching report contract")
        if self.status in ("completed", "partial", "failed", "cancelled", "exhausted") and set(reqs) != set(results):
            raise ValueError("Terminal run must account for every tool call")
        if self.status in ("completed", "partial") and m.architecture == "plan_and_execute" and (
            not self.step_results or not self.decisions or self.decisions[-1].action != "finish"
        ):
            raise ValueError("Plan-and-execute terminal report requires finish decision")
        return self
