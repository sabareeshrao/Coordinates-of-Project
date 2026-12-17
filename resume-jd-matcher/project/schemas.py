"""Typed foundation. These contracts assert structure, not truth or hiring suitability."""

from typing import Annotated, Literal
from datetime import date

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator, model_validator
from dates import AS_OF_DATE, ONGOING, UNKNOWN, marker, parse_date, normalized_phrase

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
DocumentId = Annotated[str, StringConstraints(pattern=r"^[A-Z0-9][A-Z0-9_-]{1,63}$")]
RequirementId = Annotated[str, StringConstraints(pattern=r"^REQ-[A-Z0-9-]{1,60}$")]
Fraction = Annotated[float, Field(ge=0, le=1, allow_inf_nan=False)]
Nonnegative = Annotated[float, Field(ge=0, allow_inf_nan=False)]

class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)

class PartialDate(Contract):
    """Keep only source-supported precision. Never fill in absent components."""
    year: int = Field(ge=1900, le=2100, description="Source-stated calendar year.")
    month: int | None = Field(default=None, ge=1, le=12, description="Month, only if stated.")
    day: int | None = Field(default=None, ge=1, le=31, description="Day, only if stated.")
    precision: Literal["year", "month", "day"] = Field(description="The exact precision of the source.")

    @model_validator(mode="after")
    def validate_precision(self):
        if self.precision == "year" and (self.month is not None or self.day is not None):
            raise ValueError("year precision cannot include month/day")
        if self.precision == "month" and (self.month is None or self.day is not None):
            raise ValueError("month precision requires month only")
        if self.precision == "day":
            if self.month is None or self.day is None:
                raise ValueError("day precision requires month and day")
            date(self.year, self.month, self.day)  # Reject impossible calendar dates.
        # Earliest supported date must not be later than the evaluation snapshot.
        # The first day is used only for this comparison, never stored or inferred.
        if date(self.year, self.month or 1, self.day or 1) > AS_OF_DATE:
            raise ValueError("role date is after the fixed evaluation date")
        return self

class Role(Contract):
    title: Text | None = Field(description="Exact role title when available; null if unknown.")
    company: Text | None = Field(description="Source-stated organization; null if not stated.")
    start: PartialDate | None = Field(description="Source-supported start date or null.")
    end: PartialDate | None = Field(description="Source-supported end date or null.")
    end_status: Literal["ended", "ongoing", "unknown"] = Field(description="Ongoing only when source explicitly says so.")
    bullets: list[Text] | None = Field(description="Source-supported role statements, or null when unobserved.")

    @model_validator(mode="before")
    @classmethod
    def resolve_explicit_end_marker(cls, value):
        if isinstance(value, dict):
            value = dict(value)
            end_marker = marker(value.get("end"))
            if end_marker in ONGOING:
                if value.get("end_status") not in (None, "ongoing"):
                    raise ValueError("ongoing marker contradicts end status")
                value["end_status"] = "ongoing"
            elif end_marker in UNKNOWN and value.get("end_status") not in (None, "unknown"):
                raise ValueError("unknown end marker contradicts end status")
        return value

    @field_validator("start", mode="before")
    @classmethod
    def parse_start(cls, value):
        return parse_date(value)

    @field_validator("end", mode="before")
    @classmethod
    def parse_end(cls, value):
        return parse_date(value, allow_ongoing=True)

    @model_validator(mode="after")
    def validate_end_status(self):
        if self.title is None and self.company is None and not self.bullets:
            raise ValueError("role needs an identifiable title, organization or evidence statement")
        if (self.end_status == "ended") != (self.end is not None):
            raise ValueError("ended requires a known end date; ongoing/unknown require null")
        # Compare only mutually known precision; no invented boundary dates.
        if self.start and self.end:
            start, end = self.start, self.end
            a, b = [start.year], [end.year]
            if start.month is not None and end.month is not None:
                a.append(start.month); b.append(end.month)
                if start.day is not None and end.day is not None:
                    a.append(start.day); b.append(end.day)
            if a > b:
                raise ValueError("end precedes start at shared precision")
        return self

class Education(Contract):
    degree: Text | None = Field(description="Source-stated credential; null if unknown.")
    institution: Text | None = Field(description="Source-stated institution; null if unknown.")
    # Graduation dates intentionally excluded from provider/scoring contract.

