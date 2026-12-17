"""Human-review evidence scorecard; no automatic acceptance, rejection or suitability."""

from pydantic import ValidationError

from extraction import ExtractionResult, ProviderFault, RetryableResponse, Usage
from experience import compare_minimum, compute_experience
from dates import normalized_phrase
from grounding import GroundingFailure, line_items, section_values, verify_grounding
from privacy import ApprovedView, FixtureRegistry
from rubric import MAX_REQUIREMENTS,RubricReply,reconcile_rubric,unknown_item
from schemas import Candidate, Gap, JobSpec, ProcessingOutcome, Scorecard, ScoreComponent, Strength
from skill_matching import SkillMap, canonical_duplicate_requirements, coverage_for, match_requirement

MUST_WEIGHT=0.6
RUBRIC_WEIGHT=0.4
LIMITATIONS=[
    "Source evidence is self-reported, not independent proof of capability.",
    "Score is evidence coverage for explicit must-have technical criteria, not suitability, proficiency, or a hiring decision.",
    "Nice-to-have and experience are separate descriptive indicators; no hidden penalty for missing dates or uncertain evidence.",
    "Role windows with observed skill use are not continuous skill-specific tenure.",
    "Private, unregistered, and unresolved document layouts cannot use the provider."
]
SAFE_EXTRACTION_FLAGS={"possible_multi_column","image_only_or_empty_text","sparse_text","page_without_text",
    "unsupported_docx_layout","headers_footers_omitted","images_ignored","external_links_ignored",
    "partial_date_precision","unknown_role_start","unknown_role_end","private_review_required",
    "fixture_text_mismatch","validation_exhausted","registry_integrity_failure","unsupported_type","empty_input",
    "file_too_large","type_mismatch","parser_timeout","encrypted_pdf","pdf_page_limit","corrupt_or_unsupported_document",
    "unsupported_control_characters","privacy_policy","provider_auth","provider_refusal","rate_limit",
    "provider_timeout","provider_connection","provider_failure","provider_incomplete","provider_request",
    "invalid_text_encoding","parser_resource_or_process_failure","parser_failure","text_limit_exceeded",
    "docx_expansion_limit","docx_expansion_or_encryption","docx_invalid_package","docx_active_content",
    "docx_layout_limit","parser_resource_limit","name","email","phone","address","link",
    "contact_or_identity_line","gendered_pronoun","graduation_year","document_kind_mismatch","cancelled","incomplete_job_requirements"}

def safe_flags(result):
    return [f for f in result.flags if isinstance(f,str) and f in SAFE_EXTRACTION_FLAGS]

def rejected(candidate_id,job_id,status,warnings,attempts=0,**extra):
    return Scorecard(candidate_document_id=candidate_id,job_document_id=job_id,
        processing=ProcessingOutcome(status=status,attempts=attempts,warnings=list(dict.fromkeys(warnings))),
        must_have_coverage=None,nice_to_have_coverage=None,experience=None,rubric=[],components=[],score=None,
        gaps=[],limitations=list(LIMITATIONS),**extra)

def verified_result(result,view,kind,registry):
    if result.status!="validated" or not registry.verify(view) or view.kind!=kind:
        return None
    if result.document_id!=view.document_id or result.view_id!=view.view_id:
        return None
    model=Candidate if kind=="candidate" else JobSpec
    if not isinstance(result.data,model):
        return None
    try:
        checked=model.model_validate(result.data.model_dump())
        grounded=verify_grounding(checked,view)
        if kind=="job" and grounded!=checked:
            # Batch 2 assigns deterministic stable IDs on success.
            return None
        return grounded
    except (ValidationError,GroundingFailure,TypeError,ValueError):
        return None

def full_job_inventory(job,view):
    lines=view.text.splitlines()
    for field,heading in ((job.must_have,"Must have"),(job.nice_to_have,"Nice to have")):
        source=line_items(lines,(heading,))
        if source=={"none"}:
            source=set()
        if field is None or {normalized_phrase(r.text).rstrip(".") for r in field}!=source:
            return False
    minimum = list(section_values(lines,("Minimum relevant experience",)))
    if any(v.casefold().strip().rstrip(".") != "not stated" for v in minimum) and job.min_relevant_years is None:
        return False
    return True

def candidate_inventory_warnings(candidate,view):
    lines=view.text.splitlines()
    source_skills=line_items(lines,("SKILLS",),r",|;")
    if source_skills=={"none"}:
        source_skills=set()
    warnings=[]
    if candidate.skills is None or {normalized_phrase(s).rstrip(".") for s in candidate.skills or []}!=source_skills:
        warnings.append("candidate_skill_inventory_incomplete")
    known_roles=sum(len(line.split("|"))==3 for line in lines)
    if candidate.experience is None or len(candidate.experience)!=known_roles:
        warnings.append("candidate_role_inventory_incomplete")
    return warnings

