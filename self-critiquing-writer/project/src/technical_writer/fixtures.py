"""Deterministic, author-written fixtures. These are NOT fetched documentation."""
from __future__ import annotations

import json
from .registry import ROOT, sha256, load_pinned_registry
from .prompts import RoleRequest
from .evidence import make_evidence, validate_query

CORPUS_SHA256 = "ee7cd5d097aa322a2a62d28db7e4182dcd066f78ab325435f3661c91d840ef11"
SCORES = {"correctness":6,"completeness":6,"clarity":6,"evidence":6,"concision":6}

def load_corpus():
    raw=(ROOT/"evals/corpus.jsonl").read_bytes()
    if len(raw)>32_000 or sha256(raw)!=CORPUS_SHA256:
        raise ValueError("unreviewed fixture corpus")
    rows=[json.loads(line) for line in raw.splitlines()]
    registry=load_pinned_registry()
    if [r["task_id"] for r in rows]!=list(registry):
        raise ValueError("fixture corpus task alignment")
    for row in rows:
        if set(row)!={"task_id","url","title","excerpt"}:
            raise ValueError("invalid fixture row fields")
        make_evidence(registry[row["task_id"]],"technical documentation",row["url"],row["title"],row["excerpt"],"scripted_fixture")
    return tuple(rows)

def search_fixture(task, query, max_results):
    # Deterministic task-scoped corpus; not a real ranking system.
    validate_query(query)
    return {"results":[{"url":r["url"],"title":r["title"],"content":r["excerpt"]} for r in load_corpus() if r["task_id"]==task.id][:max_results],
            "usage":{"credits":1}}

def model_fixture(request: RoleRequest):
    source=request.evidence[0] if request.evidence else None
    def draft():
        if source is None:
            raise ValueError("fixture requires evidence")
        claim={"text":source.excerpt,"citations":[{"evidence_id":source.evidence_id,"quote":source.excerpt}]}
        return {"title":"Scripted technical writing example","claims":[claim]}
    if request.role=="actor":
        return draft()
    if request.role=="critic":
        # Deliberately incomplete fixed example for testing routes, not a quality measurement.
        return {"scores":dict(SCORES), "issues":[{"criterion":"completeness",
                "quote":request.draft.claims[0].text[:180], "explanation":"Scripted missing-detail example.",
                "proposed_fix":"Explain the specified requirement with candidate evidence.",
                "missing_requirement":request.task.must_cover[0]}],
                "search_queries":["technical documentation trade-offs"] if request.max_queries else []}
    if request.role=="revisor":
        return {"draft":draft(),"changes":[{"issue_id":i.id,"description":"Scripted change record; not an evaluated improvement."} for i in request.critique.issues]}
    if request.role=="judge":
        return {"scores":dict(SCORES),"rationale":"Scripted independent-judge wire fixture, not a quality rating."}
    return {"lessons":[{"rule":"Explain technical trade-offs against the stated audience requirements.","issue_ids":[request.critique.issues[0].id]}]} if request.critique.issues else {"lessons":[]}
