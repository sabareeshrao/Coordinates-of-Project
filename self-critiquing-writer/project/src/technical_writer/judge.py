"""Independent post-run evaluation. Judge-only gateway; no writer-loop access."""
from __future__ import annotations
import hashlib
import json
from typing import Literal
from pydantic import Field, ValidationError, model_validator

from .budget import BudgetError, ModelSpec, ProviderFailure, RolePlan
from .contracts import Contract, Claim, Draft, Digest, Round, Seq, TaskId, RubricScores, UsageSummary, digest, checked_text
from .evidence import GroundingError, make_evidence, safe_draft_text
from .graph import GraphResult
from .judge_contracts import IndependentAssessment, JUDGE_PROTOCOL, RUBRIC_VERSION
from .judge_fixtures import IndependentOfflineJudge
from .prompts import RoleRequest
from .providers import AdmissionError, ProviderGateway, model_fingerprint
from .registry import ROOT, load_pinned_registry
from .settings import BudgetLimits, RunSettings

RUBRIC_SHA256=hashlib.sha256((ROOT/"rubric.md").read_bytes()).hexdigest()
CaseId = str
Status = Literal["ok","budget","failure","admission_rejected"]


class PublicCase(Contract):
    case_id: str = Field(pattern=r"^B-[a-f0-9]{64}$")
    draft_fingerprint: Digest
    rubric_version: Literal["day06-rubric-v1"] = RUBRIC_VERSION
    rubric_sha256: Digest = RUBRIC_SHA256
    # Canonical JSON of precisely the blind user message (not mutable dict).
    payload_json: str

    @model_validator(mode="after")
    def integrity(self):
        body=json.loads(self.payload_json)
        if set(body)!={"task","audience","must_cover","word_budget","evidence","draft"}:
            raise ValueError("unexpected blind case fields")
        if set(body["draft"])!={"title","claims"}:
            raise ValueError("unexpected blind draft fields")
        if any(set(e)!={"id","url","title","excerpt","provenance"} for e in body["evidence"]):
            raise ValueError("unexpected evidence metadata")
        if self.rubric_sha256!=RUBRIC_SHA256 or digest(body)!=self.draft_fingerprint:
            raise ValueError("blind case fingerprint or rubric mismatch")
        if self.payload_json!=json.dumps(body,ensure_ascii=False,sort_keys=True,separators=(",",":")):
            raise ValueError("blind payload not canonical")
        matches=[t for t in load_pinned_registry().values() if (t.task,t.audience,t.must_cover)==
                 (body["task"],body["audience"],tuple(body["must_cover"]))]
        if len(matches)!=1 or type(body["word_budget"]) is not int or not 100<=body["word_budget"]<=700:
            raise ValueError("blind task or word cap mismatch")
        task=matches[0]
        draft=Draft(task_id=task.id,round=0,title=body["draft"]["title"],claims=body["draft"]["claims"])
        if draft.word_count>body["word_budget"] or not safe_draft_text(draft.title):
            raise ValueError("invalid blind draft")
        known={}
        for e in body["evidence"]:
            value=make_evidence(task,"evaluation evidence",e["url"],e["title"],e["excerpt"],e["provenance"])
            if value.evidence_id!=e["id"] or e["id"] in known or (value.url,value.title,value.excerpt)!=(e["url"],e["title"],e["excerpt"]):
                raise ValueError("invalid blind evidence identity")
            known[e["id"]]=e["excerpt"]
        used={c.evidence_id for claim in draft.claims for c in claim.citations}
        if used!=set(known) or any(not safe_draft_text(claim.text) or not claim.citations or
            any(c.quote not in known[c.evidence_id] for c in claim.citations) for claim in draft.claims):
            raise ValueError("blind citation not grounded")
        return self

    @property
    def body(self):
        return json.loads(self.payload_json)


class CaseMapping(Contract):
    case_id: str
    task_id: TaskId
    task_fingerprint: Digest
    source_round: Round
    source_draft_fingerprint: Digest
    writer_run_id: Digest
    critic_scores: RubricScores | None
    writer_usage: UsageSummary
    writer_selected: bool
    writer_stop_reason: str


class PreparedCase(Contract):
    public: PublicCase
    mapping: CaseMapping
    request: RoleRequest
    seed: int = Field(ge=0,le=2**32-1)

    @model_validator(mode="after")
    def integrity(self):
        if (self.request.judge_protocol!="independent_v1" or self.request.role!="judge"
                or self.public.case_id!=self.mapping.case_id
                or self.public.payload_json!=self.request.messages()[1][1]):
            raise ValueError("prepared case mismatch")
        return self


