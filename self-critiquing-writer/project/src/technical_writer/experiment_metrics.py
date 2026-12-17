"""Observed-only scores and usage: never fill a missing round or live cost."""
from __future__ import annotations
from collections import Counter
from statistics import mean, stdev
from random import Random
from .contracts import Units
from .experiment import ARMS, ExperimentPlan, RawRun
from .calibration import agreement


def avg(values):
    return round(mean(values), 8) if values else None


def distribution(values):
    values = tuple(values)
    return {"n":len(values),"mean":avg(values),
            "sample_sd":round(stdev(values),8) if len(values)>1 else None,
            "min":min(values) if values else None,"max":max(values) if values else None}


def scores(run, kind):
    if kind == "critic":
        return {c.round:float(c.overall) for c in run.graph.report.critiques}
    return {x.mapping.source_round:float(x.record.rating.assessment.scores.overall)
            for x in run.judged if x.record.rating.status=="ok"}


def unit_totals(entries, measurement):
    rows=[e.reported for e in entries if e.measurement==measurement]
    return {k:sum(getattr(u,k) for u in rows) for k in Units.model_fields}


def usage(entries, mode, *, timings=False):
    entries=tuple(entries)
    unknown=sum(e.reported is None for e in entries)
    cost_complete=mode=="live" and bool(entries) and all(e.configured_cost_microusd is not None for e in entries)
    # For empty operation groups in a complete live run, no operation means zero.
    cost=sum(e.configured_cost_microusd for e in entries) if cost_complete else None
    result={"attempts":len(entries),"model_attempts":sum(e.operation=="model" for e in entries),
        "search_attempts":sum(e.operation=="search" for e in entries),
        "embedding_attempts":sum(e.operation=="embedding" for e in entries),
        "provider_attempts":len(entries) if mode=="live" else 0,"unknown_usage_attempts":unknown,
        "scripted_units":unit_totals(entries,"scripted") if mode=="offline" else None,
        "reported_live_units":unit_totals(entries,"provider_reported") if mode=="live" else None,
        "live_usage_complete":mode=="live" and unknown==0,
        "configured_live_cost_microusd":cost,
        "actual_billed_cost_microusd":None,
        "reserved_live_cost_microusd":sum(e.reserved_cost_microusd for e in entries) if mode=="live" else None,
        "configured_cost_by_operation_microusd":{
            op:(sum(e.configured_cost_microusd for e in entries if e.operation==op) if cost_complete else None)
            for op in ("model","search","embedding")}}
    if timings:
        result["observed_attempt_latency_ms"]=distribution(e.elapsed_ms for e in entries)
        result["live_attempt_latency_ms"]=distribution(e.elapsed_ms for e in entries) if mode=="live" else None
    return result


def judge_entries(run):
    return tuple(e for x in run.judged if x.record.usage for e in x.record.usage.entries)


def round_entries(run, round_number):
    indexes={a for node in run.graph.nodes if node.round==round_number for a in node.attempts}
    return tuple(e for e in run.graph.report.usage.entries if e.attempt in indexes)


def nonround_entries(run):
    assigned={a for node in run.graph.nodes for a in node.attempts}
    return tuple(e for e in run.writer_usage.entries if e.attempt not in assigned)


def per_run_row(run):
    report=run.graph.report; mode=report.mode
    row={"slot":run.manifest.slot.key,"manifest_digest":run.manifest.fingerprint,
        "stable_raw_digest":run.stable_digest,"task_id":report.task_id,"arm":run.manifest.slot.arm,
        "stop_reason":report.stop_reason,"stop_detail":run.graph.stop_detail,
        "selected_round":report.selected_round,"draft_count":len(report.drafts),"critic":scores(run,"critic"),
        "judge":scores(run,"judge"),"snapshot_before":run.manifest.snapshot_digest,
        "snapshot_after":run.memory.after_digest if run.memory else None,
        "retrieved":len(run.memory.retrieved) if run.memory else 0,
        "judge_status":{x.mapping.source_round:x.record.rating.status for x in run.judged},
        "writer_usage":usage(run.writer_usage.entries,mode),
        "judge_usage":usage(judge_entries(run),mode),
        "nonround_usage":usage(nonround_entries(run),mode),
        "round_usage":{}}
    for i in range(4):
        entries=round_entries(run,i)
        judged=tuple(e for x in run.judged if x.mapping.source_round==i and x.record.usage for e in x.record.usage.entries)
        if entries or judged or i<len(report.drafts):
            row["round_usage"][i]={"writer":usage(entries,mode),"judge":usage(judged,mode)}
    return row


def paired_lifts(runs, kind, *, seed):
    pairs=[]
    for run in runs:
        points=scores(run,kind)
        if 0 in points and run.graph.report.selected_round in points:
            pairs.append(points[run.graph.report.selected_round]-points[0])
    return distribution(pairs)


