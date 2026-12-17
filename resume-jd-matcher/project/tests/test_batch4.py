"""Batch 4 offline integration: real parsers, synthetic services, bounded batch/UI."""
import asyncio
import csv
from dataclasses import replace
from decimal import Decimal
from io import BytesIO, StringIO
import json
from pathlib import Path
import threading
import time
from zipfile import ZipFile

import pytest
from streamlit.testing.v1 import AppTest

from batch_metrics import Call, Price, estimated_cost, load_price, total
from batch_pipeline import InputDocument, bounded_input, folder_inputs, read_local, run_batch, process_batch, MAX_BYTES, MAX_BATCH_BYTES
from batch_run import demo_inputs
from demo_services import SyntheticService
from extraction import ProviderResponse, ProviderFault, FaultCode, Usage
from exports import comparison_rows, comparison_csv, scorecard_markdown, scorecards_zip, csv_safe
from identity_probe import probe, variant_registry
from privacy import FixtureRegistry, prepare_document
from rubric import InstructorRubricProvider
from test_batch2 import mock_adapter

ROOT=Path(__file__).resolve().parents[1]

@pytest.fixture(scope="module")
def demo():
    jd,docs=demo_inputs()
    service=SyntheticService(exercise_retry=True)
    return run_batch(jd,docs,service,service)

def test_actual_demo_and_metrics(demo):
    assert demo.job_status=="validated"
    assert len(demo.job_metrics.calls)==1
    assert [i.review_id for i in demo.items]==[f"DOC-{n:03d}" for n in range(1,6)]
    assert [i.scorecard.processing.status for i in demo.items]==["completed","flagged","failed","completed","flagged"]
    first,unknown,failed,other,scanned=demo.items
    assert first.scorecard.score==other.scorecard.score==pytest.approx(93.3333333333333)
    assert first.metrics.extraction_attempts==2 and first.metrics.validation_retries==1
    assert len(first.metrics.calls)==3 and [c.phase for c in first.metrics.calls]==["extraction","extraction","rubric"]
    assert len(other.metrics.calls)==2
    assert first.metrics.elapsed_seconds>0 and demo.elapsed_seconds>0
    assert first.metrics.provider=="scripted_offline" and first.metrics.model=="synthetic-grammar-v1"
    assert first.metrics.input_tokens is None and first.metrics.estimated_usd is None
    assert unknown.scorecard.score is None and unknown.scorecard.must_have_coverage.unknown==2
    assert failed.metrics.calls==() and failed.metrics.input_tokens==0 and failed.scorecard.score is None
    assert "type_mismatch" in failed.scorecard.processing.warnings
    assert scanned.metrics.calls==() and scanned.scorecard.score is None

def test_gap_questions_and_provenance(demo):
    first,unknown,failed,*_=demo.items
    partial=next(g for g in first.guidance if g.status=="partial_evidence")
    assert "If you actually used" in partial.question and partial.evidence
    view=FixtureRegistry().expected_view("R001")
    for e in partial.evidence:
        assert view.text[e.start_offset:e.end_offset]==e.quote and e.view_id==view.view_id
    assert any(g.status=="missing_evidence" and not g.evidence and "If you actually used" in g.question for g in unknown.guidance)
    assert failed.guidance and all(g.status=="unverified_extraction" and not g.evidence for g in failed.guidance)
    assert all("?" in g.question or g.question.endswith("unstated.") for i in demo.items for g in i.guidance)

def test_exports_and_stable_ids(demo):
    data=comparison_csv(demo).decode()
    rows=list(csv.DictReader(StringIO(data)))
    assert [r["Review ID"] for r in rows]==[i.review_id for i in demo.items]
    assert rows[0]["Evidence score"]=="93.3333" and rows[1]["Evidence score"]==""
    assert rows[2]["Status"]=="failed" and rows[0]["Estimated USD"]==""
    with ZipFile(BytesIO(scorecards_zip(demo))) as z:
        assert set(z.namelist())=={"comparison.csv",*(i.review_id+".md" for i in demo.items)}
        assert z.read("comparison.csv").decode()==data
        content=z.read("DOC-001.md").decode()
        assert "93.3333" in content and "0.60" in content and "0.40" in content
        assert "Canonical candidate view" in content and "Quote:" in content
        assert "Shared JD metrics" in content and "Extraction attempts: 2" in content
        assert "Combined score withheld" in z.read("DOC-003.md").decode()
        assert all("example.invalid" not in z.read(path).decode() for path in z.namelist())
    assert len(comparison_rows(demo))==5

