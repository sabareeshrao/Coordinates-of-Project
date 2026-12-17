"""Deterministic keyword-to-business-definition retrieval."""

import re
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict

from contracts import Catalog, GlossaryMatch
from db import ROOT

DEFAULT_GLOSSARY = ROOT / "glossary.yaml"


class GlossaryTerm(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    id: str
    term: str
    keywords: list[str]
    definition: str
    columns: list[str]


class GlossaryDocument(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    version: int
    terms: list[GlossaryTerm]


def tokens(text: str) -> tuple[str, ...]:
    """Case-folded Unicode words; no fuzzy substring matches."""
    return tuple(re.findall(r"[^\W_]+", text.casefold(), flags=re.UNICODE))


def load_glossary(path: Path = DEFAULT_GLOSSARY) -> list[GlossaryTerm]:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError("Invalid glossary YAML") from exc
    document = GlossaryDocument.model_validate(raw)
    if document.version != 1 or len(document.terms) < 8:
        raise ValueError("Unsupported glossary version or insufficient terms")
    ids: set[str] = set()
    aliases: dict[tuple[str, ...], str] = {}
    for term in document.terms:
        if not term.id.strip() or term.id in ids or not term.term.strip() or not term.definition.strip():
            raise ValueError("Blank or duplicate glossary identity")
        if not term.keywords or not term.columns:
            raise ValueError(f"Incomplete glossary definition: {term.id}")
        ids.add(term.id)
        for phrase in term.keywords:
            key = tokens(phrase)
            if not key or key in aliases:
                raise ValueError("Empty or duplicate normalized glossary keyword")
            aliases[key] = term.id
    return document.terms


def verify_glossary_columns(terms: list[GlossaryTerm], catalog: Catalog) -> None:
    """Reject semantic definitions referencing an unavailable or forbidden column."""
    allowed = {f"{t['name']}.{c['name']}" for t in catalog["tables"] for c in t["columns"]}
    for term in terms:
        if set(term.columns) - allowed:
            raise ValueError(f"Unapproved glossary column reference in {term.id}")


def match_glossary(question: str, terms: list[GlossaryTerm]) -> list[GlossaryMatch]:
    """Prefer the longest overlapping phrase; emit each matched definition once.

    Separate mentions can retrieve multiple definitions, e.g. customer country
    and billing country. Matching is lexical, not semantic inference.
    """
    words = tokens(question)
    candidates: list[tuple[int, int, int, str]] = []
    for term_index, term in enumerate(terms):
        for phrase in term.keywords:
            key = tokens(phrase)
            for start in range(len(words) - len(key) + 1):
                if words[start:start + len(key)] == key:
                    candidates.append((start, start + len(key), term_index, phrase))
    occupied: set[int] = set()
    accepted = []
    for start, end, index, phrase in sorted(candidates, key=lambda item: (-(item[1] - item[0]), item[0], item[2], item[3])):
        positions = set(range(start, end))
        if occupied & positions:
            continue
        occupied.update(positions)
        accepted.append((start, end, index, phrase))
    matches: dict[int, GlossaryMatch] = {}
    for _, _, index, phrase in sorted(accepted):
        term = terms[index]
        match = matches.setdefault(index, {
            "id": term.id, "term": term.term, "definition": term.definition,
            "columns": list(term.columns), "matched_phrases": [],
        })
        if phrase not in match["matched_phrases"]:
            match["matched_phrases"].append(phrase)
    return list(matches.values())
