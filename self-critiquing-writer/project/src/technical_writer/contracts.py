"""Immutable application contracts. Provider wire output is validated again locally."""

from __future__ import annotations

import hashlib
import json
import re
from decimal import Decimal
from typing import Annotated, Literal, TypeVar
from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StringConstraints, field_validator, model_validator

from .registry import WritingTask, clean_text
from .rubric import CRITERIA, score_mean

Task = WritingTask
Criterion = Literal["correctness", "completeness", "clarity", "evidence", "concision"]
Role = Literal["actor", "critic", "revisor", "judge", "lesson_extractor"]
Mode = Literal["offline", "live"]
Round = Annotated[int, Field(ge=0, le=3)]
Score = Annotated[int, Field(ge=1, le=10)]
Digest = Annotated[str, StringConstraints(pattern=r"^[a-f0-9]{64}$")]
SourceId = Annotated[str, StringConstraints(pattern=r"^S-[a-f0-9]{64}$")]
EvidenceId = Annotated[str, StringConstraints(pattern=r"^E-[a-f0-9]{64}$")]
IssueId = Annotated[str, StringConstraints(pattern=r"^I-[0-9]{2}$")]
TaskId = Annotated[str, StringConstraints(pattern=r"^T(?:0[1-9]|1[0-9]|20)$")]
T = TypeVar("T")


def as_tuple(value):
    return tuple(value) if isinstance(value, list) else value


# JSON arrays become immutable tuples while strict scalar validation remains enabled.
Seq = Annotated[tuple[T, ...], BeforeValidator(as_tuple)]


def digest(value: object) -> str:
    if isinstance(value, BaseModel):
        value = value.model_dump(mode="json")
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def checked_text(value: str, limit: int, minimum: int = 1, *, multiline: bool = False) -> str:
    if value.strip() != value or not minimum <= len(value) <= limit:
        raise ValueError("text length/whitespace outside allowed bounds")
    if any((ord(c) < 32 and not (multiline and c in "\n\t")) or ord(c) == 127 for c in value):
        raise ValueError("unexpected control character")
    return value


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True, allow_inf_nan=False, revalidate_instances="always")


class RubricScores(Contract):
    correctness: Score
    completeness: Score
    clarity: Score
    evidence: Score
    concision: Score

    @property
    def overall(self) -> Decimal:
        return score_mean(self.model_dump())


class Evidence(Contract):
    source_id: SourceId
    evidence_id: EvidenceId
    url: str
    title: str
    excerpt: str
    origin: Literal["scripted_fixture", "tavily_retrieval"]
    task_id: TaskId
    query_digest: Digest

    @model_validator(mode="after")
    def integrity(self):
        checked_text(self.url, 2048)
        checked_text(self.title, 300)
        checked_text(self.excerpt, 4000, 20, multiline=True)
        if self.source_id != "S-" + digest(self.url):
            raise ValueError("source identity mismatch")
        if self.evidence_id != "E-" + digest({"url": self.url, "excerpt": self.excerpt, "origin": self.origin}):
            raise ValueError("evidence identity mismatch")
        return self


class Citation(Contract):
    evidence_id: EvidenceId
    quote: str

    @field_validator("quote")
    @classmethod
    def check_quote(cls, value):
        return checked_text(value, 800, 12, multiline=True)


class Claim(Contract):
    text: str
    citations: Seq[Citation] = Field(max_length=5)

    @field_validator("text")
    @classmethod
    def check_claim(cls, value):
        return checked_text(value, 3500, 5, multiline=True)

    @model_validator(mode="after")
    def unique_citations(self):
        if len({(c.evidence_id, c.quote) for c in self.citations}) != len(self.citations):
            raise ValueError("duplicate citation")
        return self


class Draft(Contract):
    task_id: TaskId
    round: Round
    title: str
    claims: Seq[Claim] = Field(min_length=1, max_length=24)

    @field_validator("title")
    @classmethod
    def check_title(cls, value):
        return checked_text(value, 200, 3)

    @property
    def body(self) -> str:
        return "\n\n".join(claim.text for claim in self.claims)

    @property
    def word_count(self) -> int:
        # Whitespace-separated approximation; includes title and body, not references.
        return len((self.title + " " + self.body).split())

    @property
    def fingerprint(self) -> str:
        return digest(self)


class Issue(Contract):
    id: IssueId
    criterion: Criterion
    quote: str
    explanation: str
    proposed_fix: str
    missing_requirement: str

    @field_validator("quote")
    @classmethod
    def check_quote(cls, value):
        return checked_text(value, 800, 12, multiline=True)

    @field_validator("explanation", "proposed_fix")
    @classmethod
    def check_description(cls, value):
        return checked_text(value, 600, 4)

    @field_validator("missing_requirement")
    @classmethod
    def check_requirement(cls, value):
        return checked_text(value, 240) if value else value


