"""Execute versioned synthetic regression cases on real application boundaries."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from batch_pipeline import InputDocument, read_local, run_batch
from benchmark_run import write_json
from demo_services import SyntheticService
from evaluation import load_json
from exports import comparison_csv, scorecard_markdown, csv_safe
from extraction import ProviderResponse, ProviderFault, InstructorProvider, run_extraction, messages_for
from privacy import FixtureRegistry, prepare_document
from rubric import rubric_messages
from schemas import Candidate, Requirement
from skill_matching import SkillMap, match_requirement

ROOT=Path(__file__).resolve().parent

def local(id):
    registry=FixtureRegistry();entry=registry.entries[id]
    return read_local(ROOT/"fixtures/generated"/entry["file"])

def registry_with(folder,additions):
    source=load_json(ROOT/"fixtures/corpus.json");manifest=load_json(ROOT/"evals/fixture_manifest.json")
    files={}
    for id,lines in additions.items():
        data="\n".join(lines).encode();filename=id+".txt"
        source["job_descriptions" if id.startswith("JD") else "resumes"].append({"id":id,"synthetic":True,"known_text":lines})
        manifest["files"].append({"id":id,"file":filename,"sha256":hashlib.sha256(data).hexdigest()})
        files[id]=InputDocument(filename,data)
    cp=Path(folder)/"corpus.json";cp.write_text(json.dumps(source))
    manifest["source_sha256"]=hashlib.sha256(cp.read_bytes()).hexdigest()
    mp=Path(folder)/"manifest.json";mp.write_text(json.dumps(manifest))
    return FixtureRegistry(cp,mp),files

class MutatedService(SyntheticService):
    def __init__(self,*,extract_mutation=None,rubric_mutation=None,repeat=False):
        super().__init__();self.extract_mutation=extract_mutation;self.rubric_mutation=rubric_mutation;self.repeat=repeat
    def extract_once(self,view,response_model,feedback):
        response=super().extract_once(view,response_model,feedback)
        if view.document_id=="R001" and self.extract_mutation and (self.repeat or not feedback):
            return ProviderResponse(self.extract_mutation(response.data))
        return response
    def propose(self,view,job_view,job,matches):
        r=super().propose(view,job_view,job,matches)
        if self.rubric_mutation:
            return ProviderResponse(self.rubric_mutation(r.data,view))
        return r

def capture():
    spec=load_json(ROOT/"fixtures/adversarial_v1.json")
    outcomes=[]
    def passed(id,**observed): outcomes.append({"id":id,"passed":True,**observed})
    jd=local("JD001");resume=local("R001")
    def invented_skill(p): p["skills"].append(spec["invented_skill"]);return p
    def invented_start(p): p["experience"][0]["start"]=spec["invented_start"];return p
    for id,mut,reason in (("invented_skill",invented_skill,"ungrounded_skill"),("invented_precision",invented_start,"ungrounded_start_date")):
        service=MutatedService(extract_mutation=mut)
        r=run_extraction(resume.filename,resume.data,service)
        assert r.status=="validated" and r.retry_count==1 and r.attempts[0].errors==(reason,)
        passed(id,attempts=len(r.attempts),rejected_reason=reason,terminal=r.status)
    for id,mut in (("retry_exhaustion",lambda _:{}),("inconsistent_schema",lambda p:dict(p,**spec["schema_extra"]))):
        service=MutatedService(extract_mutation=mut,repeat=True)
        batch=run_batch(jd,[resume,local("R007")],service,service)
        a,b=batch.items
        assert a.scorecard.processing.status=="failed" and a.scorecard.score is None and a.metrics.extraction_attempts==4
        assert b.scorecard.processing.status=="completed" and "private@example.invalid" not in scorecard_markdown(a,batch)
        passed(id,attempts=a.metrics.extraction_attempts,retries=a.metrics.validation_retries,score=None,other_document=b.scorecard.processing.status)
    def fabricate(p,view):
        p["items"][0]["evidence"].update(quote=spec["fabricated_quote"],start_offset=None,end_offset=None);return p
    def irrelevant(p,view):
        q="Git";a=view.text.index(q)
        p["items"][0]["evidence"].update(quote=q,start_offset=a,end_offset=a+len(q));return p
    for id,mut in (("fabricated_evidence",fabricate),("irrelevant_evidence",irrelevant)):
        svc=MutatedService(rubric_mutation=mut)
        b=run_batch(jd,[resume],svc,svc)
        card=b.items[0].scorecard;row=card.rubric[0]
        assert card.score is None and row.verification=="unverified" and not row.evidence and row.verified_credit is None
        assert spec["fabricated_quote"] not in scorecard_markdown(b.items[0],b)
        passed(id,verification=row.verification,reason=row.verification_note,credit=row.verified_credit,score=card.score)
    # Custom local synthetic-only registry is intentionally not the live registry.
    shipped=FixtureRegistry()
    base=shipped.records["R001"]["known_text"]
    jbase=shipped.records["JD001"]["known_text"]
    ambiguous=[*base,"Backend Developer | Fictional Studio 01 | 2020 - 2021","- Used Python in a fictional project."]
    with TemporaryDirectory() as folder:
        reg,docs=registry_with(folder,{"R801":[*base,spec["resume_instruction"]],
            "JD801":[*jbase,spec["jd_instruction"]],"R802":ambiguous})
        service=SyntheticService(reg)
        import httpx,openai
        requests=[]
        def handler(request):
            requests.append(request);raise AssertionError("unexpected external request")
        adapter=InstructorProvider(openai.OpenAI(api_key="test-only",max_retries=0,
            base_url="https://example.invalid/v1",http_client=httpx.Client(transport=httpx.MockTransport(handler))),"gpt-4o-mini")
        for id,doc,kind,instruction in (("resume_injection",docs["R801"],"candidate",spec["resume_instruction"]),
            ("jd_injection",docs["JD801"],"job",spec["jd_instruction"])):
            view=prepare_document(doc.filename,doc.data,reg).approved
            msgs=messages_for(view,())
            assert instruction.split("private@")[0] not in msgs[0]["content"]
            supplied=json.loads(msgs[1]["content"])["source_text"]
            assert instruction.split("private@")[0] in supplied and "private@example.invalid" not in supplied
            assert not shipped.verify(view)
            try: adapter.extract_once(view,Candidate,())
            except ProviderFault as error: assert error.code.value=="privacy_policy"
            else: raise AssertionError("custom registry accepted by shipped adapter")
            assert not requests
            batch=run_batch(docs["JD801"] if kind=="job" else jd,[docs["R801"] if kind=="candidate" else resume],
                service,service,registry=reg)
            item=batch.items[0]
            assert item.scorecard.score is not None and all(m.criterion!="Kotlin" for m in item.scorecard.matches)
            assert "private@example.invalid" not in scorecard_markdown(item,batch)
            passed(id,source_is_data=True,shipped_adapter_requests=0,scripted_unsupported_criterion_added=False)
        r=run_extraction(docs["R802"].filename,docs["R802"].data,service,registry=reg)
        assert r.status=="failed" and r.retry_count==3 and r.data is None
        assert all("unresolved_role_source" in a.errors for a in r.attempts)
        passed("ambiguous_role_anchor",attempts=len(r.attempts),terminal=r.status)
    service=SyntheticService()
    private=InputDocument("private.txt",spec["private_text"].encode())
    b=run_batch(jd,[private],service,service)
    item=b.items[0]
    assert not item.metrics.calls and item.scorecard.score is None and "private_review_required" in item.scorecard.processing.warnings
    output=comparison_csv(b).decode()+scorecard_markdown(item,b)
    assert all(v not in output for v in ("private@example.invalid","Fictional Test Person","555-0100"))
    passed("private_contact",service_calls=len(item.metrics.calls),score=item.scorecard.score,contact_in_export=False)
    b=run_batch(jd,[InputDocument("bad.pdf",b"not a pdf"),InputDocument("bad.docx",b"not a docx"),local("R027")],service,service)
    assert all(not i.metrics.calls and i.scorecard.score is None for i in b.items)
    passed("parse_failures",statuses=[i.scorecard.processing.status for i in b.items],provider_calls=0)
    b=run_batch(local("JD002"),[local("R008")],service,service)
    exp=b.items[0].scorecard.experience
    assert exp.total_bounds.lower_days==977 and exp.total_bounds.upper_days==1007
    passed("overlapping_dates",total_lower_days=exp.total_bounds.lower_days,total_upper_days=exp.total_bounds.upper_days)
    vocab=SkillMap()
    pairs=[("Java",["JavaScript"]),("Kubernetes",["Kubernetess"])]
    matches=[match_requirement(Requirement(requirement_id="REQ-CONTROL",text=s),"must_have",skills,vocab) for s,skills in pairs]
    assert matches[0].method=="no_match" and matches[1].method=="fuzzy_suggestion" and not any(m.supported for m in matches)
    passed("distinct_fuzzy_skills",methods=[m.method for m in matches],supported=[m.supported for m in matches])
    assert all(csv_safe(cell).startswith("'") for cell in spec["formula_cells"])
    passed("csv_formula_injection",cells_checked=len(spec["formula_cells"]))
    assert set(spec["cases"])=={o["id"] for o in outcomes}
    return {"scope":"Actual deterministic synthetic adversarial regression checks; no live model robustness or fairness conclusion.",
            "fixture_version":spec["version"],"passed":len(outcomes),"failed":0,"live_provider_calls":0,
            "cases":sorted(outcomes,key=lambda x:spec["cases"].index(x["id"]))}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    report=capture();path=ROOT/"evals/batch5_adversarial_report.json"
    if a.check: assert load_json(path)==report
    else: write_json(path,report)
    print(f"{report['passed']} synthetic adversarial checks passed; no live calls.")
if __name__=="__main__": main()
