"""Truthful gap questions, linked only to already verified evidence."""
from dataclasses import dataclass
from schemas import Evidence
from skill_matching import SkillMap

@dataclass(frozen=True)
class Guidance:
    requirement_id: str
    criterion: str
    status: str
    question: str
    evidence: tuple[Evidence,...]=()

def gap_guidance(card,validated_job=None):
    """Never generate achievement wording, numbers, dates or employment claims."""
    result=[]
    vocabulary=SkillMap()
    if not card.matches:
        # Failed candidate extraction: no assertion about missing qualifications.
        if validated_job is None: return ()
        for req in (validated_job.must_have or [])+(validated_job.nice_to_have or []):
            canonical=vocabulary.resolve(req.text)
            if canonical:
                result.append(Guidance(req.requirement_id,canonical,"unverified_extraction",
                    "Can the document be reviewed or re-extracted before checking this criterion?"))
        return tuple(result)
    rubric={r.requirement_id:r for r in card.rubric}
    incomplete=any(w.startswith("candidate_") and w.endswith("_incomplete") for w in card.processing.warnings)
    for match in card.matches:
        item=rubric[match.requirement_id]
        if item.effective_status=="met": continue
        criterion=match.canonical or "Unrecognized criterion"
        if item.effective_status=="partial" and item.verification=="verified":
            result.append(Guidance(match.requirement_id,criterion,"partial_evidence",
                f"If you actually used {criterion}, can you clarify the context of the verified statement without adding unsupported facts?",
                tuple(item.evidence)))
        elif incomplete or match.method=="unknown" or match.supported or match.method in {"ambiguous","fuzzy_suggestion"} or not match.canonical:
            result.append(Guidance(match.requirement_id,criterion,"unverified_extraction",
                "Can the source evidence and extraction be checked before making a claim about this criterion?"))
        else:
            result.append(Guidance(match.requirement_id,criterion,"missing_evidence",
                f"If you actually used {criterion}, can you identify a truthful source statement? If not, leave it unstated."))
    return tuple(result)
