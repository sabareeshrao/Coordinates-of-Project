"""Human-attested calibration and transparent paired-score arithmetic.

No synthetic labels are interpreted as human labels; partial or scripted
comparisons are Pending for genuine calibration.
"""
from __future__ import annotations

import json
import math
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator, model_validator
from .contracts import Contract, Digest, RubricScores, Seq, checked_text
from .judge import PublicCase, JudgeRating, RUBRIC_SHA256, RUBRIC_VERSION
from .judge_contracts import CriterionNote, validate_notes
from .registry import load_pinned_registry
from .rubric import CRITERIA
from .contracts import Draft
from .evidence import GroundingError


class CalibrationWorksheet(Contract):
    schema_version: Literal[1] = 1
    selection_method: Literal["held_out_alternating_rounds_seeded_blind_order_v1"] = "held_out_alternating_rounds_seeded_blind_order_v1"
    seed: int = Field(ge=0,le=2**32-1)
    rubric_version: Literal["day06-rubric-v1"] = RUBRIC_VERSION
    rubric_sha256: Digest = RUBRIC_SHA256
    cases: Seq[PublicCase] = Field(min_length=10,max_length=10)

    @model_validator(mode="after")
    def integrity(self):
        if self.rubric_sha256!=RUBRIC_SHA256 or len({c.case_id for c in self.cases})!=10 or len({c.draft_fingerprint for c in self.cases})!=10:
            raise ValueError("worksheet requires ten distinct pinned rubric drafts")
        expected={t.task for t in load_pinned_registry().values() if t.split=="held_out"}
        if {case.body["task"] for case in self.cases}!=expected:
            raise ValueError("worksheet must cover all ten held-out topics once")
        return self


class HumanLabel(Contract):
    case_id: str = Field(pattern=r"^B-[a-f0-9]{64}$")
    draft_fingerprint: Digest
    rubric_version: Literal["day06-rubric-v1"] = RUBRIC_VERSION
    rubric_sha256: Digest = RUBRIC_SHA256
    provenance: Literal["human_attested"]
    reviewer_id: str = Field(pattern=r"^R-[A-Z0-9]{6,16}$")
    timestamp: str
    independent_review: Literal[True]
    scores: RubricScores
    notes: Seq[CriterionNote] = Field(min_length=5,max_length=5)

    @field_validator("independent_review",mode="before")
    @classmethod
    def explicit_true(cls,value):
        if value is not True:raise ValueError("explicit independent review attestation required")
        return value

    @model_validator(mode="after")
    def integrity(self):
        if self.rubric_sha256!=RUBRIC_SHA256 or tuple(n.criterion for n in self.notes)!=CRITERIA:
            raise ValueError("review rubric or criterion inventory mismatch")
        checked_text(self.timestamp,40)
        dt=datetime.fromisoformat(self.timestamp.replace("Z","+00:00"))
        if dt.tzinfo is None or dt.utcoffset() is None:
            raise ValueError("human review timestamp must include timezone")
        return self


class HumanLabelSet(Contract):
    schema_version: Literal[1] = 1
    labels: Seq[HumanLabel] = Field(max_length=10)

    @model_validator(mode="after")
    def integrity(self):
        if len({l.case_id for l in self.labels})!=len(self.labels):
            raise ValueError("duplicate human case")
        return self


def blank_labels(worksheet):
    """Ten blank rows for a human, not fabricated labels."""
    return {"schema_version":1,"labels":[{"case_id":c.case_id,"draft_fingerprint":c.draft_fingerprint,
        "rubric_version":RUBRIC_VERSION,"rubric_sha256":RUBRIC_SHA256,"provenance":"human_attested",
        "reviewer_id":None,"timestamp":None,"independent_review":False,
        "scores":dict.fromkeys(CRITERIA,None),"notes":[{"criterion":criterion,"rationale":"",
            "quote":"","missing_requirement":"","evidence_ids":[],"evidence_status":None} for criterion in CRITERIA]}
        for c in worksheet.cases]}


