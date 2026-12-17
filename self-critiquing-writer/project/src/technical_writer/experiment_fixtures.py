"""Explicit scripted four-round trajectories, shared by normal and forced arms.

No claim of model performance. Later rounds use existing evidence and real
validated revision calls; needlessly repeating a search would hit the novelty guard.
"""
from .contracts import Units
from .fixtures import model_fixture
from .graph_fixtures import GraphOfflineModels

TRAJECTORIES = ((6, 8, 7, 8), (6, 6, 7, 8), (6, 5, 6, 7))


class ExperimentOfflineModels(GraphOfflineModels):
    def complete(self, request, spec, timeout):
        from .providers import TransportResponse
        response = super().complete(request, spec, timeout)
        value = response.payload
        if request.role == "critic":
            # Keep a grounded residual issue even at a threshold score.
            # Same request/response rule in both arms, not a forced-arm advantage.
            value = model_fixture(request)
            value["issues"][0]["quote"] = value["issues"][0]["quote"].rstrip()
            score = TRAJECTORIES[(int(request.task.id[1:]) - 1) % 3][request.round]
            value["scores"] = dict.fromkeys(value["scores"], score)
            value["search_queries"] = [request.task.must_cover[0]] if request.round == 0 and request.max_queries else []
        elif request.role == "revisor" and request.round >= 2:
            # A real rewrite against previously cited evidence; fixture not a factual grade.
            first = value["draft"]["claims"][0]
            first["text"] = ("Candidate evidence describes: " if request.round == 2
                             else "The candidate source states: ") + first["citations"][0]["quote"]
            value["changes"] = [{"issue_id": i.id, "description":
                "Rephrased the cited excerpt; scripted residual limitation remains."}
                for i in request.critique.issues]
        return TransportResponse(value, Units(input_tokens=100, output_tokens=40))
