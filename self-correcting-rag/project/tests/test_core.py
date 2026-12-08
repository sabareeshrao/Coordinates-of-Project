"""Credential-free tests for real graph routing, correction caps and privacy boundaries."""
from pathlib import Path
from types import SimpleNamespace
import pytest
from config import Config
from schemas import RouteQuery, GradeBatch, GradeDoc, RewriteQuery, Draft, Claim, GradeHallucination, GradeAnswer, REFUSAL
from privacy import approved_query
from models import Models
from run import execute
from citations import render
from evaluation import grader_metrics, read_questions, summarize
from reportlab.pdfgen import canvas
from ingest import load_chunks


def evidence(n=3,source="document"):
    return [{"id":i+1,"source":source,"file":"sample.pdf","page":1,"snippet":"A fact about AI risks.","url":None,"score":1.0} for i in range(n)]


class FakeModels:
    def __init__(self, route="vectorstore", grounded=True, useful=True, malformed=False, weak=0):
        self.route,self.grounded,self.useful,self.malformed,self.weak=route,grounded,useful,malformed,weak
        self.calls=0
        self.web_calls=0
        self.grade_calls=0
        self.rewrites=0

    def structured(self,schema,instruction,payload):
        self.calls+=1
        if schema is RouteQuery:
            return None if self.malformed else RouteQuery(datasource=self.route)
        if schema is GradeBatch:
            self.grade_calls+=1
            return GradeBatch(grades=[GradeDoc(id=e["id"],relevant=self.grade_calls>self.weak) for e in payload["evidence"]])
        if schema is RewriteQuery:
            self.rewrites+=1
            return RewriteQuery(query="AI risk management "+str(self.rewrites))
        if schema is Draft:
            return Draft(refused=False,claims=[Claim(text="AI risk management.",evidence_ids=[1])])
        if schema is GradeHallucination:
            return GradeHallucination(grounded=self.grounded,unsupported_claims=[] if self.grounded else ["unsupported"])
        if schema is GradeAnswer:
            return GradeAnswer(useful=self.useful,reason="test")
        raise AssertionError(schema)

    def metrics(self):
        return {"model_calls":self.calls,"web_calls":self.web_calls,"api_cost_usd":0}


def ask(fake, cfg=None, web=None, consent=False):
    return execute("What is AI risk?",cfg or Config(),models=fake,retrieval=lambda q:evidence(),web=web,consent=consent)


def test_success_and_trace():
    r=ask(FakeModels())
    assert not r.refused and "[sample.pdf p.1]" in r.answer
    assert r.path==["route:vectorstore","retrieve:3","grade:3/3","generate","grounded:yes","useful:yes"]


def test_corrective_retrieval():
    r=ask(FakeModels(weak=1))
    assert not r.refused and r.metrics["retrieval_rewrites"]==1
    assert "rewrite:retrieval" in r.path


def test_weak_retrieval_refusal():
    r=ask(FakeModels(weak=99))
    assert r.refused and r.metrics["retrieval_rewrites"]==1


def test_grounding_cap():
    r=ask(FakeModels(grounded=False))
    assert r.refused and r.answer==REFUSAL and not r.citations
    assert r.metrics["regenerations"]==2


def test_usefulness_cap():
    r=ask(FakeModels(useful=False))
    assert r.refused and r.metrics["answer_rewrites"]==1


def test_route_fallback_and_direct_guard():
    assert not ask(FakeModels(malformed=True)).refused
    assert ask(FakeModels(route="direct")).path[0]=="route:vectorstore"
    r=execute("hello",Config(),models=FakeModels(route="direct"),retrieval=lambda q:evidence())
    assert not r.refused and r.reason=="non-factual direct response"


def test_web_permission_and_fallback():
    def forbidden(*args):
        raise AssertionError("web must not run")
    assert ask(FakeModels(route="web"),web=forbidden).path[0]=="route:vectorstore"
    r=ask(FakeModels(weak=2),Config(allow_web=True),web=lambda q,c:evidence(source="web"),consent=True)
    assert not r.refused and r.metrics["web_searches"]==1


def test_privacy_policy():
    with pytest.raises(ValueError):
        Config(ollama_url="https://remote.example")
    with pytest.raises(ValueError):
        Config(local_model="cloud-model")
    with pytest.raises(PermissionError):
        approved_query(Config(),"public question",True)
    with pytest.raises(PermissionError):
        approved_query(Config(allow_web=True),"email person@example.com",True)
    assert approved_query(Config(allow_web=True),"public question",True)=="public question"