class Candidate(Contract):
    document_id: DocumentId = Field(description="Pseudonymous document identifier; not a person's name.")
    summary: Text | None = Field(description="Source-grounded professional summary; null if unknown.")
    skills: list[Text] | None = Field(description="Trimmed source-stated skills; null means unknown, [] expressly none.")
    experience: list[Role] | None = Field(description="Observed role records; null if unavailable, not zero experience.")
    education: list[Education] | None = Field(description="Observed professional education, excluding graduation dates.")
    certifications: list[Text] | None = Field(description="Source-stated certifications or null.")

    @field_validator("skills", mode="before")
    @classmethod
    def clean_skills(cls, value):
        if value is None or not isinstance(value, list):
            return value
        result, seen = [], set()
        for skill in value:
            if not isinstance(skill, str):
                raise ValueError("skill must be a source-stated string")
            clean = " ".join(skill.strip().lstrip("•●▪◦").split())
            if not clean:
                raise ValueError("skill cannot be blank")
            key = normalized_phrase(clean)
            if key not in seen:
                result.append(clean)
                seen.add(key)
        return result

class ContactInfo(Contract):
    """Local-only. Do not nest this model inside Candidate or provider payloads."""
    document_id: DocumentId
    name: Text | None = Field(default=None, repr=False)
    email: Text | None = Field(default=None, repr=False)
    phone: Text | None = Field(default=None, repr=False)
    location: Text | None = Field(default=None, repr=False)
    links: list[Text] | None = Field(default=None, repr=False)

class Requirement(Contract):
    requirement_id: RequirementId = Field(description="Stable requirement identifier within the JD.")
    text: Text = Field(description="Job-related criterion from the source job description.")

class JobSpec(Contract):
    document_id: DocumentId
    title: Text | None = Field(description="Source-stated job title, or null.")
    must_have: list[Requirement] | None = Field(description="Explicit required criteria, null if not identifiable.")
    nice_to_have: list[Requirement] | None = Field(description="Explicit optional criteria, null if not identifiable.")
    min_relevant_years: Nonnegative | None = Field(description="Explicit minimum relevant experience only; null if unstated.")
    responsibilities: list[Text] | None = Field(description="Source-stated job responsibilities or null.")

    @model_validator(mode="after")
    def unique_requirements(self):
        ids = [r.requirement_id for r in (self.must_have or []) + (self.nice_to_have or [])]
        if len(ids) != len(set(ids)):
            raise ValueError("requirement identifiers must be unique across both lists")
        required = [normalized_phrase(r.text) for r in self.must_have or []]
        optional = [normalized_phrase(r.text) for r in self.nice_to_have or []]
        all_text = required + optional
        if len(all_text) != len(set(all_text)):
            raise ValueError("duplicate or contradictory requirement categories")
        for criterion in all_text:
            if criterion.startswith(("not ", "no ")) and criterion.split(" ", 1)[1] in all_text:
                raise ValueError("explicitly contradictory requirements")
        if any(t.startswith(("not required", "optional", "nice to have")) for t in required):
            raise ValueError("optional requirement cannot be must-have")
        return self

class Evidence(Contract):
    document_id: DocumentId = Field(description="Pseudonymous identifier of evidence document.")
    view_id: Text = Field(description="Identifier of the approved, canonical anonymized text view.")
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=False)
    quote: Annotated[str, StringConstraints(min_length=1)] = Field(description="Exact source quotation, proposed until verified; preserve every character.")
    start_offset: int | None = Field(default=None, ge=0, description="Unicode code-point offset, inclusive, if available.")
    end_offset: int | None = Field(default=None, ge=1, description="Unicode code-point offset, exclusive, if available.")

    @model_validator(mode="after")
    def validate_offsets(self):
        if not self.quote.strip():
            raise ValueError("evidence cannot be whitespace-only")
        if (self.start_offset is None) != (self.end_offset is None):
            raise ValueError("supply both evidence offsets or neither")
        if self.start_offset is not None and self.end_offset - self.start_offset != len(self.quote):
            raise ValueError("offset span must equal quote length")
        return self