def read_human_labels(path,worksheet):
    """Ignore only exact untouched template rows. Partial/altered entries fail."""
    path=Path(path)
    if path.stat().st_size>1_000_000:raise ValueError("human label file too large")
    def unique_pairs(pairs):
        data={}
        for key,value in pairs:
            if key in data:raise ValueError("duplicate JSON key")
            data[key]=value
        return data
    raw=json.loads(path.read_bytes(),object_pairs_hook=unique_pairs)
    if not isinstance(raw,dict) or set(raw)!={"schema_version","labels"} or raw["schema_version"]!=1 or not isinstance(raw["labels"],list):
        raise ValueError("invalid human label envelope")
    templates={r["case_id"]:r for r in blank_labels(worksheet)["labels"]}
    seen=set();filled=[]
    for row in raw["labels"]:
        if not isinstance(row,dict) or row.get("case_id") not in templates or row["case_id"] in seen:
            raise ValueError("unknown or duplicate human label case")
        seen.add(row["case_id"])
        if row==templates[row["case_id"]]:continue
        filled.append(HumanLabel.model_validate(row))
    labels=HumanLabelSet(labels=tuple(filled))
    validate_labels(worksheet,labels)
    return labels


def _public_context(case):
    body=case.body
    task=next((t for t in load_pinned_registry().values() if
               (t.task,t.audience,t.must_cover)==(body["task"],body["audience"],tuple(body["must_cover"]))),None)
    if task is None:raise ValueError("unknown public case task")
    draft=Draft(task_id=task.id,round=0,title=body["draft"]["title"],claims=body["draft"]["claims"])
    return draft,task


def validate_labels(worksheet,labels):
    cases={c.case_id:c for c in worksheet.cases}
    for label in labels.labels:
        case=cases.get(label.case_id)
        if case is None or label.draft_fingerprint!=case.draft_fingerprint:
            raise ValueError("human annotation draft identity mismatch")
        draft,task=_public_context(case)
        validate_notes(label.notes,body=draft.body,requirements=task.must_cover,
            evidence_ids={c.evidence_id for claim in draft.claims for c in claim.citations})


def validate_rating(case,rating):
    if rating.case_id!=case.case_id or rating.draft_fingerprint!=case.draft_fingerprint:
        raise ValueError("judge annotation case identity mismatch")
    draft,task=_public_context(case)
    if rating.blinded_domain_fingerprint!=draft.fingerprint:
        raise ValueError("judge annotation domain fingerprint mismatch")
    if rating.assessment:
        validate_notes(rating.assessment.notes,body=draft.body,requirements=task.must_cover,
            evidence_ids={c.evidence_id for claim in draft.claims for c in claim.citations})


class AgreementMetrics(Contract):
    pairs: int = Field(ge=1)
    criterion_denominator: int = Field(ge=5)
    criterion_mae: float
    criterion_mae_by_name: dict[str,float]
    exact_count: int
    exact_rate: float
    within_one_count: int
    within_one_rate: float
    overall_mae: float
    spearman_rho: float | None
    rank_note: str


def _ranks(values):
    """Average ranks for ties, one-indexed, deterministic."""
    order=sorted(range(len(values)),key=lambda i:values[i])
    result=[0.0]*len(values)
    i=0
    while i<len(order):
        j=i+1
        while j<len(order) and values[order[j]]==values[order[i]]:j+=1
        rank=(i+1+j)/2
        for idx in order[i:j]:result[idx]=rank
        i=j
    return result


def _spearman(a,b):
    if len(a)<3 or len(set(a))<2 or len(set(b))<2:
        return None,"Requires at least three pairs and nonconstant scores on both sides."
    x,y=_ranks(a),_ranks(b)
    mx,my=sum(x)/len(x),sum(y)/len(y)
    dx=[v-mx for v in x];dy=[v-my for v in y]
    denominator=math.sqrt(sum(v*v for v in dx)*sum(v*v for v in dy))
    if not denominator:return None,"Rank variance is zero."
    value=sum(u*v for u,v in zip(dx,dy,strict=True))/denominator
    return round(max(-1.0,min(1.0,value)),8),"Descriptive Spearman with average ties; small samples are uncertain."


