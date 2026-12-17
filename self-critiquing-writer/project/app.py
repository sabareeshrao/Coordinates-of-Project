"""Run: uv run --locked streamlit run app.py (local loopback only by default)."""
from __future__ import annotations
import os
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
import streamlit as st
from technical_writer.contracts import digest
from technical_writer.registry import load_pinned_registry
from technical_writer.settings import BudgetLimits
from technical_writer.providers import AdmissionError
from technical_writer.memory_store import StoreError
from ui.runtime import (WorkspaceSpec,WorkspaceJob,runtime_root,local_store,frozen_ids,read_live_bundle,live_status)
from ui.views import render_progress,result_view,memory_manager,evaluation_view
from ui.safe_render import escaped

st.set_page_config(page_title="Technical Writer Lab",page_icon="✍️",layout="wide",initial_sidebar_state="expanded")
st.markdown("""<style>
[data-testid="stMainBlockContainer"]{max-width:1220px;padding-top:2rem;padding-bottom:3rem}
[data-testid="stSidebar"]{border-right:1px solid #d6e1e6}
[data-testid="stMetric"]{background:rgba(15,118,110,.055);border:1px solid rgba(15,118,110,.15);border-radius:10px;padding:10px 12px}
[data-testid="stMetricValue"]{font-size:1.65rem}
[data-testid="stCaptionContainer"]{overflow-wrap:anywhere}
[data-testid="stMarkdownContainer"]{overflow-wrap:anywhere}
[data-testid="stCodeBlock"]{max-width:100%}
@media(max-width:640px){[data-testid="stMainBlockContainer"]{padding-left:1rem;padding-right:1rem;padding-top:1.25rem}
[data-testid="stMetricValue"]{font-size:1.35rem}}
</style>""",unsafe_allow_html=True) # Fixed local stylesheet; no user/provider interpolation.

TASKS=load_pinned_registry()
root=runtime_root()

def restore_inputs():
    t=TASKS[st.session_state.task_select]
    st.session_state.audience_input=t.audience
    st.session_state.requirements_input="\n".join(t.must_cover)
    st.session_state.memory_mode="off"
    st.session_state.live_confirm=False

if "task_select" not in st.session_state:st.session_state.task_select="T01"
if "audience_input" not in st.session_state:restore_inputs()
if "workspace_job" not in st.session_state:st.session_state.workspace_job=None
if "namespace" not in st.session_state:st.session_state.namespace="writer-local"
job=st.session_state.workspace_job
busy=job is not None and not job.done.is_set()

with st.sidebar:
    st.header("Run configuration")
    mode=st.radio("Execution mode",["offline","live"],format_func=lambda x:x.upper(),horizontal=True,key="mode",disabled=busy)
    st.caption("Offline · deterministic fixtures, no external API calls." if mode=="offline" else "Live · exact local review and cost cap required.")
    tid=st.selectbox("Technical task",list(TASKS),format_func=lambda k:f"{k} · {TASKS[k].task}",
        key="task_select",on_change=restore_inputs,disabled=busy)
    task=TASKS[tid]
    st.caption("Acquisition task" if task.split=="acquisition" else "Held-out task · no lesson learning")
    with st.expander("Audience and requirements",expanded=False):
        audience=st.text_area("Target audience",key="audience_input",height=90,disabled=busy,max_chars=300)
        required=st.text_area("Must-cover requirements (one per line)",key="requirements_input",height=170,disabled=busy,max_chars=2400)
        st.caption("The reviewed task, audience and requirements must match exactly. Custom scope is not admitted by the existing corpus/gateway.")
        st.button("Restore pinned inputs",on_click=restore_inputs,disabled=busy,width="stretch")
    namespace=st.text_input("Local memory namespace",key="namespace",max_chars=40,disabled=busy)
    options=["off","read","learn","frozen"] if task.split=="acquisition" else ["off","frozen"]
    if mode=="live":options=["off"]
    if st.session_state.get("memory_mode") not in options:st.session_state.memory_mode="off"
    mem=st.selectbox("Memory mode",options,format_func=lambda x:{"off":"OFF · no memory access",
        "read":"ON · read current lessons","learn":"Learn and review","frozen":"ON · frozen snapshot"}[x],
        key="memory_mode",disabled=busy)
    fid=None
    if mem=="frozen":
        try:
            ids=frozen_ids(local_store(root,namespace))
            fid=st.selectbox("Frozen snapshot",list(ids),disabled=busy,placeholder="Freeze a snapshot in Lesson memory")
        except (ValueError,StoreError,OSError):st.error("Memory namespace or snapshot is invalid.")
    if mode=="offline":
        with st.expander("Run limits",expanded=False):
            rev=st.slider("Maximum revisions",0,3,3,disabled=busy)
            calls=st.slider("Maximum writer model attempts",1,24,24,disabled=busy)
            words=st.slider("Maximum draft words",100,700,700,50,disabled=busy)
        independent=st.checkbox("Independent judge after writing",value=True,disabled=busy)
        budget=BudgetLimits(max_revisions=rev,max_model_attempts=calls,max_draft_words=words)
        bundle=None; confirmed=False;bundle_error=None
    else:
        independent=False;bundle=None;bundle_error=None
        st.caption("Live workspace runs the writer only, memory OFF. Live evaluation/memory remains available through the separately reviewed experiment operator API.")
        try:bundle=read_live_bundle(root)
        except AdmissionError:bundle_error="Invalid local live grant."
        budget=bundle.budget if bundle else BudgetLimits()
        if bundle:st.caption(f"Reviewed cost ceiling: ${bundle.approval.approved_cost_cents/100:.2f}")
        confirmed=st.checkbox("I authorize this exact reviewed live writer grant",key="live_confirm",disabled=busy)
        if not bundle:st.warning(bundle_error or "No local writer grant at runtime/workspace/ui-live-approval.json.")
    st.divider()
    st.caption("Local workspace · reviewed public benchmark tasks only")

