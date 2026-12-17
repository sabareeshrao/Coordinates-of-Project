from decimal import Decimal
import json
import pytest
from pydantic import ValidationError
from technical_writer.contracts import *
from technical_writer.evidence import *
from technical_writer.prompts import *
from technical_writer.providers import ProviderGateway, SearchRequest, AdmissionError, ProviderFailure
from technical_writer.registry import load_pinned_registry

@pytest.fixture
def setup():
    task=load_pinned_registry()["T01"]
    gateway=ProviderGateway.offline(task)
    result=gateway.search(SearchRequest(task=task,query="HNSW IVF technical documentation",round=0))
    request=RoleRequest(task=task,role="actor",round=0,evidence=result.records)
    draft=gateway.model(request)
    return task,gateway,result,request,draft

@pytest.mark.parametrize("field,value",[
    ("correctness",True),("correctness",9.0),("correctness","9"),("correctness",0),
    ("evidence",11),("concision",-1),("overall",8.0),("extra",6),
])
def test_strict_rubric(field,value):
    scores=dict.fromkeys(CRITERIA,8); scores[field]=value
    with pytest.raises(ValidationError): RubricScores.model_validate(scores)

def test_exact_criterion_mean():
    scores=RubricScores(correctness=9,completeness=7,clarity=9,evidence=6,concision=8)
    assert scores.overall==Decimal("7.8")
    assert "overall" not in scores.model_dump()

def test_draft_attribution_scope(setup):
    task,gateway,result,request,draft=setup
    assert draft.round==0 and draft.task_id==task.id
    attr=gateway.attribution(draft)
    assert attr[0]["quote"] in result.records[0].excerpt
    assert attr[0]["origin"]=="scripted_fixture" and attr[0]["verification"]=="retrieved_excerpt_match_only"
    assert attr[0]["source_id"]==result.records[0].source_id

@pytest.mark.parametrize("bad_quote",["Fabricated entirely new sentence","Unknown excerpt for citation"])
def test_invented_quotes_rejected(setup,bad_quote):
    task,gateway,result,request,draft=setup
    with pytest.raises(GroundingError):
        convert_output(request,{"title":"A draft title","claims":[{"text":"A test paragraph.","citations":[{"evidence_id":result.records[0].evidence_id,"quote":bad_quote}]}]})

def test_missing_and_fabricated_citation(setup):
    _,_,_,request,_=setup
    for citations in ([],[{"evidence_id":"E-"+"0"*64,"quote":"unverified unknown quote"}]):
        with pytest.raises(GroundingError):
            convert_output(request,{"title":"A draft title","claims":[{"text":"A test paragraph.","citations":citations}]})

def test_wrong_evidence_identity(setup):
    _,_,result,_,_=setup
    data=result.records[0].model_dump()
    data["source_id"]="S-"+"0"*64
    with pytest.raises(ValidationError): Evidence.model_validate(data)

def test_forged_evidence_not_retrieved_by_gateway(setup):
    task,gateway,_,_,_=setup
    fake=make_evidence(task,"technical search","https://github.com/facebookresearch/faiss/wiki/Fake","Unretrieved but plausible","A counterfeit excerpt long enough to be cited.","scripted_fixture")
    with pytest.raises(AdmissionError,match="evidence_not_retrieved"):
        gateway.model(RoleRequest(task=task,role="actor",round=0,evidence=(fake,)))

def test_cross_task_and_altered_task_rejected(setup):
    task,gateway,result,_,_=setup
    other=load_pinned_registry()["T02"]
    with pytest.raises(AdmissionError): gateway.search(SearchRequest(task=other,query="database index",round=0))
    mutated=task.model_copy(update={"task":"A modified private or non-reviewed task"})
    with pytest.raises(AdmissionError): ProviderGateway.offline(mutated)

