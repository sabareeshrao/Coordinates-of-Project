"""Post-run discrepancy, cost and repeatability summaries; never writer inputs."""
from __future__ import annotations
from decimal import Decimal
from .calibration import agreement, validate_rating


def compare_cases(cases,records):
    pairs=[]
    rows=[]
    writer_costs={}
    judge_costs=[]
    ids={c.public.case_id:c for c in cases}
    if not cases or len(ids)!=len(cases) or len(records)!=len(cases) or {r.rating.case_id for r in records}!=set(ids):
        raise ValueError("comparison needs exactly one rating for every distinct case")
    for record in records:
        case=ids[record.rating.case_id];m=case.mapping;r=record.rating
        validate_rating(case.public,r)
        critic=m.critic_scores
        judge=r.assessment.scores if r.assessment else None
        if critic is not None and judge is not None:pairs.append((critic,judge))
        wcost=m.writer_usage.configured_live_cost_microusd
        jcost=record.usage.configured_live_cost_microusd if record.usage else None
        if m.writer_run_id in writer_costs and writer_costs[m.writer_run_id]!=wcost:
            raise ValueError("inconsistent writer run cost")
        writer_costs[m.writer_run_id]=wcost
        judge_costs.append(jcost)
        rows.append({"case_id":r.case_id,"task_id":m.task_id,"source_round":m.source_round,
            "source_draft_fingerprint":m.source_draft_fingerprint,"writer_run_id":m.writer_run_id,
            "critic_scores":critic.model_dump() if critic else None,"judge_scores":judge.model_dump() if judge else None,
            "critic_overall":str(critic.overall) if critic else None,"judge_overall":str(judge.overall) if judge else None,
            "judge_minus_critic":str(judge.overall-critic.overall) if critic and judge else None,
            "critic_threshold":critic.overall>=Decimal(8) if critic else None,
            "judge_threshold":judge.overall>=Decimal(8) if judge else None,"writer_selected":m.writer_selected,
            "judge_status":r.status,"writer_run_configured_cost_microusd":wcost,
            "judge_configured_cost_microusd":jcost,"provenance":r.provenance})
    accepted=sum(r["judge_threshold"] is True for r in rows)
    total_j=sum(judge_costs) if all(c is not None for c in judge_costs) else None
    return {"rows":rows,"drafts":len(rows),"judge_scored":sum(r["judge_overall"] is not None for r in rows),
        "critic_scored":sum(r["critic_overall"] is not None for r in rows),
        "critic_accepted":sum(r["critic_threshold"] is True for r in rows),"judge_accepted":accepted,
        "paired_discrepancy":agreement(pairs).model_dump(mode="json") if pairs else None,
        "writer_runs":len(writer_costs),"writer_run_cost_deduplicated_microusd":sum(writer_costs.values()) if all(c is not None for c in writer_costs.values()) else None,
        "judge_cost_microusd":total_j,"judge_cost_per_accepted_case_microusd":round(total_j/accepted,8) if total_j is not None and accepted else None,
        "provenance":"scripted_not_measured" if any(r.rating.provenance=="scripted_not_measured" for r in records) else "provider_reported_not_human_verified"}


def compare_passes(first,second,*,kind):
    """Same-case score drift, isolated single-draft calls; no within-prompt order bias claim."""
    if kind not in ("repeat","reverse_order"):raise ValueError("unknown probe kind")
    a=[r.rating.case_id for r in first];b=[r.rating.case_id for r in second]
    if len(a)!=len(set(a)) or b!=(a if kind=="repeat" else a[::-1]):
        raise ValueError("probe case order mismatch")
    by_id={r.rating.case_id:r.rating for r in second}
    pairs=[];rows=[]
    for record in first:
        x=record.rating;y=by_id[x.case_id]
        if (x.draft_fingerprint,x.request_digest,x.model,x.configuration_digest,x.protocol,x.rubric_sha256,x.provenance)!=(
            y.draft_fingerprint,y.request_digest,y.model,y.configuration_digest,y.protocol,y.rubric_sha256,y.provenance):
            raise ValueError("probe changed input or model configuration")
        if x.assessment and y.assessment:
            pairs.append((x.assessment.scores,y.assessment.scores))
            drift=str(y.assessment.scores.overall-x.assessment.scores.overall)
        else:drift=None
        rows.append({"case_id":x.case_id,"first_status":x.status,"second_status":y.status,"overall_delta":drift})
    return {"kind":kind,"first_order":a,"second_order":b,"paired":len(pairs),"rows":rows,
        "drift":agreement(pairs).model_dump(mode="json") if pairs else None,
        "interpretation":"Scheduling-order / repeatability probe of independent single-draft requests, not pairwise context-position bias.",
        "provenance":first[0].rating.provenance if first else "unavailable"}
