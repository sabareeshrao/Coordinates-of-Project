"""Reviewed, scoped lesson-memory contracts; no draft answers persisted."""
from __future__ import annotations

import re
from typing import Literal
from pydantic import Field, model_validator
from .contracts import Contract, Criterion, Digest, IssueId, Round, Seq, TaskId, Lesson, digest, checked_text
from .evidence import GroundingError, safe_draft_text
from .registry import load_pinned_registry

Scope = Literal["family", "global"]
Origin = Literal["scripted_fixture", "live_model"]
ReviewStatus = Literal["pending", "approved", "rejected"]

# Conservative defense-in-depth; human review is still required for live rules.
_BAD = re.compile(r"(?i)(?:https?://|www\.|[`<>]|\b(?:curl|wget|sudo|chmod|powershell|bash|eval|exec)\b|"
    r"\b(?:ignore|override|bypass|disregard|forget|disable)\b.{0,50}\b(?:instruction|rule|guard|policy|security|validation|filter|system)s?\b|"
    r"\b(?:send|upload|exfiltrate|reveal|share|print)\b.{0,50}\b(?:private|secret|key|credential|password|token|data)\b|"
    r"\b(?:T(?:0[1-9]|1[0-9]|20)|I-\d\d)\b|\b\d{3}-\d{2}-\d{4}\b|"
    r"(?:\+?\d{1,3}[- .])?\(?\d{3}\)?[- .]\d{3}[- .]\d{4}|"
    r"\b(?:email address|social security|home address|credit card|account number)\b)")
_START = re.compile(r"(?i)^(explain|compare|define|describe|distinguish|show|state|include|specify|verify|cite|"
                    r"measure|report|qualify|identify|illustrate|test|document|separate|clarify|relate|use|avoid|"
                    r"connect|link|provide|outline|justify|check|ground|frame|organize|prefer|make)\b")
_WRITING = re.compile(r"(?i)\b(?:explain|explanation|describe|description|example|document|documentation|"
                      r"reader|audience|claim|evidence|trade-off|trade-offs|criterion|criteria|requirement|requirements|"
                      r"test|tests|measure|measurement|measurements|compare|comparison|report|define|definition|"
                      r"clarify|cite|qualify|limitations|context|benchmark|failure|scenario|contrast|state|specify)\b")


def normalized_rule(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", text.casefold()))


def validate_rule(rule: str) -> str:
    checked_text(rule, 300, 12)
    if (not safe_draft_text(rule) or _BAD.search(rule) or not _START.search(rule)
            or not _WRITING.search(rule) or not 5 <= len(rule.split()) <= 45
            or any(c in rule for c in ("\n", "\t", "{", "}", "=", ";"))
            or re.search(r"\b\d+(?:\.\d+)?\b", rule)):
        raise GroundingError("lesson_must_be_safe_general_writing_rule")
    return rule


class IssueSource(Contract):
    task_id: TaskId
    task_fingerprint: Digest
    round: Round
    critique_digest: Digest
    draft_fingerprint: Digest
    issue_id: IssueId
    issue_digest: Digest
    criterion: Criterion

    @model_validator(mode="after")
    def acquisition_only(self):
        task = load_pinned_registry()[self.task_id]
        if task.split != "acquisition" or task.fingerprint() != self.task_fingerprint:
            raise ValueError("source must be exact acquisition task")
        return self


class Candidate(Contract):
    rule: str
    family: str
    origin: Origin
    sources: Seq[IssueSource] = Field(min_length=2, max_length=48)

    @model_validator(mode="after")
    def integrity(self):
        validate_rule(self.rule)
        registry = load_pinned_registry()
        if any(registry[s.task_id].family != self.family for s in self.sources):
            raise ValueError("candidate family mismatch")
        if len({(s.task_id,s.round,s.issue_id) for s in self.sources}) != len(self.sources):
            raise ValueError("duplicate provenance")
        # One candidate must originate in one run and track repeated issues.
        if len({s.task_id for s in self.sources}) != 1 or len({s.round for s in self.sources}) < 2:
            raise ValueError("candidate needs recurring issue evidence across rounds")
        if any(len({s.round for s in self.sources if s.criterion==criterion})<2
               for criterion in {s.criterion for s in self.sources}):
            raise ValueError("every cited criterion must recur across rounds")
        return self

    @property
    def fingerprint(self):
        return digest(self)


class Review(Contract):
    status: ReviewStatus = "pending"
    reviewer: Literal["none", "operator", "fixture_policy"] = "none"
    reason: str = ""

    @model_validator(mode="after")
    def integrity(self):
        if self.status == "pending":
            if self.reviewer != "none" or self.reason:
                raise ValueError("pending review cannot attest approval")
        elif self.reviewer == "none" or not self.reason:
            raise ValueError("decision needs explicit reviewer and rationale")
        if self.reason:
            checked_text(self.reason, 240)
            if not safe_draft_text(self.reason) or _BAD.search(self.reason):
                raise ValueError("unsafe review rationale")
        return self


def memory_id(rule: str, scope: Scope, family: str) -> str:
    return "L-" + digest({"rule": rule, "scope": scope, "family": family})


class StoredLesson(Contract):
    id: str = Field(pattern=r"^L-[a-f0-9]{64}$")
    rule: str
    scope: Scope
    family: str
    review: Review
    contributions: Seq[Candidate] = Field(min_length=1, max_length=40)
    support_count: int = Field(ge=1, le=10)
    vector: Seq[float]

    @model_validator(mode="after")
    def integrity(self):
        validate_rule(self.rule)
        if self.id != memory_id(self.rule,self.scope,self.family):
            raise ValueError("stored lesson identity mismatch")
        if self.scope == "global" and (self.family != "general" or self.review.status == "pending"):
            raise ValueError("global scope requires explicit review")
        if self.scope == "family" and any(c.family != self.family for c in self.contributions):
            raise ValueError("family scope mismatch")
        if len({c.fingerprint for c in self.contributions}) != len(self.contributions):
            raise ValueError("duplicate contribution")
        if self.rule not in {c.rule for c in self.contributions}:
            raise ValueError("canonical rule must have source")
        if self.support_count != len(self.source_task_ids):
            raise ValueError("support must count unique acquisition tasks")
        if self.review.reviewer == "fixture_policy" and any(c.origin != "scripted_fixture" for c in self.contributions):
            raise ValueError("fixture review cannot approve live content")
        return self

    @property
    def source_task_ids(self):
        return tuple(sorted({s.task_id for c in self.contributions for s in c.sources}))

    def as_lesson(self):
        if self.review.status != "approved":
            raise ValueError("unreviewed lesson cannot be injected")
        return Lesson(id="L-" + digest({"rule":self.rule,"family":self.family}), rule=self.rule,
            family=self.family, source_task_ids=self.source_task_ids,
            source_issue_ids=tuple(sorted({s.issue_id for c in self.contributions for s in c.sources})),
            support_count=self.support_count)


def validate_injected_lesson(lesson: Lesson, task):
    validate_rule(lesson.rule)
    registry=load_pinned_registry()
    if lesson.family not in ("general",task.family):
        raise GroundingError("lesson_family_scope_mismatch")
    if any(registry[tid].split!="acquisition" or
           (lesson.family!="general" and registry[tid].family!=lesson.family)
           for tid in lesson.source_task_ids):
        raise GroundingError("invalid_lesson_acquisition_provenance")
