"""Batch 07: exercise real Streamlit widgets, graph worker and admission edges."""
import json
from pathlib import Path
import sys
from threading import Event

import pytest
from pydantic import ValidationError
from streamlit.testing.v1 import AppTest
from technical_writer.contracts import digest
from technical_writer.registry import ROOT, load_pinned_registry
from technical_writer.settings import BudgetLimits
from technical_writer.memory_fixtures import MemoryOfflineModels
from technical_writer.memory_store import StoreError
from technical_writer.lesson_schema import Review

sys.path.insert(0,str(ROOT))
from ui.runtime import (WorkspaceSpec,WorkspaceJob,WorkspaceResult,LocalLiveBundle,local_store,
                        live_status,read_live_bundle,export_json,export_markdown,diff_text)
from ui.safe_render import escaped,safe_source_url
from test_batch06_experiment import live_bundle

TASKS=load_pinned_registry()

def spec(tid="T01",**kwargs):
    t=TASKS[tid]
    return WorkspaceSpec(task_id=tid,audience=t.audience,requirements=t.must_cover,**kwargs)

def finish(job):
    assert job.done.wait(25)
    snap=job.snapshot()
    assert snap["error"] is None,snap
    assert snap["result"] is not None
    return snap["result"]

def widget(widgets,label):
    return next(w for w in widgets if w.label==label)

def app(tmp_path,monkeypatch):
    monkeypatch.setenv("DAY06_UI_RUNTIME",str(tmp_path))
    a=AppTest.from_file(str(ROOT/"app.py"),default_timeout=25).run()
    assert not a.exception
    return a

def run(a):
    widget(a.button,"Run writer").click().run()
    result=finish(a.session_state["workspace_job"])
    a.run()
    assert not a.exception
    return result

def view(a,name):
    a.get("segmented_control")[0].set_value(name).run()
    assert not a.exception

@pytest.mark.parametrize("changes",[
    {"audience":"Unreviewed audience"}, {"requirements":("Arbitrary",)},
    {"namespace":"../private"}, {"memory_mode":"frozen"}, {"snapshot":"0"*64},
    {"live_bundle_digest":"0"*64}, {"mode":"live"},
])
def test_scope_rejects(changes):
    with pytest.raises(ValidationError):
        WorkspaceSpec.model_validate({**spec().model_dump(),**changes})

@pytest.mark.parametrize("mode",["learn","read"])
def test_heldout_rejects_active_memory(mode):
    with pytest.raises(ValidationError):spec("T11",memory_mode=mode)

def test_actual_graph_export_and_off_isolation(tmp_path,monkeypatch):
    import ui.runtime as runtime
    def forbidden(*args):raise AssertionError("OFF touched store")
    monkeypatch.setattr(runtime,"local_store",forbidden)
    job=WorkspaceJob(spec(),tmp_path).start()
    r=finish(job);g=r.run.graph;report=g.report
    assert report.stop_reason=="diminishing_returns" and report.selected_round==0 and len(report.drafts)==2
    assert [(p.stage,p.round,p.status,p.attempts) for p in r.progress if p.stage in runtime.STAGES and p.status!="running"]==[
        (n.stage,n.round,n.status,n.attempts) for n in g.nodes]
    assert len(r.judged)==2 and all(j.record.rating.provenance=="scripted_not_measured" for j in r.judged)
    assert r.run.usage.provider_attempts==0 and r.run.usage.attempts_embedding==0
    assert r.run.usage.attempts_model==4 and all(j.record.usage.provider_attempts==0 for j in r.judged)
    data=json.loads(export_json(r));assert data["sha256"]==digest(data["workspace"])
    assert WorkspaceResult.model_validate(data["workspace"])==r
    md=export_markdown(r).decode();assert "Round 0" in md and "scripted_not_measured" in md
    assert escaped(g.selected_draft.claims[0].text) in md
    assert diff_text(*report.drafts).startswith("--- Round 0")
    assert not tmp_path.joinpath("memory").exists()

