"""Local-only redaction and a fail-closed, fixture-only provider approval boundary."""
from dataclasses import dataclass, field
import hashlib
import json
from pathlib import Path
import re

from documents import extract_document, normalize_text
from schemas import ContactInfo

ROOT = Path(__file__).resolve().parent
EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}\b")
URL = re.compile(r"(?i)\b(?:https?://|www\.|linkedin\.com/|github\.com/)\S+")
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d(). \-]{7,25}\d)(?!\w)")
ADDRESS = re.compile(r"(?i)\b\d{1,6}\s+[\w .'-]+?\s+(?:street|st\.?|avenue|ave\.?|road|rd\.?|lane|ln\.?|drive|dr\.?|boulevard|blvd\.?)\b[^\n|;,]*")
SENSITIVE_LINE = re.compile(r"(?i)^\s*(?:name|full name|candidate name|email|e-mail|phone|telephone|mobile|address|location|contact|linkedin|github|website|photo|photograph|headshot|pronouns?|gender|sex|date of birth|dob|age|marital status|race|ethnicity|nationality|religion|disability|sexual orientation|citizenship)\s*[:=]\s*(.*)$")
PRONOUN = re.compile(r"(?i)\b(?:he|she|him|her|his|hers|himself|herself)\b")
GRAD_YEAR = re.compile(r"\b(?:19\d{2}|20\d{2})\b")
NAME_LIKE = re.compile(r"^[A-Z][a-z]+(?:[-'][A-Z]?[a-z]+)?(?:\s+[A-Z][a-z]+(?:[-'][A-Z]?[a-z]+)?){1,3}$")
ROLE_WORDS = {"developer","engineer","analyst","manager","designer","consultant","specialist","architect",
              "scientist","lead","director","resume","curriculum","profile","developer","assistant","student","intern",
              "researcher","teacher","officer","administrator","technician","accountant","nurse","writer"}

@dataclass(frozen=True)
class Redaction:
    text: str = field(repr=False)
    contacts: ContactInfo = field(repr=False)
    removed: tuple[str,...] = ()

def redact_local(document_id: str, text: str) -> Redaction:
    """Best-effort local preview, NOT a certification that arbitrary text is anonymous."""
    lines = normalize_text(text).splitlines()
    captured = {"name":None,"email":None,"phone":None,"location":None,"links":[]}
    removed = set()
    names = []
    if lines and NAME_LIKE.fullmatch(lines[0]) and not ROLE_WORDS.intersection(lines[0].casefold().split()):
        names.append(lines[0])
        captured["name"] = lines[0]
        lines[0] = "[name removed]"
        removed.add("name")
    for line in lines:
        match = SENSITIVE_LINE.match(line)
        if match and line.split(":",1)[0].split("=",1)[0].strip().casefold() in {"name","full name","candidate name"}:
            if match[1].strip():
                names.append(match[1].strip())
                captured["name"] = captured["name"] or match[1].strip()
    clean = []
    education_context = False
    for line in lines:
        # Collect local contact details without carrying the original text into logs.
        for email in EMAIL.findall(line):
            captured["email"] = captured["email"] or email
        for url in URL.findall(line):
            captured["links"].append(url)
        if (address := ADDRESS.search(line)):
            captured["location"] = captured["location"] or address.group()
        def phone_replace(match):
            value = match.group()
            digits = re.sub(r"\D", "", value)
            # Do not interpret ISO dates/year-range evidence as phone numbers.
            work_date = re.search(r"\b(?:19|20)\d{2}[-/]\d{1,2}(?:[-/]\d{1,2})?\b", value)
            year_range = re.search(r"\b(?:19|20)\d{2}\s*-\s*(?:19|20)\d{2}\b", value)
            if 10 <= len(digits) <= 15 and not work_date and not year_range:
                captured["phone"] = captured["phone"] or value
                removed.add("phone")
                return "[phone removed]"
            return value
        line = PHONE.sub(phone_replace, line)
        explicit = SENSITIVE_LINE.match(line)
        if explicit:
            label = re.split(r"[:=]", line, maxsplit=1)[0].strip().casefold()
            if label in {"address","location"}:
                captured["location"] = captured["location"] or explicit[1]
            removed.add("contact_or_identity_line")
            continue
        for pattern, code in ((EMAIL,"email"),(URL,"link"),(ADDRESS,"address")):
            line, count = pattern.subn(f"[{code} removed]", line)
            if count:
                removed.add(code)
        for name in names:
            line, count = re.subn(r"(?<!\w)" + re.escape(name) + r"(?!\w)", "[name removed]", line, flags=re.I)
            if count:
                removed.add("name")
        line, count = PRONOUN.subn("[pronoun]", line)
        if count:
            removed.add("gendered_pronoun")
        if re.match(r"(?i)^\s*(?:education|academic background|academic qualifications)\b", line):
            education_context = True
        elif re.match(r"(?i)^\s*(?:experience|work history|employment|skills|certifications|projects|responsibilities)\b", line):
            education_context = False
        if education_context or re.search(r"(?i)\b(?:graduated|graduation|class of)\b",line):
            line, count = GRAD_YEAR.subn("[year removed]", line)
            if count:
                removed.add("graduation_year")
        clean.append(line)
    captured["links"] = list(dict.fromkeys(captured["links"])) or None
    return Redaction("\n".join(clean), ContactInfo(document_id=document_id, **captured), tuple(sorted(removed)))

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

