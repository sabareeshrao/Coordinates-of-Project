"""Independent judge v1: score and rationale with verifiable local anchors."""
from __future__ import annotations
from typing import Literal
from pydantic import Field, model_validator
from .contracts import Contract, Criterion, Digest, EvidenceId, RubricScores, Seq, checked_text
from .evidence import GroundingError, safe_draft_text
from .rubric import CRITERIA

JUDGE_PROTOCOL="day06-independent-judge-v1"
RUBRIC_VERSION="day06-rubric-v1"


class CriterionNote(Contract):
    criterion: Criterion
    rationale: str
    quote: str
    missing_requirement: str
    evidence_ids: Seq[EvidenceId] = Field(max_length=10)
    evidence_status: Literal["candidate_support","insufficient","unassessable"]

    @model_validator(mode="after")
    def integrity(self):
        checked_text(self.rationale,600,8,multiline=True)
        if self.quote: checked_text(self.quote,800,12,multiline=True)
        if self.missing_requirement: checked_text(self.missing_requirement,240)
        if not self.quote and not self.missing_requirement:
            raise ValueError("criterion needs an exact quote or named requirement")
        if len(set(self.evidence_ids))!=len(self.evidence_ids):
            raise ValueError("duplicate evidence references")
        if self.evidence_status=="candidate_support" and not self.evidence_ids:
            raise ValueError("support needs evidence reference")
        if not safe_draft_text(self.rationale):
            raise ValueError("unsafe rationale")
        return self


class IndependentAssessment(Contract):
    draft_fingerprint: Digest
    scores: RubricScores
    rationale: str
    notes: Seq[CriterionNote] = Field(min_length=5,max_length=5)

    @model_validator(mode="after")
    def integrity(self):
        checked_text(self.rationale,1400,12,multiline=True)
        if not safe_draft_text(self.rationale):
            raise ValueError("unsafe overall rationale")
        if tuple(n.criterion for n in self.notes)!=CRITERIA:
            raise ValueError("exactly five criterion notes in rubric order required")
        return self


def validate_notes(notes,*,body,requirements,evidence_ids):
    for note in notes:
        if note.quote and note.quote not in body:
            raise GroundingError("judge_quote_not_in_draft")
        if note.missing_requirement and note.missing_requirement not in requirements:
            raise GroundingError("judge_requirement_not_in_task")
        if not set(note.evidence_ids)<=set(evidence_ids):
            raise GroundingError("judge_reference_not_in_cited_evidence")


def validate_assessment(assessment,request):
    if assessment.draft_fingerprint!=request.draft.fingerprint:
        raise GroundingError("judge_fingerprint_mismatch")
    validate_notes(assessment.notes,body=request.draft.body,requirements=request.task.must_cover,
                   evidence_ids={c.evidence_id for claim in request.draft.claims for c in claim.citations})
    return assessment