def test_bad_citation():
    d=Draft(refused=False,claims=[Claim(text="Invented",evidence_ids=[99])])
    assert render(d,evidence())==(REFUSAL,[])


def test_model_budget_and_parse_retry():
    class Invalid:
        def with_structured_output(self,*args,**kwargs):
            return self
        def invoke(self,*args):
            return {"parsed":None,"raw":None}
    from models import BudgetExceeded
    m=Models(Config(),llm=Invalid())
    assert m.structured(RouteQuery,"route",{}) is None and m.calls==2
    m.calls=30
    with pytest.raises(BudgetExceeded):
        m.structured(RouteQuery,"route",{})


def test_ingestion(tmp_path):
    path=tmp_path/"sample.pdf"
    c=canvas.Canvas(str(path))
    for i in range(4):
        c.drawString(30,800,"Common header")
        c.drawString(30,700,f"Unique page content {i} about risk management.")
        c.drawString(30,30,"Common footer")
        c.showPage()
    c.save()
    chunks,skipped=load_chunks(Config(data=tmp_path))
    assert {d.metadata["page"] for d in chunks}=={1,2,3,4}
    assert all("Common header" not in d.page_content for d in chunks)
    assert not skipped


def test_evaluation():
    assert len(read_questions())==30
    rows=[{"human_relevant":True,"predicted":True},{"human_relevant":True,"predicted":False},{"human_relevant":False,"predicted":True}]
    assert grader_metrics(rows)["precision"]==.5
    assert grader_metrics(rows)["recall"]==.5
    assert summarize([])[0]["accuracy"] is None


def test_invalid_grade_ids_fail_closed():
    class BadGrades(FakeModels):
        def structured(self,schema,instruction,payload):
            if schema is GradeBatch:
                return GradeBatch(grades=[GradeDoc(id=1,relevant=True)]*3)
            return super().structured(schema,instruction,payload)
    assert ask(BadGrades()).refused


def test_unchanged_query_ends():
    class SameQuery(FakeModels):
        def structured(self,schema,instruction,payload):
            if schema is RewriteQuery:
                return RewriteQuery(query=payload["query"])
            return super().structured(schema,instruction,payload)
    r=ask(SameQuery(weak=99))
    assert r.refused and "rewrite:unchanged" in r.path


def test_web_consent_required_even_when_enabled():
    def forbidden(*args):
        raise AssertionError("No consent")
    assert ask(FakeModels(route="web"),Config(allow_web=True),web=forbidden).path[0]=="route:vectorstore"


def test_runtime_failure_not_scored_as_correct_refusal():
    def unavailable(query):
        raise OSError("provider unavailable")
    result=execute("What is AI risk?",Config(),models=FakeModels(),retrieval=unavailable)
    assert result.refused and result.metrics["execution_error"]=="OSError"
    rows=[{"system":"local","type":"unanswerable","correct":True,**result.model_dump()}]
    summary=summarize(rows)[1]
    assert summary["successful"]==0 and summary["failed"]==1
    assert summary["correct_refusals"] is None


def test_failed_structured_output_not_scored_as_refusal():
    class Invalid:
        def with_structured_output(self,*args,**kwargs):
            return self
        def invoke(self,*args):
            return {"parsed":None,"raw":None}
    model=Models(Config(),llm=Invalid())
    result=execute("What is AI risk?",Config(),models=model,retrieval=lambda q:evidence())
    assert result.refused and result.metrics["execution_error"]=="UnresolvedStructuredOutput"
    assert result.metrics["failed_structured_calls"]>=1


def test_grader_evaluation_uses_full_batch(monkeypatch):
    import evaluation
    seen=[]
    class BatchModel(FakeModels):
        def __init__(self,config):
            super().__init__()
        def structured(self,schema,instruction,payload):
            seen.append(len(payload["evidence"]))
            return super().structured(schema,instruction,payload)
    monkeypatch.setattr(evaluation,"Models",BatchModel)
    batch=evidence()
    pairs=[{"question":"AI risk?","evidence":e,"batch":batch,"human_relevant":True} for e in batch[:2]]
    rows=evaluation.evaluate_pairs(Config(),pairs)
    assert seen==[3] and all(r["predicted"] for r in rows)
    assert grader_metrics(rows)["ungraded"]==0
