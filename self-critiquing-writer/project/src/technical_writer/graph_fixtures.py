"""Batch 03 scripted transports; independent of the pinned Batch 02 probe.

Scores deliberately exercise paths and are NOT measurements of writing quality.
The supplemental excerpts are author-written, not quotations from retrieved pages.
"""
from __future__ import annotations

import json

from .contracts import Units
from .evidence import make_evidence, validate_query
from .fixtures import model_fixture, search_fixture
from .registry import ROOT, load_pinned_registry, sha256

GRAPH_CORPUS_SHA256 = "8c7be65fdff08fd6a1e6d5b1e1c8133cd7b701ea4a30ae33f454891693a5b2b9"


def load_graph_corpus():
    raw = (ROOT / "evals/graph-corpus.jsonl").read_bytes()
    if sha256(raw) != GRAPH_CORPUS_SHA256:
        raise ValueError("unreviewed graph fixture corpus")
    registry = load_pinned_registry()
    rows = tuple(json.loads(line) for line in raw.splitlines())
    if tuple(r["task_id"] for r in rows) != tuple(registry):
        raise ValueError("graph fixture task alignment")
    for row in rows:
        if set(row) != {"task_id", "url", "title", "excerpt"}:
            raise ValueError("invalid fixture row")
        make_evidence(registry[row["task_id"]], "technical documentation",
                      row["url"], row["title"], row["excerpt"], "scripted_fixture")
    return rows


class GraphOfflineSearch:
    def search(self, request, timeout):
        from .providers import TransportResponse
        validate_query(request.query)
        if request.round == 0:
            payload = search_fixture(request.task, request.query, request.max_results)
        else:
            payload = {"results": [{"url": r["url"], "title": r["title"], "content": r["excerpt"]}
                                   for r in load_graph_corpus() if r["task_id"] == request.task.id]}
        return TransportResponse(payload, Units(search_credits=1))


class GraphOfflineModels:
    def complete(self, request, spec, timeout):
        from .providers import TransportResponse
        role = request.role
        value = model_fixture(request)
        if role == "critic":
            # Three deliberate routes: threshold, plateau, deterioration.
            variant = (int(request.task.id[1:]) - 1) % 3
            score = (6, (8, 6, 5)[variant])[int(request.round > 0)]
            value["scores"] = {key: score for key in value["scores"]}
            if score >= 8:
                value["issues"] = []
                value["search_queries"] = []
            else:
                value["search_queries"] = [request.task.must_cover[0]] if request.max_queries else []
        if role == "revisor":
            claims = [c.model_dump(mode="json") for c in request.draft.claims]
            for record in request.evidence:
                if record.evidence_id in request.new_evidence_ids:
                    claims.append({"text": record.excerpt, "citations": [
                        {"evidence_id": record.evidence_id, "quote": record.excerpt}]})
            value = {"draft": {"title": request.draft.title, "claims": claims},
                     "changes": [{"issue_id": issue.id,
                                  "description": "Scripted supplement added; resolution is not independently verified."
                                  if request.new_evidence_ids else "Scripted example retains prior evidence; issue remains unresolved."}
                                 for issue in request.critique.issues]}
        return TransportResponse(value, Units(input_tokens=100, output_tokens=40))