try:
    spec=WorkspaceSpec(task_id=tid,audience=audience,requirements=tuple(required.splitlines()),mode=mode,
        memory_mode=mem,namespace=namespace,snapshot=fid,budget=budget,independent_judge=independent,
        live_bundle_digest=bundle.fingerprint if bundle else None)
    spec_error=None
except ValueError:
    spec=None;spec_error="Configuration is not an exact reviewed task, valid namespace, frozen snapshot or live grant. Restore the pinned inputs or review configuration."

# Never display/export a different task/configuration under the currently selected inputs.
if job and (spec is None or job.spec.fingerprint!=spec.fingerprint):
    if not job.done.is_set():
        job.cancel()
        st.warning("Configuration changed; cancelling the previous run before starting another.")
    else:
        st.session_state.workspace_job=None;job=None;busy=False
    stale=True
else:stale=False

st.title("Technical Writer Lab")
st.caption("Evidence-grounded drafting, critique, revision and lesson memory")
if mode=="offline":st.badge("OFFLINE · SCRIPTED",color="green",icon=":material/shield:")
else:st.badge("LIVE · REVIEW REQUIRED",color="orange",icon=":material/policy:")
view=st.segmented_control("Workspace view",["Writer","Lesson memory","Experiments"],default="Writer",key="workspace_view",disabled=busy)
if view is None:view="Writer"

if view=="Lesson memory":
    memory_manager(root,namespace)
elif view=="Experiments":
    evaluation_view()
else:
    with st.container(border=True):
        st.caption(f"{task.id} · {task.family.replace('-',' ').title()}")
        st.subheader(task.task)
        st.markdown(escaped(task.audience))
        st.caption(f"Requirements: {len(task.must_cover)} · Maximum revisions: {budget.max_revisions} · Memory: {mem.upper()}")
        live_ok=True
        if spec_error:st.warning(spec_error)
        if mode=="live":
            live_ok,message=live_status(spec,bundle,root,confirmed=confirmed,environment=os.environ) if spec else (False,"Live preflight pending.")
            (st.success if live_ok else st.warning)(message)
        start,cancel=st.columns(2)
        if start.button("Run writer",type="primary",disabled=busy or spec is None or not live_ok,width="stretch"):
            st.session_state.workspace_job=WorkspaceJob(spec,root,bundle=bundle,confirmed=confirmed).start()
            st.rerun()
        if cancel.button("Cancel run",disabled=not busy or (job.cancel_event.is_set() if job else False),width="stretch"):
            job.cancel();st.rerun()
    if job is None:
        st.info("Choose a reviewed task and run the actual writer to inspect drafts, rubric scores, evidence, memory and usage.")
    elif stale:
        st.warning("Previous run is hidden because its configuration differs. Wait for cancellation to finish.")
        @st.fragment(run_every=0.25)
        def stale_panel():
            if job.done.is_set():st.rerun()
            st.caption("Waiting for the prior worker to stop.")
        stale_panel()
    elif busy:
        @st.fragment(run_every=0.25)
        def running_panel():
            snap=job.snapshot()
            if snap["done"]:st.rerun()
            with st.container(border=True):
                st.subheader("Live graph progress")
                render_progress(snap)
        running_panel()
    else:
        snap=job.snapshot()
        if snap["error"]:
            st.error(f"Run ended: {snap['error']}. No provider error payload is displayed.")
            render_progress(snap)
        elif snap["result"]:
            result_view(snap["result"])
        else:st.warning("Run ended without a result.")