def test_app_inputs_history_and_stale(tmp_path,monkeypatch):
    a=app(tmp_path,monkeypatch)
    assert widget(a.radio,"Execution mode").value=="offline"
    assert widget(a.selectbox,"Memory mode").value=="off"
    assert widget(a.text_area,"Target audience").value==TASKS["T01"].audience
    r=run(a)
    assert widget(a.metric,"Best draft").value=="Round 0"
    assert widget(a.metric,"Draft count").value=="2"
    assert any(t.value=="Five-criterion rubric" for t in a.subheader)
    widget(a.radio,"Inspect draft round").set_value(1).run()
    assert not a.exception and any(t.value=="Compare adjacent drafts" for t in a.subheader)
    assert any("--- Round 0" in t.value for t in a.code)
    widget(a.text_area,"Target audience").set_value("Changed audience").run()
    assert widget(a.button,"Run writer").disabled
    assert not a.metric and a.session_state["workspace_job"] is None
    widget(a.button,"Restore pinned inputs").click().run()
    assert not widget(a.button,"Run writer").disabled
    widget(a.radio,"Execution mode").set_value("live").run()
    assert widget(a.button,"Run writer").disabled and not a.exception
    widget(a.radio,"Execution mode").set_value("offline").run()
    widget(a.selectbox,"Technical task").set_value("T11").run()
    assert widget(a.text_area,"Target audience").value==TASKS["T11"].audience
    assert widget(a.selectbox,"Memory mode").value=="off"
    assert len(widget(a.selectbox,"Memory mode").options)==2

def test_memory_ui_review_freeze_heldout_reset(tmp_path,monkeypatch):
    a=app(tmp_path,monkeypatch)
    widget(a.selectbox,"Memory mode").set_value("learn").run()
    r=run(a);assert r.run.extraction and r.run.extraction.candidates
    store=local_store(tmp_path,"writer-local")
    pending=store.inspect();assert pending.lessons and all(l.review.status=="pending" for l in pending.lessons)
    view(a,"Lesson memory")
    assert widget(a.metric,"Stored rules").value==str(len(pending.lessons))
    assert widget(a.button,"Save lesson review").disabled
    widget(a.selectbox,"Approved lesson scope").set_value("global").run()
    widget(a.text_input,"Review rationale").set_value("Reviewed for general writing guidance.").run()
    widget(a.button,"Save lesson review").click().run()
    assert not a.exception
    approved=store.inspect();assert sum(l.review.status=="approved" for l in approved.lessons)==1
    widget(a.button,"Freeze current snapshot").click().run()
    assert not a.exception and widget(a.metric,"Frozen snapshots").value=="1"
    fid=widget(a.selectbox,"Inspect frozen snapshot").value
    assert store.read_frozen(fid).fingerprint==approved.fingerprint
    view(a,"Writer")
    widget(a.selectbox,"Technical task").set_value("T11").run()
    widget(a.selectbox,"Memory mode").set_value("frozen").run()
    assert widget(a.selectbox,"Frozen snapshot").value==fid
    held=run(a)
    assert held.run.snapshot_digest==fid and held.run.extraction is None and not held.run.updates
    assert store.inspect().fingerprint==approved.fingerprint
    view(a,"Lesson memory")
    assert widget(a.button,"Reset active store").disabled
    widget(a.text_input,"Type the exact namespace").set_value("writer-local").run()
    widget(a.checkbox,"Confirm active lesson store reset").check().run()
    widget(a.button,"Reset active store").click().run()
    assert not a.exception and len(store.inspect().lessons)==0
    assert store.read_frozen(fid).fingerprint==approved.fingerprint
    assert widget(a.metric,"Frozen snapshots").value=="1"

def test_review_compare_and_swap(tmp_path):
    r=finish(WorkspaceJob(spec(memory_mode="learn"),tmp_path).start())
    store=local_store(tmp_path,"writer-local")
    old=store.inspect()
    assert r.run.extraction and old.lessons
    review=Review(status="approved",reviewer="operator",reason="Reviewed for general writing guidance.")
    store.review(old.lessons[0].id,review,expected_digest=old.fingerprint,scope="global")
    with pytest.raises(StoreError):store.reset(namespace="writer-local",expected_digest=old.fingerprint)

def test_budget_and_cancel(tmp_path,monkeypatch):
    r=finish(WorkspaceJob(spec(budget=BudgetLimits(max_model_attempts=1)),tmp_path).start())
    assert r.run.graph.report.stop_reason=="budget"
    assert r.run.graph.report.selected_round is None
    orig=MemoryOfflineModels.complete;started=Event();release=Event()
    def slow(self,req,*args):
        if req.role=="actor":
            started.set();assert release.wait(10)
        return orig(self,req,*args)
    monkeypatch.setattr(MemoryOfflineModels,"complete",slow)
    j=WorkspaceJob(spec(),tmp_path).start()
    assert started.wait(10)
    j.cancel();release.set();r=finish(j)
    assert r.cancelled and r.run.usage.attempts_model==1 and not r.judged
    assert r.run.graph.report.stop_reason=="budget" and r.run.graph.report.selected_round is None