class Critique(Contract):
    task_id: TaskId
    round: Round
    draft_fingerprint: Digest
    scores: RubricScores
    issues: Seq[Issue] = Field(max_length=12)
    search_queries: Seq[str] = Field(max_length=3)

    @model_validator(mode="after")
    def consistent_ids(self):
        if tuple(i.id for i in self.issues) != tuple(f"I-{n:02d}" for n in range(1, len(self.issues) + 1)):
            raise ValueError("issue IDs must be sequential and unique")
        if self.scores.overall < Decimal(8) and not self.issues:
            raise ValueError("low score requires actionable issues")
        if len({q.casefold() for q in self.search_queries}) != len(self.search_queries):
            raise ValueError("duplicate search queries")
        for query in self.search_queries:
            checked_text(query, 240, 4)
        return self

    @property
    def overall(self) -> Decimal:
        return self.scores.overall


class FixRecord(Contract):
    issue_id: IssueId
    description: str

    @field_validator("description")
    @classmethod
    def check_description(cls, value):
        return checked_text(value, 600, 4)


class Revision(Contract):
    previous_draft_fingerprint: Digest
    draft: Draft
    changes: Seq[FixRecord] = Field(min_length=1, max_length=12)

    @model_validator(mode="after")
    def valid_revision(self):
        if self.draft.round == 0 or len({c.issue_id for c in self.changes}) != len(self.changes):
            raise ValueError("invalid revision round or duplicate change")
        return self


class Lesson(Contract):
    id: Annotated[str, StringConstraints(pattern=r"^L-[a-f0-9]{64}$")]
    rule: str
    family: str
    source_task_ids: Seq[TaskId] = Field(min_length=1, max_length=20)
    source_issue_ids: Seq[IssueId] = Field(min_length=1, max_length=12)
    support_count: int = Field(ge=1, le=20)

    @model_validator(mode="after")
    def valid_lesson(self):
        checked_text(self.rule, 400, 8)
        checked_text(self.family, 40)
        if self.id != "L-" + digest({"rule": self.rule, "family": self.family}):
            raise ValueError("lesson identity mismatch")
        if len(set(self.source_task_ids)) != len(self.source_task_ids) or len(set(self.source_issue_ids)) != len(self.source_issue_ids):
            raise ValueError("duplicate lesson provenance")
        if self.support_count != len(self.source_task_ids):
            raise ValueError("support must count unique tasks")
        return self


class JudgeAssessment(Contract):
    draft_fingerprint: Digest
    scores: RubricScores
    rationale: str

    @field_validator("rationale")
    @classmethod
    def check_rationale(cls, value):
        return checked_text(value, 1400, 12, multiline=True)


class Units(Contract):
    input_tokens: int = Field(default=0, ge=0)
    output_tokens: int = Field(default=0, ge=0)
    search_credits: int = Field(default=0, ge=0)
    embedding_tokens: int = Field(default=0, ge=0)


class UsageEntry(Contract):
    attempt: int = Field(ge=1)
    operation: Literal["model", "search", "embedding"]
    role: Role | None
    request_digest: Digest
    mode: Mode
    status: Literal["ok", "transient_error", "permanent_error", "invalid_output", "unknown_usage", "budget_overrun", "deadline"]
    reserved: Units
    reported: Units | None
    measurement: Literal["scripted", "provider_reported", "unavailable"]
    reserved_cost_microusd: int = Field(ge=0)
    configured_cost_microusd: int | None = Field(ge=0)
    elapsed_ms: int = Field(ge=0)


class UsageSummary(Contract):
    mode: Mode
    entries: Seq[UsageEntry]
    attempts_model: int = Field(ge=0)
    attempts_search: int = Field(ge=0)
    attempts_embedding: int = Field(ge=0)
    provider_attempts: int = Field(ge=0)
    accounted: Units
    reported_live: Units
    scripted: Units
    unknown_attempts: int = Field(ge=0)
    accounted_cost_microusd: int = Field(ge=0)
    configured_live_cost_microusd: int | None = Field(ge=0)
    deadline_exceeded: bool
    blocked: bool


class RunReport(Contract):
    task_id: TaskId
    task_fingerprint: Digest
    mode: Mode
    drafts: Seq[Draft] = Field(max_length=4)
    critiques: Seq[Critique] = Field(max_length=4)
    revisions: Seq[Revision] = Field(max_length=3)
    selected_round: Round | None
    stop_reason: Literal["quality_threshold", "diminishing_returns", "revision_cap", "budget", "failure", "not_started"]
    usage: UsageSummary

    @model_validator(mode="after")
    def consistency(self):
        if self.usage.mode != self.mode:
            raise ValueError("report mode differs from usage")
        if tuple(d.round for d in self.drafts) != tuple(range(len(self.drafts))):
            raise ValueError("draft rounds are not sequential")
        if len(self.critiques) > len(self.drafts) or len(self.revisions) != max(0, len(self.drafts) - 1):
            raise ValueError("round history mismatch")
        for i, c in enumerate(self.critiques):
            if c.round != i or c.task_id != self.task_id or c.draft_fingerprint != self.drafts[i].fingerprint:
                raise ValueError("critique history mismatch")
        for i, r in enumerate(self.revisions):
            if r.draft != self.drafts[i + 1] or r.previous_draft_fingerprint != self.drafts[i].fingerprint:
                raise ValueError("revision history mismatch")
        if any(d.task_id != self.task_id for d in self.drafts):
            raise ValueError("cross-task draft in report")
        if self.selected_round is not None and self.selected_round >= len(self.drafts):
            raise ValueError("unknown selected round")
        return self