def assemble_scorecard(candidate_result:ExtractionResult,job_result:ExtractionResult,
                       candidate_view:ApprovedView|None,job_view:ApprovedView|None,provider=None,*,registry=None):
    """Only successful, source-bound extraction results may reach matching or rubric."""
    warnings=safe_flags(candidate_result)+safe_flags(job_result)
    attempts=len(candidate_result.attempts)+len(job_result.attempts)
    try:
        registry=registry or FixtureRegistry()
        vocabulary=SkillMap()
        candidate_id=candidate_view.document_id if registry.verify(candidate_view) else "LOCAL-REJECTED"
        job_id=job_view.document_id if registry.verify(job_view) else "LOCAL-REJECTED"
        candidate=verified_result(candidate_result,candidate_view,"candidate",registry)
        job=verified_result(job_result,job_view,"job",registry)
    except (ValueError,OSError,KeyError,TypeError,AttributeError):
        return rejected("LOCAL-REJECTED","LOCAL-REJECTED","flagged",warnings+["source_registry_invalid"],attempts)
    if candidate is None or job is None:
        status="failed" if "failed" in {candidate_result.status,job_result.status} else "flagged"
        return rejected(candidate_id,job_id,status,warnings+["unverified_or_incompatible_extraction"],attempts)
    views={"candidate_view_id":candidate_view.view_id,"job_view_id":job_view.view_id}
    if not full_job_inventory(job,job_view):
        return rejected(candidate_id,job_id,"flagged",warnings+["incomplete_job_requirements"],attempts,**views)
    requirements=(job.must_have or [])+(job.nice_to_have or [])
    if canonical_duplicate_requirements(requirements,vocabulary):
        return rejected(candidate_id,job_id,"flagged",warnings+["canonical_duplicate_requirements"],attempts,**views)
    incomplete=candidate_inventory_warnings(candidate,candidate_view)
    warnings+=incomplete
    must=[match_requirement(r,"must_have",candidate.skills,vocabulary) for r in job.must_have or []]
    nice=[match_requirement(r,"nice_to_have",candidate.skills,vocabulary) for r in job.nice_to_have or []]
    matches=must+nice
    must_coverage=coverage_for(job.must_have,must)
    nice_coverage=coverage_for(job.nice_to_have,nice)
    experience=compute_experience(candidate.experience,must,vocabulary)
    minimum=compare_minimum(job.min_relevant_years,experience)
    if "candidate_role_inventory_incomplete" in incomplete and job.min_relevant_years is not None:
        from schemas import MinimumExperience
        minimum=MinimumExperience(requested_years=job.min_relevant_years,status="unknown",note="Incomplete role extraction prevents a definitive comparison.")
    recognized=[m for m in matches if m.canonical is not None]
    items=[unknown_item(m,"rubric_not_observed") for m in matches]
    label=None;usage=Usage();provider_problem=False
    if len(matches)>MAX_REQUIREMENTS:
        warnings.append("rubric_inventory_limit");provider_problem=True
    elif provider is None or not recognized:
        warnings.append("rubric_unavailable_or_no_supported_criteria")
    else:
        label=provider.label
        attempts+=1
        try:
            result=provider.propose(candidate_view,job_view,job,recognized)
            usage=result.usage
            payload=result.data.model_dump() if hasattr(result.data,"model_dump") else result.data
            typed=RubricReply.model_validate_json(payload) if isinstance(payload,str) else RubricReply.model_validate(payload)
            items,extra=reconcile_rubric(matches,typed,candidate,candidate_view,vocabulary)
            if extra:
                provider_problem=True;warnings.append("unexpected_rubric_criterion")
        except ProviderFault as error:
            usage=error.usage;provider_problem=True;warnings.append(error.code.value)
        except RetryableResponse as error:
            usage=error.usage;provider_problem=True;warnings.append("rubric_invalid_response")
        except (ValidationError,GroundingFailure,ValueError,TypeError):
            provider_problem=True;warnings.append("rubric_invalid_response")
        except Exception:
            provider_problem=True;warnings.append("rubric_provider_failure")
    by_id={r.requirement_id:r for r in items}
    strengths=[Strength(requirement_id=r.requirement_id,note="Explicit source assertion verified; not independent proficiency proof.")
               for r in items if r.verification=="verified"]
    gaps=[]
    for match in matches:
        item=by_id[match.requirement_id]
        if item.effective_status=="partial":
            gaps.append(Gap(requirement_id=match.requirement_id,status="partial",note="Verified limited evidence; further context may help."))
        elif item.effective_status=="unknown":
            gaps.append(Gap(requirement_id=match.requirement_id,status="unverified" if match.supported else "unknown",
                            note="Insufficient verified evidence for this criterion in the available source; not proof of absence."))
    required_ids=[m.requirement_id for m in must]
    deterministic=must_coverage.fraction if must_coverage else None
    rubric_value=None
    if required_ids and all(by_id[i].verification=="verified" for i in required_ids):
        rubric_value=sum(by_id[i].verified_credit for i in required_ids)/len(required_ids)
    if not must:
        warnings.append("empty_must_have_set")
    if any(m.canonical is None for m in must):
        warnings.append("unsupported_must_have_criterion")
    if any(not m.supported for m in must):
        warnings.append("must_have_evidence_incomplete")
    if required_ids and rubric_value is None:
        warnings.append("required_rubric_incomplete")
    components=[
        ScoreComponent(name="Explicit must-have skill evidence",basis="deterministic",value=deterministic,weight=MUST_WEIGHT),
        ScoreComponent(name="Verified must-have rubric",basis="verified_rubric",value=rubric_value,weight=RUBRIC_WEIGHT)]
    definitive=bool(must and deterministic is not None and rubric_value is not None and not incomplete and not provider_problem)
    value=100*(MUST_WEIGHT*deterministic+RUBRIC_WEIGHT*rubric_value) if definitive else None
    status="flagged" if value is None else "completed"
    return Scorecard(candidate_document_id=candidate_id,job_document_id=job_id,**views,
        processing=ProcessingOutcome(status=status,attempts=attempts,warnings=list(dict.fromkeys(warnings))),
        must_have_coverage=must_coverage,nice_to_have_coverage=nice_coverage,experience=experience,rubric=items,
        matches=matches,strengths=strengths,gaps=gaps,minimum_experience=minimum,components=components,score=value,
        scored_requirement_ids=required_ids if definitive else [],limitations=list(LIMITATIONS),rubric_provider=label,
        rubric_input_tokens=usage.input_tokens,rubric_output_tokens=usage.output_tokens)