def arm_metrics(runs):
    if not runs: raise ValueError("arm has no runs")
    mode=runs[0].graph.report.mode
    if any(r.graph.report.mode!=mode for r in runs): raise ValueError("mixed provenance")
    result={"attempted_tasks":len(runs),"stops":dict(sorted(Counter(r.graph.report.stop_reason for r in runs).items())),
        "drafts":sum(len(r.graph.report.drafts) for r in runs),
        "observed_draft_counts":[sum(i<len(r.graph.report.drafts) for r in runs) for i in range(4)]}
    for kind in ("critic","judge"):
        series=[scores(r,kind) for r in runs]
        selected=[p[r.graph.report.selected_round] for r,p in zip(runs,series,strict=True) if r.graph.report.selected_round in p]
        final_lifts=[p[max(p)]-p[0] for p in series if 0 in p]
        adjacent=[[p[i]-p[i-1] for p in series if i in p and i-1 in p] for i in range(1,4)]
        gains=[x for group in adjacent for x in group]
        accepted=sum(v>=8 for v in selected)
        per_round=[distribution(p[i] for p in series if i in p) for i in range(4)]
        result[kind]={"rounds":per_round,"paired_adjacent_gains":[distribution(g) for g in adjacent],
            "negative_revisions":sum(g<0 for g in gains),"paired_revision_count":len(gains),
            "negative_revision_rate":round(sum(g<0 for g in gains)/len(gains),8) if gains else None,
            "first_to_last_scored_lift":distribution(final_lifts),
            "first_to_writer_selected_lift":paired_lifts(runs,kind,seed=0),
            "writer_selected_scored":len(selected),"writer_selected_accepted":accepted,
            "acceptance_rate_all_attempted":round(accepted/len(runs),8),
            "acceptance_rate_scored":round(accepted/len(selected),8) if selected else None,
            "any_scored_round_accepted":sum(any(v>=8 for v in p.values()) for p in series)}
    result["critic_judge_agreement"]=(
        (a.model_dump(mode="json") if a else None) if (a:=agreement((x.mapping.critic_scores,x.record.rating.assessment.scores)
          for r in runs for x in r.judged if x.mapping.critic_scores is not None and x.record.rating.assessment is not None)) else None)
    w=usage((e for r in runs for e in r.writer_usage.entries),mode)
    j=usage((e for r in runs for e in judge_entries(r)),mode)
    # Missing score/usage is retained; a failed or unmetered attempt cannot turn into $0.
    judge_complete=all(x.record.usage and x.record.usage.entries for r in runs for x in r.judged)
    wc=w["configured_live_cost_microusd"]; jc=j["configured_live_cost_microusd"] if judge_complete else None
    accepted=result["judge"]["writer_selected_accepted"]
    ca=result["critic"]["writer_selected_accepted"]
    result["writer_usage"]=w;result["judge_usage"]=j
    result["cost"]={"writer_configured_microusd":wc,"judge_configured_microusd":jc,
        "combined_configured_microusd":wc+jc if wc is not None and jc is not None else None,
        "writer_cost_per_critic_accepted_microusd":round(wc/ca,8) if wc is not None and ca else None,
        "writer_cost_per_judge_accepted_microusd":round(wc/accepted,8) if wc is not None and accepted else None,
        "combined_cost_per_judge_accepted_microusd":round((wc+jc)/accepted,8)
             if wc is not None and jc is not None and accepted else None,
        "actual_billed_microusd":None}
    # Observed cumulative resource profile at each reached draft, same per-round cohort.
    resource=[]
    for i in range(4):
        cohort=[r for r in runs if i<len(r.graph.report.drafts)]
        cumul=[usage(tuple(e for n in range(i+1) for e in round_entries(r,n))+
              tuple(e for e in nonround_entries(r) if e.attempt < min((n.attempts[0] for n in r.graph.nodes if n.attempts),default=10**9)),mode)
              for r in cohort]
        scripted=[u["scripted_units"]["input_tokens"]+u["scripted_units"]["output_tokens"]
                  for u in cumul if u["scripted_units"] is not None]
        costs=[u["configured_live_cost_microusd"] for u in cumul if u["configured_live_cost_microusd"] is not None]
        resource.append({"round":i,"n":len(cohort),"mean_scripted_writer_tokens":avg(scripted),
             "mean_configured_live_writer_cost_microusd":avg(costs) if len(costs)==len(cohort) else None,
             "mean_model_attempts":avg([u["model_attempts"] for u in cumul])})
    result["round_resources"]=resource
    return result


def bootstrap(values, seed, *, replicates=4000):
    """Seeded descriptive paired percentile interval; not population proof."""
    values=tuple(values)
    if len(values)<2:return None
    rng=Random(seed)
    means=sorted(mean(rng.choices(values,k=len(values))) for _ in range(replicates))
    return {"method":"paired_percentile_bootstrap","replicates":replicates,"seed":seed,
        "lower_95":round(means[int(.025*(replicates-1))],8),
        "upper_95":round(means[int(.975*(replicates-1))],8)}


