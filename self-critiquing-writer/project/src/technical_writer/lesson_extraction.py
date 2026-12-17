"""Extract only rules supported by recurring, validated critic issues."""
from __future__ import annotations

from collections import defaultdict
from pydantic import Field
from .contracts import Contract, Seq, digest
from .lesson_schema import Candidate, IssueSource, normalized_rule, validate_rule
from .prompts import RoleRequest, validate_critique
from .providers import AdmissionError
from .evidence import GroundingError


class ExtractionResult(Contract):
    candidates: Seq[Candidate] = Field(max_length=3)
    rejected: int = Field(ge=0)
    status: str


def extract_lessons(gateway, result):
    task=gateway.task
    if task.split!="acquisition":
        raise AdmissionError("held_out_lesson_extraction_not_allowed")
    if getattr(gateway,"_writer_result",None) is not result:
        raise AdmissionError("extraction_requires_this_gateway_validated_graph_result")
    if getattr(gateway,"_extraction_started",False):
        raise AdmissionError("one_extraction_per_run")
    gateway._extraction_started=True
    if result.report.stop_reason in ("failure","budget") or result.report.selected_round is None:
        return ExtractionResult(candidates=(),rejected=0,status="ineligible_run")
    groups=defaultdict(list)
    issues_by_round={}
    for draft,critique in zip(result.report.drafts,result.report.critiques):
        validate_critique(critique,draft,task,gateway.settings.budget.searches_per_revision)
        issues_by_round[critique.round]=critique
        for issue in critique.issues:
            # Deliberately conservative: same criterion and normalized proposed fix.
            key=(issue.criterion,normalized_rule(issue.proposed_fix))
            groups[key].append(IssueSource(task_id=task.id,task_fingerprint=task.fingerprint(),
                round=critique.round,critique_digest=digest(critique),draft_fingerprint=draft.fingerprint,
                issue_id=issue.id,issue_digest=digest(issue),criterion=issue.criterion))
    recurring={key:tuple(refs) for key,refs in groups.items() if len({s.round for s in refs})>=2}
    # Find latest critique with repeated issues. No extra model call if nothing qualifies.
    chosen=next((c for c in reversed(result.report.critiques)
                 if any((i.criterion,normalized_rule(i.proposed_fix)) in recurring for i in c.issues)),None)
    if chosen is None:
        return ExtractionResult(candidates=(),rejected=0,status="no_recurring_issues")
    request=RoleRequest(task=task,role="lesson_extractor",round=chosen.round,
        evidence=gateway.evidence_records,draft=result.report.drafts[chosen.round],critique=chosen,
        max_words=gateway.settings.budget.max_draft_words,max_queries=gateway.settings.budget.searches_per_revision)
    proposed=gateway.model(request)
    candidates=[]
    rejected=0
    permitted={i.id:recurring[(i.criterion,normalized_rule(i.proposed_fix))]
               for i in chosen.issues if (i.criterion,normalized_rule(i.proposed_fix)) in recurring}
    # Refuse text copied from one task, claim or excerpt; human/operator review is
    # the semantic boundary for novel plausible-looking but task-specific answers.
    forbidden=[task.task,*task.must_cover,*[claim.text for d in result.report.drafts for claim in d.claims],
               *[e.excerpt for e in gateway.evidence_records]]
    for lesson in proposed:
        try:
            rule=validate_rule(lesson.rule)
            normalized=normalized_rule(rule)
            if not set(lesson.source_issue_ids)<=set(permitted):
                raise GroundingError("nonrecurring_issue")
            if any(normalized in normalized_rule(t) or normalized_rule(t) in normalized
                   for t in forbidden):
                raise GroundingError("task_answer_or_requirement_copy")
            refs={ (s.task_id,s.round,s.issue_id):s for issue in lesson.source_issue_ids for s in permitted[issue]}
            candidate=Candidate(rule=rule,family=task.family,
                origin="scripted_fixture" if gateway.settings.mode=="offline" else "live_model",
                sources=tuple(refs[key] for key in sorted(refs)))
            candidates.append(candidate)
        except (ValueError,GroundingError):
            rejected+=1
    return ExtractionResult(candidates=tuple(candidates),rejected=rejected,status="extracted" if candidates else "no_valid_candidates")