@pytest.mark.parametrize("payload",["=1+1","+cmd","-1","@SUM(A1)","  =1","\t=1","\r+2","\n@x","\x00=1"])
def test_formula_injection(payload):
    assert csv_safe(payload).startswith("'")

def test_private_and_wrong_role_boundary():
    jd,docs=demo_inputs(single=True)
    private=InputDocument("Sensitive Person secret@example.invalid.txt",
        b"Name: Sensitive Person\nEmail: secret@example.invalid\nSKILLS: Python, SQL, FastAPI\nPROFILE: Private software project with confidential data")
    altered=InputDocument(docs[0].filename,docs[0].data+b"changed")
    ex=SyntheticService()
    result=run_batch(jd,[private,altered,jd],ex,ex)
    assert all(not i.metrics.calls and i.scorecard.score is None for i in result.items)
    assert "private_review_required" in result.items[0].scorecard.processing.warnings
    assert "document_kind_mismatch" in result.items[2].scorecard.processing.warnings
    output=comparison_csv(result).decode()+"".join(scorecard_markdown(i,result) for i in result.items)
    assert "Sensitive Person" not in output and "secret@example.invalid" not in output
    # An invalid JD must prevent even known candidate provider calls.
    invalid=run_batch(private,docs,ex,ex)
    assert not invalid.job_metrics.calls and not invalid.items[0].metrics.calls
    assert "job_unverified" in invalid.items[0].scorecard.processing.warnings

def test_name_swap_invariance_and_real_provider_boundary(tmp_path):
    assert probe()["identical_components_and_evidence_offsets"]
    registry,docs=variant_registry(tmp_path)
    view=prepare_document(docs[0].filename,docs[0].data,registry).approved
    assert view and "Avery" not in view.text
    seen=[];adapter=mock_adapter([],seen)
    from schemas import Candidate
    with pytest.raises(ProviderFault) as err: adapter.extract_once(view,Candidate,())
    assert err.value.code==FaultCode.PRIVACY and not seen

def test_limits_folder_safe(tmp_path):
    jd,docs=demo_inputs(single=True);ex=SyntheticService()
    for count in (0,51):
        with pytest.raises(ValueError,match="document_count_limit"): run_batch(jd,docs*count,ex,ex)
    with pytest.raises(ValueError,match="concurrency_limit"): run_batch(jd,docs,ex,ex,concurrency=6)
    too_big=bounded_input("x.txt",b"x"*(MAX_BYTES+1))
    assert too_big.input_flag=="file_too_large"
    r=run_batch(jd,[too_big],ex,ex)
    assert "file_too_large" in r.items[0].scorecard.processing.warnings and not r.items[0].metrics.calls
    over=InputDocument("x.txt",b"x"*MAX_BYTES)
    with pytest.raises(ValueError,match="aggregate_file_limit"): run_batch(jd,[over]*9,ex,ex)
    (tmp_path/"B.txt").write_bytes(b"two")
    (tmp_path/"A.txt").write_bytes(b"one")
    (tmp_path/"link.txt").symlink_to(tmp_path/"A.txt")
    (tmp_path/"dir").mkdir()
    assert [d.data for d in folder_inputs(tmp_path)]==[b"one",b"two",b""]
    assert read_local(tmp_path/"link.txt").input_flag=="unsupported_type"

class Tracking(SyntheticService):
    label="deterministic_test"
    model="test-fixture"
    def __init__(self,*,rate_limit=False,delay=.035):
        super().__init__();self.lock=threading.Lock();self.active=0;self.peak=0;self.seen=[];self.rate_limit=rate_limit;self.delay=delay
        self.started=threading.Event()
    def extract_once(self,view,response_model,feedback):
        with self.lock:
            self.active+=1;self.peak=max(self.peak,self.active);self.seen.append(view.document_id)
            if view.kind=="candidate": self.started.set()
        try:
            if view.kind=="candidate":
                time.sleep(self.delay)
                if self.rate_limit: raise ProviderFault(FaultCode.RATE_LIMIT,Usage(3,0))
            r=super().extract_once(view,response_model,feedback)
            return ProviderResponse(r.data,Usage(11,7))
        finally:
            with self.lock:self.active-=1
    def propose(self,*args):
        r=super().propose(*args)
        return ProviderResponse(r.data,Usage(19,5))