class RubricItem(Contract):
    requirement_id: RequirementId
    model_status: Literal["met", "partial", "no", "unknown"] = Field(description="Proposed language-model judgment, not validated fact.")
    evidence: list[Evidence] = Field(description="Proposed source evidence; may be empty for unknown.")
    verification: Literal["pending", "verified", "unverified"] = Field(default="pending", description="Separate deterministic evidence review.")
    verified_credit: Fraction | None = Field(default=None, description="Credit only after source and relevance verification.")
    effective_status: Literal["met", "partial", "unknown"] = "unknown"
    verification_note: Text | None = None

    @model_validator(mode="after")
    def validate_credit(self):
        if self.verification != "verified" and self.verified_credit is not None:
            raise ValueError("unverified judgment cannot earn credit")
        if self.verification == "verified" and not self.evidence:
            raise ValueError("verified evidence requires a source quotation")
        if self.model_status in {"no", "unknown"} and self.verified_credit not in (None, 0):
            raise ValueError("no/unknown cannot earn positive credit")
        if self.verification == "verified":
            expected = {"met": 1.0, "partial": 0.5}.get(self.model_status)
            if expected is None or self.verified_credit != expected or self.effective_status != self.model_status:
                raise ValueError("verified rubric must reconcile status and credit")
        elif self.effective_status != "unknown" or self.evidence:
            raise ValueError("unverified proposals must expose unknown status and no untrusted quotes")
        return self

class Coverage(Contract):
    total: int = Field(ge=0, description="Number of explicit unique criteria.")
    supported: int = Field(ge=0, description="Evidence-supported criteria.")
    unknown: int = Field(ge=0, description="Criteria with insufficient evidence.")
    fraction: Fraction | None = Field(description="Exact supported share if defined, otherwise null.")
    observed_fraction: Fraction | None = Field(default=None, description="Observed supported count divided by total, not a definitive coverage score.")

    @model_validator(mode="after")
    def validate_counts(self):
        if self.supported + self.unknown != self.total:
            raise ValueError("coverage counts must account for all criteria")
        if self.observed_fraction is not None and (not self.total or abs(self.observed_fraction - self.supported/self.total)>1e-9):
            raise ValueError("observed fraction must reconcile with count")
        if self.total == 0 or self.unknown:
            if self.fraction is not None:
                raise ValueError("empty or incomplete coverage has no definitive fraction")
        elif self.fraction is None or abs(self.fraction - self.supported / self.total) > 1e-9:
            raise ValueError("fraction must reconcile with coverage counts")
        return self

class MatchDetail(Contract):
    requirement_id: RequirementId
    criterion: Text
    category: Literal["must_have", "nice_to_have"]
    canonical: Text | None = None
    method: Literal["exact", "alias", "fuzzy_suggestion", "ambiguous", "no_match", "unknown"]
    candidate_skill: Text | None = None
    confidence: Fraction | None = Field(default=None, description="Lexical similarity or exact equivalence; not calibrated probability.")
    supported: bool

    @model_validator(mode="after")
    def reconcile_match(self):
        if self.supported != (self.method in {"exact", "alias"}):
            raise ValueError("only exact and verified aliases support coverage")
        if self.supported and (self.canonical is None or self.candidate_skill is None or self.confidence != 1):
            raise ValueError("supported match needs canonical, source spelling and exact equivalence")
        if self.method == "fuzzy_suggestion" and (self.candidate_skill is None or self.confidence is None):
            raise ValueError("fuzzy suggestion requires candidate spelling and similarity")
        return self

class DurationBounds(Contract):
    lower_days: int | None = Field(ge=0, description="Conservative union of guaranteed intervals; null when unobserved.")
    upper_days: int | None = Field(ge=0, description="Possible union bound; null if unbounded/unknown.")
    incomplete_roles: int = Field(ge=0)
    partial_roles: int = Field(ge=0)

    @model_validator(mode="after")
    def order(self):
        if self.upper_days is not None and (self.lower_days is None or self.upper_days < self.lower_days):
            raise ValueError("duration bounds out of order")
        return self

class MinimumExperience(Contract):
    requested_years: Nonnegative | None
    status: Literal["not_specified","unknown","window_at_least","window_below","window_straddles"]
    note: Text

class Strength(Contract):
    requirement_id: RequirementId
    note: Text

class Experience(Contract):
    as_of: date = Field(description="Explicit evaluation date, not a silently changing clock.")
    total_years: Nonnegative | None = Field(description="Calculated total if adequately evidenced; null for unknown.")
    relevant_years: Nonnegative | None = Field(description="Calculated evidence-supported relevant years, or null.")
    uncertainty: list[Text] = Field(description="Conditions or missing-date information.")
    total_bounds: DurationBounds | None = None
    relevant_role_window_bounds: DurationBounds | None = None
    relevant_role_indices: list[int] = Field(default_factory=list, description="Zero-based roles with affirmative requirement evidence.")
    unresolved_relevance_roles: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def reconcile(self):
        if self.total_years is not None and self.relevant_years is not None and self.relevant_years > self.total_years:
            raise ValueError("relevant years cannot exceed total years")
        return self