def test_app_cancel_and_failure(tmp_path,monkeypatch):
    orig=MemoryOfflineModels.complete;started=Event();release=Event()
    def slow(self,req,*args):
        if req.role=="actor":
            started.set();assert release.wait(15)
        return orig(self,req,*args)
    monkeypatch.setattr(MemoryOfflineModels,"complete",slow)
    a=app(tmp_path,monkeypatch)
    widget(a.button,"Run writer").click().run()
    j=a.session_state["workspace_job"];assert started.wait(10)
    assert not widget(a.button,"Cancel run").disabled
    widget(a.button,"Cancel run").click().run()
    release.set();assert finish(j).cancelled
    a.run();assert not a.exception
    assert any("Cancellation requested" in w.value for w in a.warning)
    assert widget(a.metric,"Best draft").value=="None"

def test_safe_markdown_and_links():
    x=escaped("<script>alert(1)</script>\n![image](https://evil.test) [link](javascript:evil)")
    assert "\\<script\\>" in x and "\\!\\[" in x and "\n" not in x
    for u in ("javascript:alert(1)","https://evil.test/","https://faiss.ai/?utm_source=x","https://faiss.ai/#x","http://faiss.ai/"):
        assert safe_source_url("T01",u) is None
    assert safe_source_url("T01","https://faiss.ai/")=="https://faiss.ai/"

def test_actual_evaluation_view(tmp_path,monkeypatch):
    a=app(tmp_path,monkeypatch)
    view(a,"Experiments")
    assert widget(a.metric,"Writer runs").value=="70"
    assert widget(a.metric,"Real provider attempts").value=="0"
    assert any("Human calibration Pending" in i.value for i in a.info)

def test_live_admission_mock_only(tmp_path,live_bundle):
    p,auth,env,calls=live_bundle
    grant=auth.grants[0].writer
    b=LocalLiveBundle(task_id=p.schedule[0].task_id,budget=p.budget,roles=p.roles,prices=p.price_basis,approval=grant)
    s=spec(b.task_id,mode="live",budget=b.budget,independent_judge=False,live_bundle_digest=b.fingerprint)
    assert read_live_bundle(tmp_path) is None
    (tmp_path/"ui-live-approval.json").write_text(b.model_dump_json())
    assert read_live_bundle(tmp_path)==b
    assert not live_status(s,b,tmp_path,confirmed=False,environment=env)[0]
    assert not live_status(s,b,tmp_path,confirmed=True,environment={})[0]
    assert live_status(s,b,tmp_path,confirmed=True,environment=env)[0] and not calls
    r=finish(WorkspaceJob(s,tmp_path,bundle=b,confirmed=True,environment=env).start())
    assert calls==["search","actor","critic"]
    assert r.run.usage.configured_live_cost_microusd==5560 and not r.judged
    assert r.run.graph.report.mode=="live" and r.run.usage.provider_attempts==3
    assert b"dummy-test" not in export_json(r)
    assert not live_status(s,b,tmp_path,confirmed=True,environment=env)[0]
    j=WorkspaceJob(s,tmp_path,bundle=b,confirmed=True,environment=env).start();assert j.done.wait(10)
    assert j.error=="provider admission rejected" and len(calls)==3

def test_failed_search_ui_and_corrupt_store(tmp_path,monkeypatch):
    from technical_writer.graph_fixtures import GraphOfflineSearch
    from technical_writer.providers import TransportResponse
    from technical_writer.contracts import Units
    monkeypatch.setattr(GraphOfflineSearch,"search",lambda self,req,timeout:TransportResponse({"results":[]},Units(search_credits=1)))
    a=app(tmp_path,monkeypatch)
    result=run(a)
    assert result.run.graph.report.stop_reason=="failure"
    assert result.run.graph.report.selected_round is None
    assert any("Stopped safely: failure" in w.value for w in a.warning)
    assert widget(a.metric,"Best draft").value=="None"
    store=local_store(tmp_path,"writer-local")
    store.directory.mkdir(parents=True,exist_ok=True)
    store.path.write_text("{corrupted")
    view(a,"Lesson memory")
    assert any("integrity check failed" in e.value for e in a.error)
