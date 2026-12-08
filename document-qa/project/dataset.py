"""Validate the pre-authored evaluation set against available PDF page counts."""
from collections import Counter
import json
from pypdf import PdfReader
from schemas import Question


def load_questions(path, data=None):
    rows = [Question.model_validate_json(line) for line in path.read_text().splitlines() if line.strip()]
    if len(rows) != 30 or len({q.id for q in rows}) != 30 or Counter(q.type for q in rows) != {"answerable":20,"multi":5,"unanswerable":5}:
        raise ValueError("Expected 20 direct, five multi, five unanswerable questions")
    counts = {p.name:len(PdfReader(p).pages) for p in data.glob("*.pdf")} if data else {}
    for q in rows:
        expected = {"answerable":1,"multi":2,"unanswerable":0}[q.type]
        if len({(g.file,g.page) for g in q.gold}) != expected:
            raise ValueError(f"Bad gold page count for {q.id}")
        if data and any(g.page > counts.get(g.file,0) for g in q.gold):
            raise ValueError(f"Invalid gold page for {q.id}")
    return rows
