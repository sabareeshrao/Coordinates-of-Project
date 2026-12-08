"""Small structured outputs for local models and final response contracts."""
from typing import Literal, TypedDict
from pydantic import BaseModel, Field

REFUSAL = "I couldn't find this in the documents."


class RouteQuery(BaseModel):
    datasource: Literal["vectorstore","web","direct"]


class GradeDoc(BaseModel):
    id: int
    relevant: bool


class GradeBatch(BaseModel):
    grades: list[GradeDoc]


class RewriteQuery(BaseModel):
    query: str = Field(min_length=1,max_length=1000)


class Claim(BaseModel):
    text: str = Field(min_length=1,max_length=3000)
    evidence_ids: list[int] = Field(min_length=1)


class Draft(BaseModel):
    refused: bool
    claims: list[Claim]


class GradeHallucination(BaseModel):
    grounded: bool
    unsupported_claims: list[str]


class GradeAnswer(BaseModel):
    useful: bool
    reason: str


class Accuracy(BaseModel):
    correct: bool
    reason: str


class Evidence(TypedDict):
    id: int
    source: str
    file: str
    page: int | None
    snippet: str
    url: str | None
    score: float | None


class State(TypedDict, total=False):
    question: str
    query: str
    queries: list[str]
    route: str
    evidence: list[Evidence]
    relevant: list[Evidence]
    grades: list[dict]
    draft: dict
    feedback: str
    path: list[str]
    retrieval_rewrites: int
    answer_rewrites: int
    regenerations: int
    web_searches: int
    next_node: str
    rewrite_kind: str
    source_kind: str
    answer: str
    citations: list[Evidence]
    refused: bool
    reason: str
    grounded: bool
    useful: bool
    consent: bool


class Result(BaseModel):
    answer: str
    citations: list[dict]
    path: list[str]
    queries: list[str]
    grades: list[dict]
    refused: bool
    reason: str
    backend: str
    metrics: dict