class JudgeRating(Contract):
    case_id: str = Field(pattern=r"^B-[a-f0-9]{64}$")
    draft_fingerprint: Digest
    blinded_domain_fingerprint: Digest
    rubric_version: Literal["day06-rubric-v1"] = RUBRIC_VERSION
    rubric_sha256: Digest = RUBRIC_SHA256
    protocol: Literal["day06-independent-judge-v1"] = JUDGE_PROTOCOL
    model: str
    request_digest: Digest
    configuration_digest: Digest
    status: Status
    detail: str
    provenance: Literal["scripted_not_measured","provider_reported_not_human_verified"]
    assessment: IndependentAssessment | None

    @model_validator(mode="after")
    def integrity(self):
        if self.rubric_sha256!=RUBRIC_SHA256:
            raise ValueError("judge rating rubric mismatch")
        if (self.status=="ok")!=(self.assessment is not None):
            raise ValueError("successful judge needs assessment; failed judge cannot have scores")
        if self.assessment and self.assessment.draft_fingerprint!=self.blinded_domain_fingerprint:
            raise ValueError("judge rating fingerprint mismatch")
        return self


def judge_configuration_digest(spec):
    return digest({"spec":spec.model_dump(mode="json"),"protocol":JUDGE_PROTOCOL,
                   "rubric_sha256":RUBRIC_SHA256,"temperature":0,"strict":True,"store":False})


class JudgeRecord(Contract):
    rating: JudgeRating
    usage: UsageSummary | None
    model_spec: ModelSpec

    @model_validator(mode="after")
    def integrity(self):
        if self.model_spec.role!="judge" or self.model_spec.model!=self.rating.model or judge_configuration_digest(self.model_spec)!=self.rating.configuration_digest:
            raise ValueError("not independent judge model")
        if self.rating.status=="ok" and self.usage is None:
            raise ValueError("scored result missing usage")
        if self.usage:
            if any(e.operation!="model" or e.role!="judge" or e.request_digest!=self.rating.request_digest
                   for e in self.usage.entries):
                raise ValueError("judge ledger contains unrelated operations")
            if (self.usage.mode=="offline")!=(self.rating.provenance=="scripted_not_measured"):
                raise ValueError("judge usage provenance mismatch")
        return self


def prepare_case(writer:ProviderGateway,result:GraphResult,round_number:int,*,seed:int=20261217):
    if getattr(writer,"_writer_result",None) != result:
        raise AdmissionError("judge_requires_exact_completed_writer_result")
    if type(round_number) is not int or not 0<=round_number<len(result.report.drafts):
        raise ValueError("unknown draft round")
    if result.report.task_id!=writer.task.id or result.report.task_fingerprint!=writer.task.fingerprint():
        raise AdmissionError("judge_task_mismatch")
    original=result.report.drafts[round_number]
    # Only evidence actually retrieved by this round and cited by this draft.
    cited={c.evidence_id for claim in original.claims for c in claim.citations}
    available={eid for event in result.searches if event.round<=round_number for eid in event.evidence_ids}
    if not cited<=available: raise GroundingError("draft_cites_evidence_not_available_in_round")
    records=tuple(sorted((e for e in result.evidence if e.evidence_id in cited),key=lambda e:e.evidence_id))
    # Remove actual revision index before building the model request.
    blinded=original.model_copy(update={"round":0})
    request=RoleRequest(task=writer.task,role="judge",round=0,evidence=records,draft=blinded,
        max_words=writer.settings.budget.max_draft_words,max_queries=0,judge_protocol="independent_v1")
    payload=request.messages()[1][1]
    fingerprint=digest(json.loads(payload))
    runid=digest({"task":writer.task.fingerprint(),"drafts":[d.fingerprint for d in result.report.drafts],
        "mode":result.report.mode,"lessons":[l.id for l in result.injected_lessons],
        "requests":[e.request_digest for e in result.report.usage.entries]})
    caseid="B-"+digest({"seed":seed,"original":original.fingerprint,"writer":runid,"blind":fingerprint})
    critique=next((c for c in result.report.critiques if c.round==round_number),None)
    public=PublicCase(case_id=caseid,draft_fingerprint=fingerprint,payload_json=payload)
    mapping=CaseMapping(case_id=caseid,task_id=writer.task.id,task_fingerprint=writer.task.fingerprint(),
        source_round=round_number,source_draft_fingerprint=original.fingerprint,writer_run_id=runid,
        critic_scores=critique.scores if critique else None,writer_usage=result.report.usage,
        writer_selected=result.report.selected_round==round_number,writer_stop_reason=result.report.stop_reason)
    return PreparedCase(public=public,mapping=mapping,request=request,seed=seed)


