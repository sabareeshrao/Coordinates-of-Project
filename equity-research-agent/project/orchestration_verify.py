"""Replay observed research events; verify references and completion, not model reasoning."""
from types import SimpleNamespace

from data_contracts import ApprovedEvidence, CalculatedMetric, Observation, DateWindow, MetricContext, stable_id
from evidence_registry import EvidenceRegistry
from executor import assess, decode_arguments, SourceArgs, CalculationArgs, calculations_for, output_status, diagnostics
from numeric_verify import verify
from planner import validate_manifest
from provider_adapters import FixtureAdapter
from replanner import ReplanDraft, checklist, validate_change
from tool_registry import values_from
from numeric_calc import CalcRequest
from historical_tools import PriceHistory
from planner import review_date


def verify_trace(trace):
    # Revalidate wire shape even for a trusted local caller.
    from orchestration import RunTrace
    trace=RunTrace.model_validate_json(trace.model_dump_json())
    s=trace.state; fixture=FixtureAdapter.from_generated()
    validate_manifest(s.manifest,fixture.bundle)
    checks=verify(trace.ledger)
    records={t.tool_id:t for t in trace.ledger.tools}
    approved={e.record_id:e for e in fixture.bundle.evidence}
    uses={}
    allowed={s.manifest.target_id,*s.manifest.peer_ids,s.manifest.benchmark_id}
    admitted={t for r in s.steps for t in r.verified_tool_ids}
    for tid,record in records.items():
        if tid not in admitted: continue  # explicitly quarantined, no credited data
        uses[tid]={}
        for rid,obj in values_from(record.output).items():
            if isinstance(obj,ApprovedEvidence): continue
            ctx=getattr(obj,"context",None)
            if (ctx.security_id if ctx else obj.security_id) not in allowed:
                raise ValueError("Wrong source identity")
            if isinstance(obj,(Observation,CalculatedMetric)) and obj.status!="available": continue
            e=approved.get(rid)
            if isinstance(obj,CalculatedMetric):
                e=ApprovedEvidence(evidence_id=stable_id("ev","calculation",rid,None),kind="calculation",record_id=rid)
            if e: uses[tid][rid]=(obj,e)
    proxy=SimpleNamespace(manifest=s.manifest,records=records,uses=uses,securities={sec.security_id:sec for sec in fixture.bundle.securities})
    active=s.plans[0] if s.plans else None
    plans=[active] if active else []
    received=[]; completed={}
    for index,r in enumerate(s.steps):
        step=next(st for st in active.plan.steps if st.step_id==r.result.step_id)
        prior=tuple(t for rid in step.prerequisite_result_ids for t in completed[rid].verified_tool_ids)
        current=[]; visible=set(); last_attempt=None
        for p in r.proposals:
            if p.model_attempt!=last_attempt:
                _,visible=EvidenceRegistry.context(proxy,step,prior,current)
                last_attempt=p.model_attempt
            if p.request and not (r.result.started_at<=p.request.requested_at<=r.result.ended_at):
                raise ValueError("Tool call outside actual step lifecycle")
            if p.verified_tool_id:
                record=records[p.verified_tool_id]
                if (record.tool!=p.tool or set(p.evidence_ids)!={e.evidence_id for _,e in uses[record.tool_id].values()}
                    or p.status!=output_status(record.output) or p.diagnostics!=diagnostics(record)):
                    raise ValueError("False dispatch/evidence identity or disposition")
                if any(not p.request.requested_at<=t.audit.started_at<=t.audit.ended_at<=r.result.ended_at for t in record.transports):
                    raise ValueError("Transport outside logical call lifecycle")
                if p.tool!="python_calc":
                    args=decode_arguments(SourceArgs,p.request.arguments_json)
                    allowed_ids={s.manifest.target_id,s.manifest.benchmark_id} if p.tool=="get_price_history" else {s.manifest.target_id}
                    if args.security_id not in allowed_ids: raise ValueError("Wrong requested security")
                    ids=(s.manifest.target_id,*s.manifest.peer_ids) if p.tool=="get_peers_metrics" else (args.security_id,)
                    EvidenceRegistry.check_scope(proxy,record,p.tool,ids)
                else:
                    args=decode_arguments(CalculationArgs,p.request.arguments_json)
                    if args.metric not in calculations_for(step.step_key) or any((o.producer_id,o.record_id) not in visible for o in args.operands):
                        raise ValueError("Calculation outside step or unseen producer")
                    a,b=(uses[o.producer_id][o.record_id][0] for o in args.operands)
                    left,right=args.operands
                    req=record.output.request
                    target=s.manifest.benchmark_id if args.metric=="benchmark_return" else s.manifest.target_id
                    if a.context.security_id!=target or (review_date(step.step_key) and a.context.basis.end!=review_date(step.step_key)):
                        raise ValueError("Wrong calculation scope")
                    basis=a.context.basis; adjustment=a.context.adjustment; align=None
                    if args.metric=="revenue_cagr":
                        basis=DateWindow(start=a.context.basis.end,end=b.context.basis.end)
                    if step.step_key=="price_vs_benchmark":
                        series={records[t].output.ticker.security_id:t for t in current if isinstance(records[t].output,PriceHistory)}
                        align=next(x for x in trace.ledger.alignments if x.alignment_id==req.alignment_id)
                        if (align.target_tool_id,align.benchmark_tool_id)!=(series[s.manifest.target_id],series[s.manifest.benchmark_id]):
                            raise ValueError("Mismatch aligned series")
                        basis=DateWindow(start=align.result.pairs[0].on,end=align.result.pairs[-1].on)
                        adjustment="split_adjusted"
                    calc=CalcRequest(expression=f"{args.metric}({left.record_id},{right.record_id})",
                        context=MetricContext(security_id=target,metric=args.metric,basis=basis,adjustment=adjustment),
                        input_tool_ids=(left.producer_id,right.producer_id),alignment_id=align.alignment_id if align else None)
                    EvidenceRegistry.check_scope(proxy,record,p.tool,(),calc)
                current.append(record.tool_id)
        expected=assess(step,proxy,r.verified_tool_ids,prior)
        if r.result.status=="cancelled" and r.termination=="cancelled": expected=("cancelled",())
        if r.termination=="invalid_tool_output": expected=("failed",())
        if expected!=(r.result.status,r.result.evidence_ids):
            raise ValueError("False step completeness")
        received.append(r)
        if r.result.status=="completed": completed[r.result.result_id]=r
        if index<len(s.replans):
            outcome=s.replans[index]; d=outcome.decision
            if d:
                keys=tuple(st.step_key for st in outcome.replacement.plan.steps) if outcome.replacement else ()
                draft=ReplanDraft(action=d.action,reason=d.reason,remaining_keys=keys)
                expected=validate_change(draft,active,received,proxy,checklist(plans,received))
                if expected!=(d,outcome.replacement,outcome.amendment_evidence_ids,outcome.blocked_step_ids):
                    raise ValueError("Invalid saved adaptive decision")
            if outcome.replacement:
                active=outcome.replacement; plans.append(active)
    # Actual graph node lifecycle and counts: event pairs, legal edges and
    # completed step/decision returns reconciled with saved receipts.
    edges={"validate":{"plan","fail"},"plan":{"execute","fail"},"execute":{"replan","fail"},
        "replan":{"execute","finish","fail"},"finish":{"report_handoff"},"fail":{"report_handoff"}}
    prior=None; executed=0; replanned=0; plan_returned=False; open_node=None; attempts=[]; admitted_calls=0; active_plan=None
    for e in s.events:
        if e.transition=="guarded":
            if e.node!="guard" or e!=s.events[-1] or open_node or s.reason!="recursion_limit":
                raise ValueError("Invalid recursion guard")
            continue
        if e.transition=="entered":
            if open_node or (prior is None and e.node!="validate") or (prior is not None and e.node not in edges.get(prior,set())):
                raise ValueError("Illegal actual graph edge")
            open_node=e.node
        else:
            if open_node!=e.node: raise ValueError("Missing node lifecycle")
            open_node=None; prior=e.node
            if e.node=="plan":
                plan_returned=True
                attempts.extend(s.planner.attempts)
                active_plan=s.plans[0].plan.plan_id if s.plans else None
            if e.node=="execute":
                if e.usage.executed_steps==executed+1:
                    r=s.steps[executed]; executed+=1
                    attempts.extend(r.attempts); admitted_calls+=len(r.result.call_ids)
                    if e.result_id!=r.result.result_id or e.plan_id!=r.result.plan_id:
                        raise ValueError("Step return event identity mismatch")
                elif e.usage.executed_steps!=executed: raise ValueError("Wrong execution event count")
            if e.node=="replan" and replanned<len(s.replans):
                o=s.replans[replanned]; replanned+=1
                attempts.extend(o.attempts)
                if o.replacement: active_plan=o.replacement.plan.plan_id
                if e.result_id!=o.after_result_id:
                    raise ValueError("Wrong replan event")
            if (e.usage.executed_steps,e.usage.admitted_tool_calls,e.usage.model_calls,e.usage.validation_retries,e.plan_id)!=(
                executed,admitted_calls,len(attempts),sum(a.validation_retry for a in attempts),active_plan):
                raise ValueError("Event return counters do not reconcile with actual work")
    if tuple(attempts)!=s.attempts: raise ValueError("Wrong chronological model attempt inventory")
    if open_node or executed!=len(s.steps) or replanned!=len(s.replans) or plan_returned!=(s.planner is not None):
        raise ValueError("Graph lifecycle inventory mismatch")
    return {"run_id":s.manifest.run_id,"status":s.status,"events":len(s.events),
        "steps":len(s.steps),"plans":len(s.plans),"tools":s.usage.admitted_tool_calls,"numeric":checks}
