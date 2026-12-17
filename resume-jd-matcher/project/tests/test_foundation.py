"""Deterministic Batch 1 checks; no provider, application extraction or scoring run."""
from copy import deepcopy
import json
from hashlib import sha256
from pathlib import Path

import pytest
from pydantic import ValidationError, TypeAdapter
from pypdf import PdfReader
from docx import Document

from generate_fixtures import generate
from fixtures.make_corpus import build
from schemas import Candidate, ContactInfo, JobSpec, PartialDate, Role, Evidence, RubricItem, Coverage, Experience, Scorecard
from verify_baseline import verify

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return json.loads((ROOT / "fixtures" / name).read_text())

def test_preserved_baseline():
    assert verify() == 6

def test_candidate_and_jds_conform():
    c = Candidate.model_validate(load("sample_candidate.json"))
    assert c.experience[0].start.precision == "month"
    assert c.experience[0].start.day is None
    assert c.education is None
    specs = TypeAdapter(list[JobSpec]).validate_python(load("sample_job_specs.json"))
    assert len(specs) == 2 and specs[1].min_relevant_years is None

def test_candidate_excludes_contact_data():
    data = load("sample_candidate.json")
    with pytest.raises(ValidationError):
        Candidate.model_validate(dict(data, email="fictional@example.invalid"))
    assert ContactInfo(document_id="R001").email is None

def test_unknown_is_not_zero():
    c = Candidate.model_validate(dict(load("sample_candidate.json"), skills=None, experience=None))
    assert c.skills is None and c.experience is None
    assert Experience(as_of=__import__("datetime").date(2026,12,16), total_years=None, relevant_years=None, uncertainty=["Unknown"]).total_years is None

@pytest.mark.parametrize("payload", [
    {"year":2024,"month":2,"day":30,"precision":"day"},
    {"year":2024,"month":13,"precision":"month"},
    {"year":2024,"day":1,"precision":"day"},
    {"year":2024,"month":5,"precision":"year"},
    {"year":2024,"month":4,"day":2,"precision":"month"},
    {"year":"2024","precision":"year"},
])
def test_malformed_dates_rejected(payload):
    with pytest.raises(ValidationError):
        PartialDate.model_validate(payload)

@pytest.mark.parametrize("change", [
    {"end_status":"ongoing"},
    {"end_status":"ended","end":None},
    {"end":{"year":2020,"precision":"year"}},
])
def test_invalid_role_rejected(change):
    record = load("sample_candidate.json")["experience"][0]
    with pytest.raises(ValidationError):
        Role.model_validate(dict(record, **change))

def test_ongoing_distinct_from_unknown():
    data = load("sample_candidate.json")["experience"][0]
    assert Role.model_validate(dict(data,end=None,end_status="ongoing")).end_status == "ongoing"
    assert Role.model_validate(dict(data,end=None,end_status="unknown")).end_status == "unknown"

def test_duplicate_requirements_rejected():
    job = load("sample_job_specs.json")[0]
    job["nice_to_have"].append(job["must_have"][0])
    with pytest.raises(ValidationError):
        JobSpec.model_validate(job)

def test_evidence_maintains_exact_quote_and_rejects_invalid_offsets():
    item = Evidence(document_id="R001", view_id="VIEW-R001", quote=" x ", start_offset=0, end_offset=3)
    assert item.quote == " x "
    for start, end in ((1,None), (1,2)):
        with pytest.raises(ValidationError):
            Evidence(document_id="R001", view_id="VIEW-R001", quote=" x ", start_offset=start,end_offset=end)

def test_no_credit_before_evidence_review():
    with pytest.raises(ValidationError):
        RubricItem(requirement_id="REQ-JD001-PY",model_status="met",evidence=[],verified_credit=1.0)
    with pytest.raises(ValidationError):
        RubricItem(requirement_id="REQ-JD001-PY",model_status="met",evidence=[],verification="verified")

def test_coverage_reconciles():
    assert Coverage(total=3,supported=2,unknown=1,fraction=None).fraction is None
    for vals in ((0,0,0,0.0),(2,2,1,None),(2,1,0,0.9)):
        with pytest.raises(ValidationError):
            Coverage(total=vals[0],supported=vals[1],unknown=vals[2],fraction=vals[3])

def test_pending_scorecard_no_score_or_hiring_decision():
    payload=(ROOT/"fixtures/sample_scorecard.json").read_text()
    card=Scorecard.model_validate_json(payload)
    assert card.score is None and card.processing.status == "pending"
    bad=card.model_copy(update={"score":90.0})
    with pytest.raises(ValidationError):
        Scorecard.model_validate_json(bad.model_dump_json())
    data=json.loads(payload)
    data["recommendation"]="Hire"
    with pytest.raises(ValidationError):
        Scorecard.model_validate_json(json.dumps(data))

def test_cross_document_evidence_rejected():
    payload = load("sample_scorecard.json")
    payload["rubric"] = [{"requirement_id":"REQ-JD001-PY","model_status":"met","evidence":[{"document_id":"R002","view_id":"V2","quote":"Python"}]}]
    with pytest.raises(ValidationError):
        Scorecard.model_validate_json(json.dumps(payload))

def test_corpus_reproducible_and_synthetic():
    corpus = load("corpus.json")
    assert corpus == build()
    resumes=corpus["resumes"]
    assert len(resumes) == 30 and len(corpus["job_descriptions"])==2
    assert len({r["id"] for r in resumes}) == 30
    assert all(r["synthetic"] for r in resumes + corpus["job_descriptions"])
    assert {r["format"] for r in resumes} == {"pdf","docx"}
    assert {r["layout"] for r in resumes} == {"plain","table","two-column","sparse","image-only"}

def test_fixture_bytes_and_known_text(tmp_path):
    expected=json.loads((ROOT/"evals/fixture_manifest.json").read_text())
    assert generate(tmp_path/"one") == expected
    assert generate(tmp_path/"two") == expected
    for item in expected["files"]:
        assert sha256((tmp_path/"one"/item["file"]).read_bytes()).hexdigest()==item["sha256"]
    records=load("corpus.json")["resumes"]
    for record in records:
        path=tmp_path/"one"/f"{record['id']}.{record['format']}"
        if record["format"] == "pdf":
            text="\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
        else:
            doc=Document(path)
            text="\n".join([p.text for p in doc.paragraphs]+[c.text for t in doc.tables for row in t.rows for c in row.cells])
        if record["layout"] == "image-only":
            assert not text.strip()
        else:
            normalized = " ".join(text.split())
            for token in record["expected_text_tokens"]:
                assert " ".join(token.split()) in normalized, record["id"]

def test_dependency_api_imports():
    import instructor, openai, rapidfuzz, yaml, pandas, scipy, streamlit, dotenv
    assert callable(instructor.from_provider)
    assert callable(openai.OpenAI)
    assert rapidfuzz.fuzz.ratio("Python", "Python") == 100
    assert callable(yaml.safe_load) and callable(pandas.DataFrame)
    assert callable(scipy.stats.spearmanr)
    assert callable(streamlit.file_uploader) and callable(dotenv.load_dotenv)
