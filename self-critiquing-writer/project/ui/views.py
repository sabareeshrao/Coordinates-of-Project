"""Local workspace presentation; display only actual typed graph/memory records."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from technical_writer.contracts import digest
from technical_writer.experiment_metrics import usage
from technical_writer.lesson_schema import Review
from technical_writer.memory_store import StoreError
from technical_writer.registry import ROOT
from technical_writer.rubric import CRITERIA
from .runtime import diff_text, export_json, export_markdown, frozen_ids, local_store
from .safe_render import escaped, safe_source_url

STAGE_NAMES={"initial_search":"Initial search","actor":"Actor · draft","critic":"Critic · score",
    "revision_search":"Targeted search","revisor":"Revisor · rewrite","finalize":"Select best draft",
    "memory_retrieval":"Retrieve lessons","memory":"Memory operation","independent_judge":"Independent judge",
    "workspace":"Workspace"}


def text_md(value):
    st.markdown(escaped(value))


def unit_label(value):
    return "Pending" if value is None else f"${value/1_000_000:.6f}"


def render_progress(snapshot):
    events=snapshot["events"]
    if not events:
        st.info("Preparing the exact task and local gateway…")
        return
    latest=events[-1]
    st.write(f"**{STAGE_NAMES.get(latest.stage,latest.stage)}** · {latest.status}"+
             (f" · round {latest.round}" if latest.round is not None else ""))
    if snapshot["cancel_requested"] and not snapshot["done"]:
        st.warning("Cancellation requested. The current bounded operation may finish; new requests and lesson writes are blocked.")
    cols=st.columns(2)
    cols[0].metric("Drafts available",len(snapshot["partial_drafts"]))
    cols[1].metric("Critiques completed",len(snapshot["partial_critiques"]))
    rows=[{"Stage":STAGE_NAMES.get(e.stage,e.stage),"Round":str(e.round) if e.round is not None else "—",
           "Status":e.status,"Attempts":", ".join(map(str,e.attempts)) or "—"}
          for e in events if e.status!="running"]
    if rows:st.dataframe(pd.DataFrame(rows),width="stretch",hide_index=True)
    if not snapshot["done"] and snapshot["partial_drafts"]:
        with st.expander("Latest graph draft (selection pending)",expanded=True):
            draft_card(snapshot["partial_drafts"][-1])


def draft_card(d):
    st.markdown(f"**Round {d.round} · {escaped(d.title)}**")
    for i,claim in enumerate(d.claims,1):
        text_md(claim.text)
        st.caption(f"Claim {i} · {len(claim.citations)} candidate citation(s)")


def evidence_view(g,r):
    st.caption("Exact excerpt matching is not factual verification. Offline evidence is authored fixture text.")
    for i,a in enumerate(r.attributions):
        with st.container(border=True):
            st.markdown(f"**Claim {a.claim} · {escaped(a.title)}**")
            st.caption(f"{a.origin} · {a.verification}")
            text_md(a.quote)
            st.caption(a.evidence_id)
            url=safe_source_url(g.report.task_id,a.url)
            if url:st.link_button("Open candidate source",url,width="content")
            else:st.warning("Source URL is outside the reviewed domain boundary.")


def rubric_view(g,round_number,judged):
    round_history=g.rounds[round_number];c=round_history.critique
    j=next((x.record.rating for x in judged if x.mapping.source_round==round_number),None)
    st.subheader("Five-criterion rubric")
    if c is None:st.warning("This draft was not evaluated by the critic.")
    else:
        rows=[{"Criterion":k.title(),"Critic":getattr(c.scores,k),"Independent judge":
            getattr(j.assessment.scores,k) if j and j.assessment else None} for k in CRITERIA]
        st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch")
        st.caption(f"Critic mean {c.overall}/10 · controls production; independent judge never selects or stops the writer.")
        for issue in c.issues:
            with st.container(border=True):
                st.markdown(f"**{issue.id} · {issue.criterion.title()}**")
                st.caption("Exact draft quote");text_md(issue.quote)
                st.caption("Critic explanation");text_md(issue.explanation)
                st.caption("Proposed fix");text_md(issue.proposed_fix)
                if issue.missing_requirement:st.caption("Missing requirement");text_md(issue.missing_requirement)
        if not c.issues:st.info("The critic returned no grounded issues.")
        st.markdown("**Targeted query suggestions**")
        if c.search_queries:
            for q in c.search_queries:text_md(q)
        else:st.caption("No follow-up query requested.")
    if j is not None:
        with st.expander("Independent judge rationale",expanded=False):
            st.caption(f"Status: {j.status} · {j.provenance}")
            if j.assessment:
                text_md(j.assessment.rationale)
                for note in j.assessment.notes:
                    st.markdown(f"**{note.criterion.title()} · {getattr(j.assessment.scores,note.criterion)}/10**")
                    text_md(note.rationale)
                    if note.quote:st.caption("Exact quote");text_md(note.quote)
                    if note.missing_requirement:st.caption("Requirement");text_md(note.missing_requirement)
                    st.caption(note.evidence_status)
    else:st.caption("Independent judge not available for this draft.")


def round_view(result):
    g=result.run.graph
    if not g.rounds:st.info("No draft was produced; see the stop reason and usage.");return
    numbers=[r.draft.round for r in g.rounds]
    selected=st.radio("Inspect draft round",numbers,format_func=lambda i:"Initial" if i==0 else f"Revision {i}",
        horizontal=True,index=g.report.selected_round if g.report.selected_round is not None else len(numbers)-1,
        key="inspect_"+result.spec.fingerprint+"_"+g.report.drafts[-1].fingerprint)
    r=g.rounds[selected]
    draft_card(r.draft)
    tabs=st.tabs(["Rubric & issues","Evidence","Search trace","Revision log"])
    with tabs[0]:rubric_view(g,selected,result.judged)
    with tabs[1]:evidence_view(g,r)
    with tabs[2]:
        if not r.searches:st.caption("No search in this round.")
        for q in r.searches:
            with st.container(border=True):
                st.markdown(f"**{q.status.replace('_',' ').title()}**")
                text_md(q.query or "No query")
                st.caption(f"{len(q.new_evidence_ids)} new · {len(q.evidence_ids)} returned · {q.duplicates} duplicate · {q.rejected} rejected")
                if q.detail:text_md(q.detail)
    with tabs[3]:
        if r.revision:
            for change in r.revision.changes:
                st.markdown(f"**{change.issue_id}**");text_md(change.description)
        else:st.caption("Initial draft; no revision changelog.")
    if selected>0:
        st.subheader("Compare adjacent drafts")
        left,right=st.columns(2)
        with left:
            with st.container(border=True):draft_card(g.report.drafts[selected-1])
        with right:
            with st.container(border=True):draft_card(g.report.drafts[selected])
        st.code(diff_text(g.report.drafts[selected-1],g.report.drafts[selected]) or "No textual change.",language="diff",wrap_lines=True)
        st.caption("Unified diff: − removed lines, + added lines. Both drafts remain in the actual graph history.")


def score_trend(result):
    g=result.run.graph
    rows=[{"Round":i,"Critic":float(c.overall) if (c:=next((c for c in g.report.critiques if c.round==i),None)) else None,
           "Judge":float(j.record.rating.assessment.scores.overall) if (j:=next((j for j in result.judged if
                 j.mapping.source_round==i and j.record.rating.assessment),None)) else None}
          for i in range(len(g.report.drafts))]
    if not rows:return
    st.subheader("Score trend")
    st.caption("Only observed scores; no imputed rounds. Threshold 8/10.")
    df=pd.DataFrame(rows)
    if len(rows)>1 and df[["Critic","Judge"]].notna().any().any():
        st.line_chart(df,x="Round",y=["Critic","Judge"],height=230)
    st.dataframe(df,hide_index=True,width="stretch")


def usage_view(result):
    g=result.run.graph;w=result.run.usage;mode=g.report.mode
    st.subheader("Usage and limits")
    a,b,c=st.columns(3)
    a.metric("Writer model attempts",w.attempts_model)
    b.metric("Search attempts",w.attempts_search)
    c.metric("Embedding attempts",w.attempts_embedding)
    st.caption("Scripted units (not provider billing)" if mode=="offline" else "Provider-reported units; unknown usage remains marked unavailable")
    rows=[];assigned=set()
    for rnd in sorted({n.round for n in g.nodes}):
        ids={a for n in g.nodes if n.round==rnd for a in n.attempts};assigned|=ids
        u=usage([e for e in w.entries if e.attempt in ids],mode)
        units=u["scripted_units"] if mode=="offline" else u["reported_live_units"]
        rows.append({"Stage":f"Round {rnd}","Model":u["model_attempts"],"Search":u["search_attempts"],"Embedding":u["embedding_attempts"],
                     "Input":units["input_tokens"],"Output":units["output_tokens"],"Missing":u["unknown_usage_attempts"],
                     "Configured cost":unit_label(u["configured_live_cost_microusd"])})
    extra=[e for e in w.entries if e.attempt not in assigned]
    if extra:
        u=usage(extra,mode);units=u["scripted_units"] if mode=="offline" else u["reported_live_units"]
        rows.append({"Stage":"Memory pre/post graph","Model":u["model_attempts"],"Search":u["search_attempts"],"Embedding":u["embedding_attempts"],
                     "Input":units["input_tokens"],"Output":units["output_tokens"],"Missing":u["unknown_usage_attempts"],"Configured cost":unit_label(u["configured_live_cost_microusd"])})
    if rows:st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch")
    st.write(f"Configured writer cost: **{unit_label(w.configured_live_cost_microusd)}** · Actual billed cost: **Pending**")
    st.caption(f"{w.provider_attempts} real provider attempts in writer ledger · Actual local attempt elapsed time {sum(e.elapsed_ms for e in w.entries)} ms")
    j=[e for x in result.judged if x.record.usage for e in x.record.usage.entries]
    ju=usage(j,mode)
    st.write(f"Independent judge: **{ju['attempts']} attempts** · configured cost **{unit_label(ju['configured_live_cost_microusd'])}**")
    with st.expander("Attempt-by-attempt ledger"):
        st.dataframe(pd.DataFrame([{"Attempt":e.attempt,"Operation":e.role or e.operation,"Status":e.status,
          "Measurement":e.measurement,"Elapsed ms":e.elapsed_ms,"Configured cost":unit_label(e.configured_cost_microusd)} for e in w.entries]),
          hide_index=True,width="stretch")
        if j:st.dataframe(pd.DataFrame([{"Judge attempt":i+1,"Status":e.status,"Elapsed ms":e.elapsed_ms} for i,e in enumerate(j)]),hide_index=True,width="stretch")


def memory_run_view(result):
    m=result.run
    st.subheader("Run memory")
    st.write(f"Mode: **{result.spec.memory_mode.upper()}** · {escaped(m.learning_status)}")
    if m.snapshot_digest:st.caption("Input snapshot "+m.snapshot_digest)
    if m.after_digest:st.caption("After snapshot "+m.after_digest)
    if not m.retrieved:st.caption("No lesson injected.")
    for h in m.retrieved:
        with st.container(border=True):
            text_md(h.lesson.rule)
            st.caption(f"Similarity {h.score:.4f} · {h.scope} · support {h.lesson.support_count} · sources {', '.join(h.lesson.source_task_ids)}")
    if m.extraction is not None:
        st.markdown("**Extracted candidates**")
        st.caption(f"{len(m.extraction.candidates)} candidates · {m.extraction.rejected} rejected · {m.extraction.status}")
        for c in m.extraction.candidates:
            text_md(c.rule)
            st.caption("Source issues: "+", ".join(f"{s.task_id}/r{s.round}/{s.issue_id}" for s in c.sources))
        for u in m.updates:st.caption(f"Store update: {u.action} · {u.lesson_id or 'no stored ID'}")
        st.info("New lessons need independent operator review before they can be retrieved.")


def result_view(result):
    g=result.run.graph;rep=g.report
    if result.cancelled:st.warning("Cancellation requested; these are the actual retained results. Already-completed work is not undone.")
    if rep.stop_reason in ("budget","failure"):st.warning(f"Stopped safely: {rep.stop_reason} · {g.stop_detail}")
    else:st.success(f"Writer finalized · {rep.stop_reason.replace('_',' ')}")
    cols=st.columns(3)
    score=next((c.overall for c in rep.critiques if c.round==rep.selected_round),None)
    cols[0].metric("Selected critic score",f"{score}/10" if score is not None else "Unscored")
    cols[1].metric("Best draft",f"Round {rep.selected_round}" if rep.selected_round is not None else "None")
    cols[2].metric("Draft count",len(rep.drafts))
    st.caption("SCRIPTED · not measured model quality" if rep.mode=="offline" else "LIVE · in-loop critic, not human verified")
    with st.container(border=True):
        st.subheader("Best evaluated draft")
        if g.selected_draft:draft_card(g.selected_draft)
        else:st.info("No evaluated draft is eligible for selection.")
    col1,col2=st.columns(2)
    col1.download_button("Download run JSON",export_json(result),file_name=f"{rep.task_id}-writer-run.json",mime="application/json",width="stretch")
    col2.download_button("Download selected Markdown",export_markdown(result),file_name=f"{rep.task_id}-selected.md",mime="text/markdown",width="stretch")
    score_trend(result)
    round_view(result)
    with st.expander("Full graph node history"):
        st.dataframe(pd.DataFrame([{"Stage":STAGE_NAMES.get(n.stage,n.stage),"Round":n.round,"Status":n.status,
           "Attempt IDs":", ".join(map(str,n.attempts)),"Detail":n.detail} for n in g.nodes]),width="stretch",hide_index=True)
    usage_view(result)
    memory_run_view(result)


def _active():
    job=st.session_state.get("workspace_job")
    return job is not None and not job.done.is_set()


def _mutation(root,namespace,action,expected=None,lesson_id=None):
    """Widget callback binds the exact digest displayed before click."""
    if _active():
        st.session_state.memory_feedback=("error","A run is in progress.");return
    try:
        store=local_store(root,namespace)
        if action=="review":
            status=st.session_state.review_status
            decision=Review(status=status,reviewer="operator",reason=st.session_state.review_reason.strip())
            scope=st.session_state.review_scope if status=="approved" else None
            store.review(lesson_id,decision,expected_digest=expected,scope=scope)
            message="Lesson review saved."
        elif action=="freeze":
            s=store.freeze();message=f"Frozen snapshot saved: {s.fingerprint}"
        else:
            if st.session_state.reset_namespace!=namespace or not st.session_state.reset_confirm:
                raise StoreError("reset_not_confirmed")
            store.reset(namespace=namespace,expected_digest=expected);message="Active lesson store reset. Frozen snapshots retained."
        st.session_state.memory_feedback=("success",message)
        st.session_state.workspace_job=None
        if action=="reset":
            st.session_state.reset_confirm=False
            st.session_state.reset_namespace=""
    except (StoreError,ValueError,OSError):
        st.session_state.memory_feedback=("error","Memory action rejected: invalid review, confirmation, stale snapshot or store integrity. Refresh and retry.")


def memory_manager(root,namespace):
    st.header("Lesson memory")
    st.caption("Inspect and review actual persisted local rules. Frozen snapshots are content-addressed and read-only.")
    feedback=st.session_state.pop("memory_feedback",None)
    if feedback:getattr(st,feedback[0])(feedback[1])
    try:
        store=local_store(root,namespace);snap=store.inspect();frozen=frozen_ids(store)
    except (StoreError,ValueError,OSError):
        st.error("Local lesson store integrity check failed. No changes were made.");return
    st.caption(f"Namespace: {namespace} · revision {snap.revision}")
    cols=st.columns(3)
    cols[0].metric("Stored rules",len(snap.lessons))
    cols[1].metric("Approved",sum(l.review.status=="approved" for l in snap.lessons))
    cols[2].metric("Frozen snapshots",len(frozen))
    st.caption(snap.fingerprint)
    if snap.lessons:
        for l in snap.lessons:
            with st.container(border=True):
                st.markdown(f"**{l.review.status.title()} · {l.scope} · {l.family}**")
                text_md(l.rule)
                st.caption(f"{l.id} · Support {l.support_count} · acquisition sources {', '.join(l.source_task_ids)}")
                if l.review.reason:text_md(l.review.reason)
        lesson=st.selectbox("Lesson to review",[l.id for l in snap.lessons],
            key="review_lesson")
        st.radio("Review decision",["approved","rejected"],horizontal=True,key="review_status")
        st.selectbox("Approved lesson scope",["family","global"],key="review_scope")
        reason=st.text_input("Review rationale",max_chars=240,key="review_reason")
        st.button("Save lesson review",disabled=not reason.strip() or _active(),on_click=_mutation,
                  args=(root,namespace,"review",snap.fingerprint,lesson),width="stretch")
    else:st.info("No lessons stored. Select an acquisition task and memory mode Learn and review.")
    st.subheader("Frozen snapshots")
    st.button("Freeze current snapshot",disabled=_active(),on_click=_mutation,args=(root,namespace,"freeze"),width="stretch")
    if frozen:
        fid=st.selectbox("Inspect frozen snapshot",frozen,key="inspect_frozen")
        value=store.read_frozen(fid)
        st.caption(f"{fid} · {len(value.lessons)} rules · revision {value.revision}")
        for l in value.lessons:
            st.caption(f"{l.review.status} · {l.scope}");text_md(l.rule)
        st.download_button("Download frozen snapshot",value.model_dump_json(indent=2).encode(),
            file_name=f"snapshot-{fid[:12]}.json",mime="application/json")
    with st.expander("Reset active lesson store"):
        st.warning("This clears the active namespace only. Existing frozen snapshots remain available.")
        st.text_input("Type the exact namespace",key="reset_namespace")
        st.checkbox("Confirm active lesson store reset",key="reset_confirm")
        st.button("Reset active store",disabled=_active() or st.session_state.reset_namespace!=namespace or not st.session_state.reset_confirm,
                  on_click=_mutation,args=(root,namespace,"reset",snap.fingerprint),width="stretch")


def evaluation_view():
    st.header("Evaluation results")
    st.caption("Committed Batch 06 offline experiment — not a live benchmark or human calibration.")
    try:
        p=ROOT/"results";raw=(p/"batch06-results.json").read_bytes();m=json.loads(raw)
        manifest=json.loads((p/"batch06-manifest.json").read_text())
        if digest(manifest["plan"])!=manifest["sha256"] or manifest["sha256"]!=m["plan_digest"] or m["provenance"]!="scripted_not_measured":
            raise ValueError("evaluation manifest mismatch")
    except (OSError,ValueError,KeyError):
        st.error("Evaluation artifacts are absent or invalid.");return
    cols=st.columns(3)
    cols[0].metric("Writer runs",m["runs"])
    cols[1].metric("Frozen lessons",m["frozen"]["lessons"])
    cols[2].metric("Real provider attempts",m["live_provider_attempts"])
    st.subheader("Normal versus forced")
    rows=[]
    for arm in ("normal","forced"):
        a=m["arms"][arm]
        rows.append({"Policy":arm,"Tasks":a["attempted_tasks"],"Drafts":a["drafts"],"Critic accepted":a["critic"]["writer_selected_accepted"],
             "Judge accepted":a["judge"]["writer_selected_accepted"],"Writer attempts":a["writer_usage"]["model_attempts"]})
    st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch")
    st.image(str(p/"batch06-score-cost.png"),caption="Observed scripted scores and resources",width="stretch")
    st.subheader("Held-out memory OFF / ON")
    rows=[{"Task":r["task_id"],"OFF":r["judge"]["off"],"ON":r["judge"]["on"],"Delta":r["judge"]["delta"],"Retrieved":r["retrieved_lessons"]} for r in m["memory_ablation"]["rows"]]
    st.dataframe(pd.DataFrame(rows),hide_index=True,width="stretch")
    st.image(str(p/"batch06-memory-ablation.png"),caption="Paired first-draft scripted comparison",width="stretch")
    st.info("Human calibration Pending · actual billed cost Pending · live model efficacy not measured.")
    st.download_button("Download experiment results JSON",raw,file_name="batch06-results.json",mime="application/json")
