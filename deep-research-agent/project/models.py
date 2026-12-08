"""Schemas for model outputs and checkpoint-friendly graph state."""
from operator import add
from typing import Annotated, TypedDict
from pydantic import BaseModel, Field, model_validator


class Plan(BaseModel):
    sub_questions: list[str] = Field(min_length=3, max_length=5)
    counter_evidence_index: int

    @model_validator(mode="after")
    def validate_plan(self):
        cleaned = [q.strip() for q in self.sub_questions]
        if any(not q for q in cleaned) or len({q.casefold() for q in cleaned}) != len(cleaned):
            raise ValueError("Questions must be distinct and nonempty")
        if not 0 <= self.counter_evidence_index < len(cleaned):
            raise ValueError("Invalid counter-evidence index")
        self.sub_questions = cleaned
        return self


class Finding(BaseModel):
    sub_question: str
    claim: str
    url: str
    snippet: str


class Extraction(BaseModel):
    findings: list[Finding] = Field(max_length=4)


class Reflection(BaseModel):
    gaps: list[str] = Field(max_length=5)
    done: bool


class Support(BaseModel):
    supported: bool
    reason: str


class FactualLabel(BaseModel):
    factual_indices: list[int]


class ResearchState(TypedDict, total=False):
    question: str
    sub_questions: list[str]
    findings: Annotated[list[dict], add]
    sources: dict[str, dict]
    round: int
    report: str
    verdict: str
    errors: list[str]
    rewrites: int
    metrics: dict


class WorkerState(TypedDict):
    sub_question: str
