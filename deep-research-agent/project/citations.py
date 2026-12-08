"""Deterministic source grounding and conservative report checks."""
import re
from collections import Counter
from urllib.parse import urlsplit
from models import Finding
from services import canonical_url


CITATION = re.compile(r"\[(\d+)\]")


def normalize(text):
    return " ".join(text.split())


def grounded_findings(extraction, sources, sub_question):
    by_url = {r["url"]: r for r in sources}
    findings = []
    for item in extraction.findings:
        url = canonical_url(item.url)
        source = by_url.get(url)
        snippet = item.snippet.strip()
        if not source or len(snippet) < 20 or normalize(snippet) not in normalize(source["text"]):
            continue
        finding = Finding(sub_question=sub_question, claim=item.claim.strip(), url=url, snippet=snippet)
        if finding.claim:
            findings.append({**finding.model_dump(), "title": source["title"]})
    return findings


def number_sources(findings):
    """Number unique URLs in stable order and cap globally at two per hostname."""
    grouped = {}
    for f in sorted(findings, key=lambda x: (x["url"], x["claim"], x["snippet"])):
        grouped.setdefault(f["url"], []).append(f)
    result, counts = {}, Counter()
    for url, items in grouped.items():
        host = urlsplit(url).hostname.removeprefix("www.")
        if counts[host] >= 2:
            continue
        counts[host] += 1
        evidence = list({(x["claim"], x["snippet"]): {"claim": x["claim"], "snippet": x["snippet"]} for x in items}.values())
        result[str(len(result) + 1)] = {"url": url, "title": items[0]["title"], "evidence": evidence}
    return result


def report_sentences(report):
    """Conservative sentence heuristic; excludes headings, blank lines and Sources."""
    body = re.split(r"(?im)^\s*#{1,6}\s+sources\s*$", report, maxsplit=1)[0]
    sentences = []
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^\s*(?:[-*]\s+|\d+\.\s+)", "", line)
        sentences.extend(s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", line) if s.strip())
    return sentences


def inspect_report(report, sources, factual_indices=None):
    sentences = report_sentences(report)
    indices = set(range(len(sentences))) if factual_indices is None else set(factual_indices)
    errors = []
    if not sentences or not sources:
        errors.append("No report sentences or grounded sources")
    if re.search(r"(?im)^\s*#{1,6}\s+sources\s*$", report):
        errors.append("The draft must not contain a Sources section; code generates it")
    if re.search(r"https?://|<[^>]*>|\]\s*\(|^\s*\[[^\]]+\]:", report, re.I | re.M):
        errors.append("Use only numbered citations, not raw links or HTML in the draft")
    for heading in ("summary", "key findings"):
        if not re.search(r"(?im)^\s*#{1,6}\s+" + heading + r"\s*$", report):
            errors.append("Missing " + heading + " section")
    word_count = len(re.findall(r"\b[\w'-]+\b", CITATION.sub("", report)))
    if not 600 <= word_count <= 1000:
        errors.append(f"Report must contain 600–1000 words; found {word_count}")
    all_refs = CITATION.findall(report)
    broken = [ref for ref in all_refs if ref not in sources]
    if broken:
        errors.append("Unknown citation numbers: " + ", ".join(sorted(set(broken))))
    factual = [(i, sentences[i]) for i in sorted(indices) if 0 <= i < len(sentences)]
    cited = [(i, s, CITATION.findall(s)) for i, s in factual if CITATION.findall(s)]
    if not factual:
        errors.append("No factual sentences identified")
    if len(cited) != len(factual):
        errors.append("Uncited factual sentences: " + ", ".join(str(i + 1) for i, s in factual if not CITATION.search(s)))
    if not re.search(r"(?im)^\s*#{1,6}\s+what we (?:don't|don’t|do not) know\b", report):
        errors.append("Missing What we don't know section")
    for paragraph in re.split(r"\n\s*\n", report):
        ps = report_sentences(paragraph)
        if any(sentences[i] in ps for i, _ in factual) and not CITATION.search(paragraph):
            errors.append("Uncited factual paragraph")
    return errors, cited, {
        "citation_coverage": len(cited) / len(factual) if factual else None,
        "broken_citation_rate": len(broken) / len(all_refs) if all_refs else None,
        "factual_sentences": len(factual),
        "source_count": len(sources),
        "word_count": word_count,
    }


def render_sources(sources):
    def plain_title(text):
        return re.sub(r"[\[\]<>()*_!`\\\x00-\x1f]", " ", text).strip()
    return "\n\n## Sources\n" + "\n".join(f"- [{n}] {plain_title(s['title'])} — {s['url']}" for n, s in sources.items())
