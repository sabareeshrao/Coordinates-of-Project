"""Independent scripted judge test double; no measured quality or human scores."""
from .contracts import Units
from .rubric import CRITERIA


class IndependentOfflineJudge:
    def complete(self,request,spec,timeout):
        from .providers import TransportResponse
        if request.role!="judge" or request.judge_protocol!="independent_v1":
            raise ValueError("judge-only scripted transport")
        # Deliberately varied deterministic test signals, not a quality model.
        # They use blind body content only, never writer-round/critic/lesson metadata.
        quote=request.draft.claims[0].text[:140].rstrip()
        count=len(request.draft.claims)
        anchor=5+min(2,count)
        scores=dict(zip(CRITERIA,(anchor,anchor-1,7,anchor,8),strict=True))
        ids=[c.evidence_id for c in request.draft.claims[0].citations]
        notes=[{"criterion":criterion,"rationale":
            "Scripted criterion rationale for regression only; factual quality is not independently measured.",
            "quote":quote,"missing_requirement":request.task.must_cover[-1] if criterion=="completeness" else "",
            "evidence_ids":ids if criterion in ("correctness","evidence") else [],
            "evidence_status":"candidate_support" if criterion in ("correctness","evidence") else "unassessable"}
            for criterion in CRITERIA]
        return TransportResponse({"scores":scores,
            "rationale":"Independent scripted judge fixture; scores exercise the evaluation plumbing and are not measured grades.",
            "notes":notes},Units(input_tokens=110,output_tokens=90))