def test_twenty_documents_concurrency_order_usage():
    jd,docs=demo_inputs(single=True)
    registry=FixtureRegistry()
    valid=[read_local(ROOT/"fixtures/generated"/registry.entries[id]["file"]) for id in (
        "R001","R002","R003","R004","R005","R006","R007","R008","R010","R011","R012","R013","R014","R016","R017","R018","R019","R020","R022","R023")]
    t=Tracking()
    b=run_batch(jd,valid,t,t)
    assert len(b.items)==20 and t.seen.count("JD001")==1 and 1<t.peak<=5
    assert [i.scorecard.candidate_document_id for i in b.items]==[Path(d.filename).stem for d in valid]
    assert b.job_metrics.input_tokens==11 and b.job_metrics.output_tokens==7
    assert all(i.metrics.input_tokens==30 and i.metrics.output_tokens==12 and i.metrics.estimated_usd is None for i in b.items)

def test_rate_limit_stops_new_service_calls():
    jd,docs=demo_inputs(single=True);t=Tracking(rate_limit=True)
    b=run_batch(jd,docs*20,t,t)
    assert b.rate_limit_observed and all(i.scorecard.score is None for i in b.items)
    assert 1<=len([s for s in t.seen if s=="R001"])<=5 and t.active==0
    assert any(i.metrics.blocked==("rate_limit",) and not i.metrics.calls for i in b.items)
    assert any(i.metrics.input_tokens==3 and i.metrics.output_tokens==0 for i in b.items)

def test_safe_cooperative_cancel_and_drain():
    jd,docs=demo_inputs(single=True);t=Tracking(delay=.15)
    async def scenario():
        task=asyncio.create_task(process_batch(jd,docs*20,t,t))
        await asyncio.to_thread(t.started.wait,5)
        task.cancel()
        with pytest.raises(asyncio.CancelledError): await task
        assert t.active==0
        before=len(t.seen)
        await asyncio.sleep(.1)
        assert len(t.seen)==before and before<=6
    asyncio.run(scenario())

def test_precancelled_work_is_not_sent():
    jd,docs=demo_inputs(single=True);t=Tracking();cancel=threading.Event();cancel.set()
    b=run_batch(jd,docs,t,t,cancel_event=cancel)
    assert b.cancelled and not t.seen and b.items[0].scorecard.score is None

def test_price_snapshot_and_missing_usage(tmp_path):
    p=tmp_path/"pricing.json"
    p.write_text(json.dumps({"currency":"USD","source":"https://example.invalid/pricing","as_of":"2026-12-16",
        "models":{"test-model":{"input_per_million":"2.00","output_per_million":"8.00"}}}))
    price=load_price(p,"test-model")
    assert price and estimated_cost(price,1_000_000,500_000)=="6.00"
    assert estimated_cost(price,None,4) is None and load_price(p,"other") is None
    calls=(Call("extraction","response",.1,5,4),Call("rubric","response",.1,None,3))
    assert total(calls,"input_tokens") is None and total(calls,"output_tokens")==7
    p.write_text('{"currency":"USD","source":"https://example.invalid/?secret=abc","as_of":"2026-12-16","models":{"test-model":{"input_per_million":2,"output_per_million":8}}}')
    assert load_price(p,"test-model") is None

def test_streamlit_app_actual_demo_and_single_selection():
    app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
    assert not app.exception and app.radio[0].value=="Synthetic comparison"
    app.button[0].click().run()
    assert not app.exception and [m.value for m in app.metric]==["5","2","2","1"]
    assert app.selectbox[0].options==[f"DOC-{i:03d}" for i in range(1,6)]
    app.selectbox[0].set_value("DOC-003").run()
    assert not app.exception and any("Combined score withheld" in m.value and "type mismatch" in m.value.replace("\\_"," ") for m in app.markdown)
    app.button[1].click().run()
    assert not app.exception and not app.metric
    app.radio[0].set_value("Single-candidate self-assessment").run()
    app.button[0].click().run()
    assert not app.exception and app.metric[0].value=="1" and app.selectbox[0].options==["DOC-001"]