def memory_ablation(off,on,seed):
    left={r.graph.report.task_id:r for r in off};right={r.graph.report.task_id:r for r in on}
    if len(left)!=len(off) or len(right)!=len(on) or set(left)!=set(right):
        raise ValueError("unpaired memory tasks")
    rows=[]
    for task in sorted(left):
        a,b=left[task],right[task]
        if a.manifest.slot.arm!="memory_off" or b.manifest.slot.arm!="memory_on":
            raise ValueError("memory arms reversed")
        row={"task_id":task,"snapshot":b.manifest.snapshot_digest,"retrieved_lessons":len(b.memory.retrieved),
             "first_draft_equal":(a.graph.report.drafts[0].fingerprint==b.graph.report.drafts[0].fingerprint
                                  if a.graph.report.drafts and b.graph.report.drafts else None)}
        for kind in ("critic","judge"):
            x,y=scores(a,kind).get(0),scores(b,kind).get(0)
            row[kind]={"off":x,"on":y,"delta":round(y-x,8) if x is not None and y is not None else None}
        rows.append(row)
    result={"attempted_pairs":len(rows),"rows":rows}
    for kind in ("critic","judge"):
        differences=[r[kind]["delta"] for r in rows if r[kind]["delta"] is not None]
        result[kind]={"lift":distribution(differences),"missing_pairs":len(rows)-len(differences),
            "positive":sum(d>0 for d in differences),"zero":sum(d==0 for d in differences),
            "negative":sum(d<0 for d in differences),"interval":bootstrap(differences,seed)}
    return result


def summarize(plan,records,frozen):
    if tuple(r.manifest.slot for r in records)!=plan.schedule or any(
        r.manifest.ordinal!=i or r.manifest.plan_digest!=plan.fingerprint for i,r in enumerate(records)):
        raise ValueError("incomplete or foreign experiment manifest")
    arms={a:tuple(r for r in records if r.manifest.slot.arm==a) for a in ARMS}
    if any(r.manifest.snapshot_digest!=frozen.fingerprint or r.memory.after_digest!=frozen.fingerprint
           for r in arms["memory_on"]):raise ValueError("held-out snapshot mismatch")
    if any(s.task_id not in {f"T{i:02d}" for i in range(1,11)}
           for lesson in frozen.lessons for c in lesson.contributions for s in c.sources):raise ValueError("held-out lesson leakage")
    metrics={a:arm_metrics(rs) for a,rs in arms.items()}
    normal,forced=metrics["normal"],metrics["forced"]
    normal_cost=normal["cost"]["combined_cost_per_judge_accepted_microusd"]
    forced_cost=forced["cost"]["combined_cost_per_judge_accepted_microusd"]
    return {"schema_version":1,"plan_digest":plan.fingerprint,"provenance":plan.provenance,
        "price_basis":plan.price_basis.model_dump(mode="json") if plan.price_basis else None,
        "human_calibration":"Pending","runs":len(records),
        "frozen":{"digest":frozen.fingerprint,"lessons":len(frozen.lessons),
                  "acquisition_tasks":10,"held_out_tasks":10},
        "arms":metrics,"normal_vs_forced":{
            "writer_model_attempts_saved":forced["writer_usage"]["model_attempts"]-normal["writer_usage"]["model_attempts"],
            "writer_search_attempts_saved":forced["writer_usage"]["search_attempts"]-normal["writer_usage"]["search_attempts"],
            "judge_accepted_difference_normal_minus_forced":normal["judge"]["writer_selected_accepted"]-forced["judge"]["writer_selected_accepted"],
            "combined_cost_per_judge_accepted_difference_microusd":normal_cost-forced_cost
                if normal_cost is not None and forced_cost is not None else None},
        "memory_ablation":memory_ablation(arms["memory_off"],arms["memory_on"],plan.seed),
        "runs_index":[per_run_row(r) for r in records],
        "live_provider_attempts":sum(r.writer_usage.provider_attempts+sum(x.record.usage.provider_attempts
            for x in r.judged if x.record.usage) for r in records)}


def timing_report(records):
    return {"provenance":"observed_local_wall_clock" if records[0].graph.report.mode=="offline" else "observed_live_client_wall_clock",
        "not_deterministic":True,"arms":{a:{
            "writer_wall_ms":distribution(r.writer_wall_ms for r in records if r.manifest.slot.arm==a),
            "judge_wall_ms":distribution(r.judge_wall_ms for r in records if r.manifest.slot.arm==a),
            "writer_usage":usage((e for r in records if r.manifest.slot.arm==a for e in r.writer_usage.entries),
                                  records[0].graph.report.mode,timings=True),
            "judge_usage":usage((e for r in records if r.manifest.slot.arm==a for e in judge_entries(r)),
                                  records[0].graph.report.mode,timings=True)} for a in ARMS}}
