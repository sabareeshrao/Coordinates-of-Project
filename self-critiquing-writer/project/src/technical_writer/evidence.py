"""Public-source boundaries, untrusted candidate evidence and exact attribution."""

from __future__ import annotations
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from .contracts import Citation, Draft, Evidence, Task, digest, checked_text

class GroundingError(ValueError):
    """Safe validation error; never echo untrusted source text."""


# Narrow defence in depth, not a comprehensive PII detector or sandbox.
_UNSAFE = re.compile(
    r"(?i)(?:ignore\s+(?:all\s+|previous\s+|prior\s+|system\s+)*instructions|"
    r"system\s+prompt|reveal\s+(?:the\s+)?(?:secret|key|password)|"
    r"(?:api[_ -]?key|password|secret|token)\s*[:=]|"
    r"sk-[a-z0-9_-]{12,}|tvly-[a-z0-9_-]{12,}|"
    r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"\b(?:10\.|127\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.)\d+\.|"
    r"<\s*/?\s*(?:script|system|iframe|object|embed|img)\b)"
)

def safe_content(text: str) -> bool:
    return not _UNSAFE.search(text)


def safe_draft_text(text: str) -> bool:
    # All clickable source attribution is generated from the registry, not
    # model-supplied URLs, raw markup, or fake numeric citation markers.
    return safe_content(text) and not re.search(r"(?i)https?://|www\.|<\s*/?\s*[a-z][^>]*>|\[\d+\]|\]\s*\(", text)


def validate_query(query: str) -> str:
    try:
        checked_text(query, 240, 4)
    except ValueError:
        raise GroundingError("invalid search query length or character") from None
    if not safe_content(query) or re.search(r"(?i)https?://|www\.|file:|ftp:|\b(?:site|inurl|filetype):|[<>\\]", query):
        raise GroundingError("search query violates public-topic scope")
    return query


def canonical_url(url: str, task: Task) -> str:
    if not isinstance(url, str) or not 1 <= len(url) <= 2048 or any(ord(c) <= 32 or ord(c) >= 127 for c in url):
        raise GroundingError("invalid source URL")
    # Disallow encoded characters in path (including encoded slash/dot/backslash),
    # ambiguous duplicate separators and dot segments; do not fetch redirects.
    try:
        parsed = urlsplit(url)
        host = parsed.hostname
        port = parsed.port
    except ValueError:
        raise GroundingError("malformed source URL") from None
    path = parsed.path or "/"
    if (parsed.scheme.lower() != "https" or not host or host not in task.allowed_domains or
        parsed.username is not None or parsed.password is not None or port is not None or
        parsed.netloc.lower() != host or "%" in path or "\\" in path or "//" in path or
        any(part in (".", "..") for part in path.split("/"))):
        raise GroundingError("source URL not within approved HTTPS domain/path")
    if host == "github.com" and not (
        path.startswith("/facebookresearch/faiss/") or path.startswith("/pgvector/pgvector/")
    ):
        raise GroundingError("GitHub path outside approved source repositories")
    try:
        pairs = parse_qsl(parsed.query, keep_blank_values=True, strict_parsing=True, max_num_fields=20) if parsed.query else []
    except ValueError:
        raise GroundingError("invalid source query string") from None
    # Do not retain arbitrary query values which can encode redirects, tokens or identity.
    if any(not re.fullmatch(r"(?i)(?:utm_[a-z0-9_]+|gclid|fbclid)", k) for k, _ in pairs):
        raise GroundingError("non-tracking query parameter not approved")
    # Fragments and known tracking parameters do not affect source identity.
    return urlunsplit(("https", host, path, "", ""))


def make_evidence(task: Task, query: str, url: str, title: str, excerpt: str, origin: str) -> Evidence:
    query = validate_query(query)
    url = canonical_url(url, task)
    if not isinstance(title, str) or not isinstance(excerpt, str):
        raise GroundingError("malformed source fields")
    title, excerpt = title.strip(), excerpt.strip()
    if not safe_content(title) or not safe_content(excerpt):
        raise GroundingError("unsafe candidate source content")
    try:
        return Evidence(source_id="S-" + digest(url),
            evidence_id="E-" + digest({"url": url, "excerpt": excerpt, "origin": origin}),
            url=url, title=title, excerpt=excerpt, origin=origin, task_id=task.id,
            query_digest=digest(query))
    except ValueError:
        raise GroundingError("invalid source fields") from None


class EvidenceRegistry:
    """Run scoped, one immutable identity per unique URL/excerpt provenance."""

    def __init__(self, task: Task, origin: str):
        self.task = task
        self.origin = origin
        self._items: dict[str, Evidence] = {}

    def add(self, record: Evidence) -> bool:
        if record.task_id != self.task.id or record.origin != self.origin:
            raise GroundingError("evidence has wrong task or provenance")
        if canonical_url(record.url, self.task) != record.url or not safe_content(record.title) or not safe_content(record.excerpt):
            raise GroundingError("unsafe or noncanonical evidence")
        if record.evidence_id in self._items:
            # A second query may retrieve the same excerpt; first provenance retained.
            existing = self._items[record.evidence_id]
            if (record.url, record.excerpt, record.origin) != (existing.url, existing.excerpt, existing.origin):
                raise GroundingError("evidence identity collision")
            return False
        if len(self._items) >= 60:
            raise GroundingError("evidence registry limit")
        self._items[record.evidence_id] = record
        return True

    @property
    def records(self) -> tuple[Evidence, ...]:
        return tuple(self._items.values())

    def lookup(self, citation: Citation) -> Evidence:
        record = self._items.get(citation.evidence_id)
        if record is None:
            raise GroundingError("unknown or missing evidence ID")
        if citation.quote not in record.excerpt:
            raise GroundingError("citation quote not in retrieved excerpt")
        return record

    def validate_draft(self, draft: Draft, max_words: int = 700) -> None:
        if draft.task_id != self.task.id or draft.word_count > max_words:
            raise GroundingError("draft has wrong task or exceeds word limit")
        if not safe_draft_text(draft.title):
            raise GroundingError("unsafe draft title")
        for claim in draft.claims:
            if not safe_draft_text(claim.text):
                raise GroundingError("unsafe draft content")
            if not claim.citations:
                raise GroundingError("claim lacks candidate evidence")
            for citation in claim.citations:
                self.lookup(citation)

    def attribution(self, draft: Draft) -> tuple[dict, ...]:
        self.validate_draft(draft)
        rows = []
        index = {}
        for claim_number, claim in enumerate(draft.claims, 1):
            for citation in claim.citations:
                source = self.lookup(citation)
                if source.source_id not in index:
                    index[source.source_id] = len(index) + 1
                rows.append({"claim": claim_number, "reference": index[source.source_id],
                    "source_id": source.source_id, "evidence_id": source.evidence_id,
                    "url": source.url, "title": source.title, "quote": citation.quote,
                    "origin": source.origin, "verification": "retrieved_excerpt_match_only"})
        return tuple(rows)