def test_sdk_mock_batch_retries_usage_and_no_mock_cost():
    from schemas import Candidate
    from grounding import verify_grounding
    from skill_matching import SkillMap, match_requirement
    jd,docs=demo_inputs(single=True);reg=FixtureRegistry();service=SyntheticService()
    cview=reg.expected_view("R001");jview=reg.expected_view("JD001")
    from schemas import JobSpec
    jpayload=service.extract_once(jview,JobSpec,()).data
    cpayload=service.extract_once(cview,Candidate,()).data
    job=verify_grounding(JobSpec.model_validate(jpayload),jview)
    matches=[match_requirement(req,cat,cpayload["skills"],SkillMap()) for cat,reqs in (("must_have",job.must_have),("nice_to_have",job.nice_to_have)) for req in reqs]
    rubric_payload=service.propose(cview,jview,job,matches).data
    # Mock HTTP usage (81/12) is scripted, never billed or presented as actual provider usage.
    seen=[];adapter=mock_adapter([jpayload,{},cpayload,rubric_payload],seen)
    price=Price("gpt-4o-mini",Decimal("2"),Decimal("8"),"2026-12-16","https://example.invalid/pricing")
    result=run_batch(jd,docs,adapter,InstructorRubricProvider(adapter),price=price)
    item=result.items[0]
    assert len(seen)==4 and item.scorecard.score==pytest.approx(93.333333333)
    assert result.job_metrics.input_tokens==81 and result.job_metrics.output_tokens==12
    assert item.metrics.input_tokens==243 and item.metrics.output_tokens==36 and item.metrics.validation_retries==1
    assert item.metrics.provider=="httpx_mock" and item.metrics.estimated_usd is None
    assert all("example.invalid" not in json.dumps(msg) for msg in seen)

def test_max_fifty_failed_rows_in_order():
    jd,_=demo_inputs(single=True);service=SyntheticService()
    b=run_batch(jd,[InputDocument(f"secret-{i}.pdf",b"bad") for i in range(50)],service,service)
    assert len(b.items)==50 and b.items[-1].review_id=="DOC-050"
    assert all(i.scorecard.processing.status=="failed" and not i.metrics.calls for i in b.items)
    assert "secret-" not in comparison_csv(b).decode()

def test_formula_unicode_control():
    assert csv_safe("\ufeff\u200b=1")=="'=1"

def test_streamlit_real_upload_controls_and_private_isolation():
    jd,docs=demo_inputs()
    app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
    app.radio[1].set_value("Local uploads").run()
    assert len(app.file_uploader)==2 and app.file_uploader[1].accept_multiple_files
    assert set(app.file_uploader[0].allowed_type)=={".pdf",".docx",".txt"}
    app.file_uploader[0].upload(jd.filename,jd.data,"text/plain")
    for d in docs[:4]:
        app.file_uploader[1].upload(d.filename,d.data,"application/octet-stream")
    app.file_uploader[1].upload("Sensitive Person.txt",
        b"Name: Sensitive Person\nEmail: secret@example.invalid\nPROFILE: Confidential work experience and skills in Python programming.", "text/plain")
    app.button[0].click().run()
    assert not app.exception
    table=app.dataframe[0].value
    assert table["Status"].tolist()==["completed","flagged","failed","completed","flagged"]
    assert table["Evidence score"].iloc[0]==pytest.approx(93.3333)
    app.selectbox[0].set_value("DOC-005").run()
    assert not app.exception
    visible="\n".join(m.value for m in app.markdown)
    assert "private\\_review\\_required" in visible and "secret@example.invalid" not in visible and "Sensitive Person" not in visible
    app.button[1].click().run()
    assert not app.metric and all(not u.value for u in app.file_uploader)

def test_per_item_extraction_exhaustion_does_not_block_other_item():
    jd,docs=demo_inputs()
    class MalformedOne(SyntheticService):
        def extract_once(self,view,response_model,feedback):
            if view.document_id=="R001": return ProviderResponse({},Usage(2,1))
            return super().extract_once(view,response_model,feedback)
    service=MalformedOne()
    b=run_batch(jd,[docs[0],docs[3]],service,service)
    first,second=b.items
    assert first.scorecard.processing.status=="failed" and first.metrics.extraction_attempts==4
    assert first.metrics.validation_retries==3 and len(first.metrics.calls)==4
    assert first.metrics.attempt_outcomes==("validation_failed",)*4
    assert first.metrics.input_tokens==8 and first.metrics.output_tokens==4
    assert second.scorecard.processing.status=="completed"

def test_streamlit_changed_setup_invalidates_previous_review():
    app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
    app.button[0].click().run()
    assert app.metric[0].value=="5"
    app.radio[0].set_value("Single-candidate self-assessment").run()
    assert not app.exception and not app.metric and not app.dataframe
    app.button[0].click().run()
    assert app.metric[0].value=="1"
    app.radio[1].set_value("Local uploads").run()
    assert not app.exception and not app.metric and not app.dataframe