class ScoreComponent(Contract):
    name: Text
    basis: Literal["deterministic", "verified_rubric"]
    value: Fraction | None = Field(description="Known normalized component, or null.")
    weight: Fraction

class Gap(Contract):
    requirement_id: RequirementId
    status: Literal["partial", "no_evidence", "unverified", "unknown"]
    note: Text = Field(description="Explain the evidence gap; not a claim of unsuitability.")

class ProcessingOutcome(Contract):
    status: Literal["pending", "completed", "failed", "flagged"]
    attempts: int = Field(ge=0)
    warnings: list[Text] = Field(description="Sanitized extraction/processing warnings; no personal details.")

class Scorecard(Contract):
    candidate_document_id: DocumentId
    job_document_id: DocumentId
    purpose: Literal["human_review_self_assessment"] = "human_review_self_assessment"
    processing: ProcessingOutcome
    must_have_coverage: Coverage | None
    nice_to_have_coverage: Coverage | None
    experience: Experience | None
    rubric: list[RubricItem]
    components: list[ScoreComponent]
    score: Annotated[float, Field(ge=0, le=100, allow_inf_nan=False)] | None
    gaps: list[Gap]
    matches: list[MatchDetail] = Field(default_factory=list)
    strengths: list[Strength] = Field(default_factory=list)
    minimum_experience: MinimumExperience | None = None
    candidate_view_id: Text | None = None
    job_view_id: Text | None = None
    scored_requirement_ids: list[RequirementId] = Field(default_factory=list)
    limitations: list[Text] = Field(default_factory=list)
    rubric_provider: Text | None = None
    rubric_input_tokens: int | None = Field(default=None, ge=0)
    rubric_output_tokens: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def reconcile_score(self):
        ids = [item.requirement_id for item in self.rubric]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate rubric item")
        if any(e.document_id != self.candidate_document_id for item in self.rubric for e in item.evidence):
            raise ValueError("evidence is from a different candidate document")
        if any(e.view_id != self.candidate_view_id or e.start_offset is None for item in self.rubric for e in item.evidence):
            raise ValueError("verified evidence must identify the same canonical view and exact offsets")
        match_ids = [m.requirement_id for m in self.matches]
        if len(match_ids) != len(set(match_ids)) or (match_ids and set(ids) != set(match_ids)):
            raise ValueError("matched criteria and rubric inventory must reconcile")
        if self.score is not None:
            if self.processing.status != "completed" or not self.components or any(c.value is None for c in self.components):
                raise ValueError("only complete evidence-supported components may produce a score")
            required = [m.requirement_id for m in self.matches if m.category == "must_have"]
            if not required or len(required) != len(set(required)) or set(required) != set(self.scored_requirement_ids):
                raise ValueError("score must use the complete unique must-have inventory")
            by_id = {item.requirement_id: item for item in self.rubric}
            if any(i not in by_id or by_id[i].verification != "verified" for i in required):
                raise ValueError("required rubric items need verified evidence")
            if self.must_have_coverage is None or self.must_have_coverage.fraction is None or self.must_have_coverage.total != len(required):
                raise ValueError("score requires definitive must-have coverage")
            if any(not m.supported for m in self.matches if m.category == "must_have"):
                raise ValueError("unknown must-have match cannot receive a definitive score")
            expected_rubric = sum(by_id[i].verified_credit for i in required)/len(required)
            if len(self.components) != 2:
                raise ValueError("score uses exactly two documented components")
            by_basis = {c.basis:c for c in self.components}
            if set(by_basis) != {"deterministic","verified_rubric"}:
                raise ValueError("score component bases must be distinct")
            if abs(by_basis["deterministic"].weight - 0.6)>1e-9 or abs(by_basis["verified_rubric"].weight-0.4)>1e-9:
                raise ValueError("score weights must match documented 60/40 policy")
            if abs(by_basis["deterministic"].value-self.must_have_coverage.fraction)>1e-9 or abs(by_basis["verified_rubric"].value-expected_rubric)>1e-9:
                raise ValueError("score components must reconcile with coverage and required rubric")
            if not self.candidate_view_id or not self.job_view_id or any(e.view_id != self.candidate_view_id for i in required for e in by_id[i].evidence):
                raise ValueError("score evidence must identify the canonical source view")
            if abs(sum(c.weight for c in self.components) - 1) > 1e-9:
                raise ValueError("score component weights must sum to one")
            if abs(self.score - 100 * sum(c.value * c.weight for c in self.components)) > 1e-7:
                raise ValueError("score must reconcile with components")
        return self
