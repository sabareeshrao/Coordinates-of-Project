"""Independently authored, inspectable fixture-review policy, not human ratings.

Each acquisition run repeats two grounded writing-method defects across rounds.
Ten family rules and three cross-family rules yield thirteen useful distinct
reviewed rules without manufacturing padding or claiming learned model quality.
"""
from .graph_fixtures import GraphOfflineModels
from .contracts import Units
from .lesson_schema import Review

FAMILY_RULES = {
    "vector-indexes": "Compare vector index trade-offs against exact search on representative queries and report recall, latency and memory together.",
    "sql-indexes": "Explain index access patterns with representative query predicates and compare estimated versus actual plan measurements.",
    "transactions": "Illustrate transaction visibility with a concurrent example and explain isolation guarantees, retry scope and failure behavior.",
    "caching": "Describe cache hit and miss paths, then specify freshness limits, refill coordination and source failure behavior.",
    "messaging": "Explain message delivery and acknowledgment using a crash-and-retry scenario and describe how duplicate effects are prevented.",
    "resilience": "Explain timeouts and retries against a shared deadline and specify retry budgets, side effects and failure measurements.",
    "containers": "Distinguish startup, readiness and liveness behavior and illustrate consequences with a rollout failure scenario.",
    "model-eval": "Define precision and recall using a confusion matrix and report threshold trade-offs without leaking evaluation data.",
    "rag-retrieval": "Compare retrieval candidate generation and ranking stages, and report recall and relevance against a representative query set.",
    "observability": "Connect traces, metrics and logs to a concrete latency failure and explain sampling limitations and measurement context.",
}
GLOBAL_RULES = (
    "Include a concrete example for the stated audience and explain the expected behavior and failure case.",
    "Compare alternatives using the same representative workload and report measurement limitations rather than generalizing.",
    "State assumptions and cite candidate evidence for each material claim while qualifying uncertainty and limitations.",
)


def fixture_rules(task):
    return (FAMILY_RULES[task.family], GLOBAL_RULES[(int(task.id[1:])-1)%len(GLOBAL_RULES)])


def fixture_review(candidate):
    """Exact authored allowlist; no invented human reviewer or quality label."""
    if candidate.origin != "scripted_fixture":
        raise ValueError("fixture policy cannot review live content")
    if candidate.rule == FAMILY_RULES.get(candidate.family):
        return "family", Review(status="approved",reviewer="fixture_policy",
            reason="Reviewed authored family writing-method fixture.")
    if candidate.rule in GLOBAL_RULES:
        return "global", Review(status="approved",reviewer="fixture_policy",
            reason="Reviewed authored cross-family writing-method fixture.")
    return "family", Review()


class MemoryOfflineModels(GraphOfflineModels):
    def complete(self,request,spec,timeout):
        from .providers import TransportResponse
        response=super().complete(request,spec,timeout)
        value=response.payload
        if request.role=="critic":
            quote=request.draft.claims[0].text[:100].rstrip()
            rules=fixture_rules(request.task)
            value={"scores":dict.fromkeys(("correctness","completeness","clarity","evidence","concision"),6),
                "issues":[{"criterion":criterion,"quote":quote,
                           "explanation":"Scripted recurring writing-method gap, not a measured defect.",
                           "proposed_fix":rule,"missing_requirement":""}
                          for criterion,rule in zip(("completeness","clarity"),rules,strict=True)],
                "search_queries":[request.task.must_cover[0]] if request.max_queries else []}
        elif request.role=="lesson_extractor":
            value={"lessons":[{"rule":rule,"issue_ids":[issue.id]}
                             for rule,issue in zip(fixture_rules(request.task),request.critique.issues,strict=True)]}
        return TransportResponse(value,Units(input_tokens=100,output_tokens=40))