def agreement(pairs):
    """Pure arithmetic given validated score pairs. Never declares human provenance."""
    pairs=tuple((RubricScores.model_validate(a),RubricScores.model_validate(b)) for a,b in pairs)
    if not pairs:return None
    n=len(pairs);diffs={criterion:[] for criterion in CRITERIA}
    for left,right in pairs:
        left=RubricScores.model_validate(left);right=RubricScores.model_validate(right)
        for k in CRITERIA:diffs[k].append(abs(getattr(left,k)-getattr(right,k)))
    delta=[v for values in diffs.values() for v in values]
    exact=sum(v==0 for v in delta);within=sum(v<=1 for v in delta)
    a=[left.overall for left,right in pairs];b=[right.overall for left,right in pairs]
    rho,note=_spearman(a,b)
    return AgreementMetrics(pairs=n,criterion_denominator=5*n,criterion_mae=round(sum(delta)/(5*n),8),
        criterion_mae_by_name={k:round(sum(v)/n,8) for k,v in diffs.items()},
        exact_count=exact,exact_rate=round(exact/(5*n),8),within_one_count=within,
        within_one_rate=round(within/(5*n),8),
        overall_mae=round(float(sum(abs(x-y) for x,y in zip(a,b,strict=True))/n),8),
        spearman_rho=rho,rank_note=note)


class CalibrationReport(Contract):
    status: Literal["Pending","Complete"]
    human_labels: int
    available_judge_scores: int
    paired_available: int
    genuine_live_pairs: int
    reason: str
    metrics: AgreementMetrics | None


def calibrate(worksheet:CalibrationWorksheet,labels:HumanLabelSet,ratings:tuple[JudgeRating,...]):
    worksheet=CalibrationWorksheet.model_validate(worksheet)
    labels=HumanLabelSet.model_validate(labels)
    validate_labels(worksheet,labels)
    cases={c.case_id:c for c in worksheet.cases}
    mapping={}
    for r in ratings:
        if r.case_id not in cases or r.case_id in mapping:
            raise ValueError("unknown or duplicate judge rating")
        validate_rating(cases[r.case_id],r)
        mapping[r.case_id]=r
    scored={cid:r for cid,r in mapping.items() if r.status=="ok"}
    pairs=[(l,scored[l.case_id]) for l in labels.labels if l.case_id in scored]
    genuine=[(l.scores,r.assessment.scores) for l,r in pairs if r.provenance=="provider_reported_not_human_verified"]
    # Require one frozen model/protocol across the ten live ratings, not a tuned mix.
    configurations={(r.model,r.configuration_digest) for l,r in pairs}
    complete=len(genuine)==10 and len(configurations)==1
    reason=("Ten attested human labels and ten independently provider-reported scores."
            if complete else "Pending: ten independently attested human labels and a single live judge configuration are required; scripted scores are not human calibration.")
    return CalibrationReport(status="Complete" if complete else "Pending",human_labels=len(labels.labels),
        available_judge_scores=len(scored),paired_available=len(pairs),genuine_live_pairs=len(genuine),
        reason=reason,metrics=agreement(genuine) if complete else None)


def render_worksheet(worksheet):
    lines=["# Blinded human calibration worksheet — technical writing rubric v1","",
        "Score each of the ten drafts independently before viewing judge results or the private mapping. "
        "Read the shared rubric.md. Enter five integer scores (1–10), a reason and a verbatim draft "
        "quote or exact missing requirement per criterion. Reference only the supplied evidence IDs. "
        "Treat scripted excerpts as candidate fixtures, not fetched documentation. Do not infer the round,"
        " author or memory condition. Fill the JSON label template with pseudonymous reviewer ID, "
        "timezone-aware review timestamp, and independent-review attestation. Do not add personal data.","",
        f"Rubric SHA-256: `{worksheet.rubric_sha256}`",""]
    for i,c in enumerate(worksheet.cases,1):
        b=c.body
        lines += [f"## Draft {i}",f"Case: `{c.case_id}`","",f"Fingerprint: `{c.draft_fingerprint}`","",
                  f"**Task:** {b['task']}","",f"**Audience:** {b['audience']}","",f"**Word budget:** {b['word_budget']}","",
                  "**Must cover:**",*[f"- {r}" for r in b["must_cover"]],"",f"### {b['draft']['title']}",""]
        for claim in b["draft"]["claims"]:
            lines += [claim["text"],*[f"- Citation `{cite['evidence_id']}`: “{cite['quote']}”" for cite in claim["citations"]],""]
        lines += ["**Candidate evidence:**",*[f"- `{e['id']}` · {e['title']} · {e['provenance']} · {e['url']}\n  - {e['excerpt']}" for e in b["evidence"]],
                  "","| Criterion | Score 1–10 | Rationale, quote or omitted requirement, evidence IDs/status |",
                  "|---|---|---|",*[f"| {k} | | |" for k in CRITERIA],"","---",""]
    return "\n".join(lines).rstrip()+"\n"
