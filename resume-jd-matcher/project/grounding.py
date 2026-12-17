"""Conservative extraction checks for the approved synthetic document grammar.

This validates source support, not completeness or real-world truth. Rubric verification
and scoring are separate Batch 3 checks.
"""
import hashlib
import re

from dates import normalized_phrase, parse_date, marker, ONGOING, UNKNOWN
from schemas import Candidate, JobSpec, PartialDate

class GroundingFailure(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)

def phrase(value, source):
    if value is None:
        return True
    return bool(re.search(r"(?<!\w)" + re.escape(normalized_phrase(value)) + r"(?!\w)", normalized_phrase(source)))

def ensure(value, source, code):
    if not phrase(value,source):
        raise GroundingFailure(code)

def section_values(lines, labels):
    for line in lines:
        for label in labels:
            if line.casefold().startswith(label.casefold()+":"):
                yield line.split(":",1)[1].strip()

def line_items(lines, labels, separators=r";"):
    return {normalized_phrase(v.strip().rstrip(".")) for line in section_values(lines,labels)
            for v in re.split(separators,line) if v.strip()}

def date_equal(model_date, text):
    if model_date is None:
        return False
    try:
        raw = parse_date(text)
        return raw is not None and model_date == PartialDate.model_validate(raw)
    except ValueError:
        return False

def verify_candidate(result, view):
    lines = view.text.splitlines()
    ensure(result.summary,"\n".join(section_values(lines,("PROFILE","SUMMARY"))),"ungrounded_summary")
    allowed_skills = line_items(lines,("SKILLS",),r",|;")
    if result.skills == [] and allowed_skills != {"none"}:
        raise GroundingFailure("unsupported_empty_skills")
    if result.experience == [] and not any(v.casefold() == "none" for v in section_values(lines,("EXPERIENCE",))):
        raise GroundingFailure("unsupported_empty_experience")
    if any(normalized_phrase(s) not in allowed_skills for s in result.skills or []):
        raise GroundingFailure("ungrounded_skill")
    if result.experience:
        used = set()
        for role in result.experience:
            indexes = []
            for i,line in enumerate(lines):
                pieces = [p.strip() for p in line.split("|")]
                if len(pieces) != 3:
                    continue
                if role.title is None and role.company is None:
                    continue
                if role.title is not None and normalized_phrase(role.title) != normalized_phrase(pieces[0]):
                    continue
                if role.company is not None and normalized_phrase(role.company) != normalized_phrase(pieces[1]):
                    continue
                indexes.append(i)
            if len(indexes)!=1 or indexes[0] in used:
                raise GroundingFailure("unresolved_role_source")
            i=indexes[0]; used.add(i)
            interval = lines[i].split("|")[-1].strip().split(" - ")
            if len(interval)!=2:
                raise GroundingFailure("ambiguous_role_interval")
            start,end = interval
            if role.start is not None and not date_equal(role.start,start):
                raise GroundingFailure("ungrounded_start_date")
            if role.end is not None and not date_equal(role.end,end):
                raise GroundingFailure("ungrounded_end_date")
            if marker(end) in ONGOING and role.end_status!="ongoing":
                raise GroundingFailure("ongoing_end_mismatch")
            if role.end_status=="ongoing" and marker(end) not in ONGOING:
                raise GroundingFailure("ungrounded_ongoing")
            if marker(end) in UNKNOWN and role.end_status!="unknown":
                raise GroundingFailure("unknown_end_mismatch")
            bullets=[]
            for line in lines[i+1:]:
                if not line.startswith("- "):
                    break
                bullets.append(line)
            for bullet in role.bullets or []:
                ensure(bullet,"\n".join(bullets),"ungrounded_role_bullet")
    edu="\n".join(section_values(lines,("EDUCATION",)))
    if result.education == [] and normalized_phrase(edu) != "none":
        raise GroundingFailure("unsupported_empty_education")
    for e in result.education or []:
        ensure(e.degree,edu,"ungrounded_education")
        ensure(e.institution,edu,"ungrounded_education")
    cert="\n".join(section_values(lines,("CERTIFICATION","CERTIFICATIONS")))
    if result.certifications == [] and normalized_phrase(cert) != "none":
        raise GroundingFailure("unsupported_empty_certifications")
    for c in result.certifications or []:
        ensure(c,cert,"ungrounded_certification")
    return result

def verify_job(result, view):
    lines=view.text.splitlines()
    title_source = "\n".join(lines[1:2])
    ensure(result.title,title_source,"ungrounded_job_title")
    required=line_items(lines,("Must have",))
    optional=line_items(lines,("Nice to have",))
    for items,allowed in ((result.must_have,required),(result.nice_to_have,optional)):
        if items == [] and allowed != {"none"}:
            raise GroundingFailure("unsupported_empty_requirements")
        if any(normalized_phrase(r.text).rstrip(".") not in allowed for r in items or []):
            raise GroundingFailure("ungrounded_requirement_category")
    minimum = list(section_values(lines,("Minimum relevant experience",)))
    if result.min_relevant_years is not None:
        known = [re.fullmatch(r"(\d+(?:\.\d+)?)\s+years?\.?",s,re.I) for s in minimum]
        if not any(m and float(m[1]) == result.min_relevant_years for m in known):
            raise GroundingFailure("ungrounded_minimum_years")
    responsibilities=line_items(lines,("Responsibilities",))
    if result.responsibilities == [] and responsibilities != {"none"}:
        raise GroundingFailure("unsupported_empty_responsibilities")
    if any(normalized_phrase(r).rstrip(".") not in responsibilities for r in result.responsibilities or []):
        raise GroundingFailure("ungrounded_responsibility")
    # Stable IDs from source text/category independent of provider order or arbitrary IDs.
    data=result.model_dump()
    for category in ("must_have","nice_to_have"):
        if data[category] is not None:
            data[category]=[
                {"requirement_id":"REQ-"+view.document_id+"-"+hashlib.sha256(
                    (category+"\0"+normalized_phrase(r["text"]).rstrip(".")).encode()).hexdigest()[:12].upper(),
                 "text":r["text"]} for r in data[category]]
    return JobSpec.model_validate(data)

def verify_grounding(result, view):
    if result.document_id != view.document_id:
        raise GroundingFailure("document_id_mismatch")
    if view.kind=="candidate" and isinstance(result,Candidate):
        return verify_candidate(result,view)
    if view.kind=="job" and isinstance(result,JobSpec):
        return verify_job(result,view)
    raise GroundingFailure("document_kind_mismatch")