def blinded_order(cases,*,seed:int=20261217):
    ids=[c.public.case_id for c in cases]
    if len(ids)!=len(set(ids)): raise ValueError("duplicate blind case identifiers")
    return tuple(sorted(cases,key=lambda c:digest({"seed":seed,"case":c.public.case_id})))


def default_judge_spec():
    return ModelSpec(role="judge",model="scripted-independent-judge-v1",max_input_tokens=24000,max_output_tokens=3000)


def _judge_gateway(writer,result,case,settings,roles,pricing,approval,environment,spec):
    if prepare_case(writer,result,case.mapping.source_round,seed=case.seed)!=case:
        raise AdmissionError("modified_blind_case")
    if settings.mode!=writer.settings.mode:
        raise AdmissionError("judge_writer_provenance_mode_mismatch")
    if settings.mode=="offline":
        if not spec.model.startswith("scripted-"):
            raise AdmissionError("offline_judge_requires_scripted_model")
        gateway=ProviderGateway.offline(writer.task,settings)
        gateway.roles=RolePlan(specs=tuple(spec if s.role=="judge" else s for s in gateway.roles.specs))
        gateway._models=IndependentOfflineJudge()
    else:
        if roles is None or pricing is None or approval is None or environment is None:
            raise AdmissionError("live_judge_requires_separate_exact_approval")
        if spec.model==writer.roles.for_role("critic").model:
            raise AdmissionError("live_judge_model_must_differ_from_critic")
        gateway=ProviderGateway.live(writer.task,settings,roles,pricing,approval,environment)
    # Only the selected cited, previously validated evidence is copied. The
    # independent gateway is never exposed to the writer state or memory.
    for record in case.request.evidence:
        gateway._evidence_registry.add(record)
    gateway._judge_only_digest=model_fingerprint(case.request,spec)
    return gateway


def evaluate_case(writer:ProviderGateway,result:GraphResult,case:PreparedCase,*,
                  settings:RunSettings|None=None,judge_spec:ModelSpec|None=None,
                  roles:RolePlan|None=None,pricing=None,approval=None,environment=None):
    """Each evaluation gets a fresh independent ledger and one fixed blind request.

    Live evaluation requires its own reviewed request approval, separate from writer.
    Failure states never carry invented scores. Writer result and memory are immutable.
    """
    settings=settings or RunSettings(budget=BudgetLimits(max_draft_words=writer.settings.budget.max_draft_words))
    spec=roles.for_role("judge") if settings.mode=="live" and roles is not None else judge_spec or default_judge_spec()
    if spec.role!="judge":raise ValueError("judge spec must have judge role")
    fingerprint=model_fingerprint(case.request,spec)
    gateway=None
    status="ok";detail="validated";assessment=None
    try:
        gateway=_judge_gateway(writer,result,case,settings,roles,pricing,approval,environment,spec)
        assessment=gateway.model(case.request)
        if not isinstance(assessment,IndependentAssessment):
            raise GroundingError("wrong_assessment_type")
    except BudgetError:
        status="budget";detail="budget_or_deadline_guard"
    except AdmissionError:
        status="admission_rejected";detail="exact_evaluation_admission_rejected"
    except ProviderFailure as exc:
        status="failure";detail=exc.code
    except (GroundingError,ValidationError):
        status="failure";detail="grounding_or_contract_rejected"
    if status!="ok":assessment=None
    rating=JudgeRating(case_id=case.public.case_id,draft_fingerprint=case.public.draft_fingerprint,
        blinded_domain_fingerprint=case.request.draft.fingerprint,model=spec.model,request_digest=fingerprint,configuration_digest=judge_configuration_digest(spec),
        status=status,detail=detail,assessment=assessment,
        provenance="scripted_not_measured" if settings.mode=="offline" else "provider_reported_not_human_verified")
    return JudgeRecord(rating=rating,usage=gateway.ledger.summary() if gateway else None,model_spec=spec)