def test_critic_validates_quote_required_issue_and_no_model_overall(setup):
    task,gateway,result,_,draft=setup
    req=RoleRequest(task=task,role="critic",round=0,evidence=result.records,draft=draft)
    out=gateway.model(req)
    assert out.overall==Decimal(6) and out.issues[0].quote in draft.body
    raw={"scores":dict.fromkeys(CRITERIA,6),"issues":[],"search_queries":[]}
    with pytest.raises(ValidationError): convert_output(req,raw)
    raw["issues"]=[{"criterion":"clarity","quote":"this does not occur in the original draft","explanation":"test defect","proposed_fix":"fix the error","missing_requirement":""}]
    with pytest.raises(GroundingError): convert_output(req,raw)
    raw["scores"]["overall"]=6
    with pytest.raises(ValidationError): convert_output(req,raw)

def test_role_judge_blind_and_revisor_changelog(setup):
    task,gateway,result,_,draft=setup
    criticism=gateway.model(RoleRequest(task=task,role="critic",round=0,evidence=result.records,draft=draft))
    review=RoleRequest(task=task,role="judge",round=0,evidence=result.records,draft=draft)
    data=json.loads(review.messages()[1][1])
    assert not set(data)&{"round","critique","lessons","split","max_queries"}
    assert gateway.model(review).draft_fingerprint==draft.fingerprint
    req=RoleRequest(task=task,role="revisor",round=1,evidence=result.records,draft=draft,critique=criticism)
    revision=gateway.model(req)
    assert revision.draft.round==1 and revision.previous_draft_fingerprint==draft.fingerprint
    assert revision.changes[0].issue_id==criticism.issues[0].id
    with pytest.raises(GroundingError): convert_output(req,{"draft":{"title":draft.title,"claims":[c.model_dump(mode="json") for c in draft.claims]},"changes":[{"issue_id":"I-99","description":"made up change"}]})

def test_lesson_provenance_and_report(setup):
    task,gateway,result,_,draft=setup
    c=gateway.model(RoleRequest(task=task,role="critic",round=0,evidence=result.records,draft=draft))
    lessons=gateway.model(RoleRequest(task=task,role="lesson_extractor",round=0,evidence=result.records,draft=draft,critique=c))
    assert lessons[0].source_task_ids==(task.id,) and lessons[0].source_issue_ids==("I-01",)
    report=RunReport(task_id=task.id,task_fingerprint=task.fingerprint(),mode="offline",drafts=(draft,),critiques=(c,),revisions=(),selected_round=0,stop_reason="failure",usage=gateway.ledger.summary())
    assert report.usage.provider_attempts==0
    with pytest.raises(ValidationError): RunReport.model_validate({**report.model_dump(),"selected_round":3})

def test_held_out_lesson_write_not_allowed():
    t=load_pinned_registry()["T11"];g=ProviderGateway.offline(t);s=g.search(SearchRequest(task=t,query="vector search",round=0))
    d=g.model(RoleRequest(task=t,role="actor",round=0,evidence=s.records));c=g.model(RoleRequest(task=t,role="critic",round=0,evidence=s.records,draft=d))
    with pytest.raises(AdmissionError,match="held_out"):
        g.model(RoleRequest(task=t,role="lesson_extractor",round=0,evidence=s.records,draft=d,critique=c))

@pytest.mark.parametrize("unapproved", [
    "See https://unknown.example for this claim.",
    "A claim citing a made-up source [42].",
    "A claim <a href='javascript:bad'>raw link</a>.",
])
def test_model_inline_fake_reference_rejected(setup,unapproved):
    _,_,result,request,_=setup
    e=result.records[0]
    with pytest.raises(GroundingError):
        convert_output(request,{"title":"A valid title","claims":[{"text":unapproved,"citations":[{"evidence_id":e.evidence_id,"quote":e.excerpt}]}]})

def test_public_constructor_not_a_live_admission_shortcut(setup):
    task,*_=setup
    with pytest.raises(AdmissionError,match="factory"):
        ProviderGateway(task,None,None,None,None,None)
