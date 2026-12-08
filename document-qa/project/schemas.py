"""Typed contracts shared by retrieval, evaluation and API."""
from typing import Literal
from pydantic import BaseModel, Field

REFUSAL = "I couldn't find this in the documents."


class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class Citation(BaseModel):
    file: str
    page: int = Field(ge=1)
    snippet: str


class Answer(BaseModel):
    answer: str
    citations: list[Citation]
    latency_ms: float
    refused: bool
    metrics: dict = Field(default_factory=dict)


class Gold(BaseModel):
    file: str
    page: int = Field(ge=1)


class Question(BaseModel):
    id: str
    question: str
    answer: str
    file: str | None
    page: int | None
    type: Literal["answerable", "multi", "unanswerable"]
    gold: list[Gold]


class Claim(BaseModel):
    text: str
    evidence_ids: list[int] = Field(min_length=1)


class Draft(BaseModel):
    refused: bool
    claims: list[Claim]