@dataclass(frozen=True)
class ApprovedView:
    document_id: str
    kind: str
    view_id: str
    source_sha256: str
    text: str = field(repr=False)

class FixtureRegistry:
    """Authorize only exact authored synthetic artifacts whose text agrees with the tracked corpus."""
    def __init__(self, corpus_path=ROOT / "fixtures/corpus.json", manifest_path=ROOT / "evals/fixture_manifest.json"):
        corpus_bytes = Path(corpus_path).read_bytes()
        corpus = json.loads(corpus_bytes)
        manifest = json.loads(Path(manifest_path).read_text())
        if digest(corpus_bytes) != manifest["source_sha256"]:
            raise ValueError("fixture registry source integrity failure")
        records = corpus["resumes"] + corpus["job_descriptions"]
        self.records = {r["id"]: r for r in records if r["synthetic"] is True}
        self.entries = {e["id"]: e for e in manifest["files"]}
        self.by_hash = {e["sha256"]: e for e in self.entries.values()}
        if len(self.records) != len(records) or set(self.records) != set(self.entries) or len(self.by_hash)!=len(self.entries):
            raise ValueError("fixture registry identifier integrity failure")

    def lookup(self, filename, data):
        item = self.by_hash.get(digest(data))
        return item if item and Path(filename).suffix.casefold() == Path(item["file"]).suffix else None

    def expected_view(self, doc_id):
        record = self.records[doc_id]
        item = self.entries[doc_id]
        text = normalize_text("\n".join(record["known_text"]))
        safe = redact_local(doc_id, text).text
        view_id = "VIEW-" + digest((doc_id+"\0"+safe).encode()).upper()
        kind = "candidate" if doc_id.startswith("R") else "job"
        return ApprovedView(doc_id, kind, view_id, item["sha256"], safe)

    def verify(self, view):
        # All fields, including the exact redacted text, must agree. This cannot be used
        # to approve arbitrary/private uploads simply by setting a caller-supplied boolean.
        try:
            return view == self.expected_view(view.document_id)
        except (KeyError, AttributeError):
            return False

@dataclass(frozen=True)
class PreparedDocument:
    status: str
    document_id: str
    flags: tuple[str,...]
    preview: str = field(default="", repr=False)
    contact: ContactInfo | None = field(default=None, repr=False)
    approved: ApprovedView | None = field(default=None, repr=False)

def prepare_document(filename: str, data: bytes, registry=None):
    registry = registry or FixtureRegistry()
    result = extract_document(filename,data)
    if result.status == "failed":
        # Reject oversized/malformed input before hashing or carrying any identifier.
        return PreparedDocument("failed","LOCAL-REJECTED",result.flags)
    item = registry.lookup(filename,data)
    doc_id = item["id"] if item else ("LOCAL-"+digest(data)[:16].upper())
    redacted = redact_local(doc_id,result.text)
    flags = result.flags + redacted.removed
    if result.status != "ready":
        return PreparedDocument("flagged",doc_id,flags,redacted.text,redacted.contacts)
    if item is None:
        return PreparedDocument("flagged",doc_id,flags+("private_review_required",),redacted.text,redacted.contacts)
    expected = registry.expected_view(doc_id)
    expected_raw = normalize_text("\n".join(registry.records[doc_id]["known_text"]))
    if result.text != expected_raw or redacted.text != expected.text:
        return PreparedDocument("flagged",doc_id,flags+("fixture_text_mismatch",),redacted.text,redacted.contacts)
    return PreparedDocument("ready",doc_id,flags,redacted.text,redacted.contacts,expected)
