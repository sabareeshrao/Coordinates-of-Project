"""Single application service wrapping the guarded graph, result frame and presenter."""

import logging
from time import perf_counter
from typing import Callable

from agent_graph import build_agent_graph
from api_models import QueryIssue, QueryResponse
from charts import render_chart
from draft_run import configured_db
from model_client import OpenAIDraftModel
from presenter import context_notes, present_result
from result_frame import to_result_frame

LOG = logging.getLogger(__name__)


class LazyProvider:
    """Allow deterministic clarification before initializing any external model."""
    def __init__(self):
        self.model = None

    def client(self):
        if self.model is None:
            self.model = OpenAIDraftModel()
        return self.model

    def select(self, messages):
        return self.client().select(messages)

    def generate(self, messages):
        return self.client().generate(messages)


def production_graph():
    return build_agent_graph(LazyProvider(), configured_db())


def error_response(code: str, message: str, attempts: int = 0, latency_ms: float = 0.0) -> QueryResponse:
    return QueryResponse(status="error", answer=message, attempts=attempts, latency_ms=latency_ms,
                         error=QueryIssue(code=code, message=message))


class QueryService:
    def __init__(self, graph_factory: Callable = production_graph):
        self.graph_factory = graph_factory

    def query(self, question: str) -> QueryResponse:
        start = perf_counter()

        def elapsed() -> float:
            return round((perf_counter() - start) * 1000, 2)

        attempts = 0
        try:
            state = self.graph_factory().invoke({"question": question})
            attempts = state.get("attempts", 0)
            status = state["status"]
            if status == "clarification_required" and state.get("clarifying_question"):
                return QueryResponse(status="clarification_required", answer="A clarification is needed before running SQL.",
                                     clarification=state["clarifying_question"], attempts=attempts, latency_ms=elapsed())
            if status == "policy_blocked":
                refusal = QueryIssue(code="policy_blocked", message="The query was blocked by the read-only analytics data policy.")
                return QueryResponse(status="refused", answer=refusal.message, refusal=refusal,
                                     attempts=attempts, latency_ms=elapsed())
            if status == "completed" and state.get("sql_validated") is True and state.get("validated_sql") == state.get("sql") and state.get("result") is not None:
                result = to_result_frame(state["result"])
                answer = present_result(result)
                chart = render_chart(result)
                return QueryResponse(status="completed", sql=state["validated_sql"], columns=result.columns,
                                     rows=result.rows, column_metadata=result.metadata, answer=answer, attempts=attempts,
                                     latency_ms=elapsed(), truncated=result.truncated, chart=chart, assumptions=context_notes(state))
            # Only fixed public messages; do not return provider exceptions,
            # raw graph state, failed SQL, or untrusted model reasoning.
            messages = {
                "context_error": "Verified Chinook context is unavailable.",
                "selection_error": "Table selection did not complete. Check provider and database configuration.",
                "generation_error": "SQL generation did not complete.",
                "validation_failed": "The query could not be safely validated after the allowed attempts.",
                "execution_failed": "Validated execution did not complete.",
            }
            if state.get("error_code") == "timeout":
                return error_response("timeout", "The query exceeded the SQLite execution deadline.", attempts, elapsed())
            return error_response(status if status in messages else "invalid_result",
                                  messages.get(status, "The graph did not return a validated result."), attempts, elapsed())
        except Exception as exc:
            LOG.warning("Query request failed (%s)", type(exc).__name__)
            return error_response("service_error", "The analytics service could not complete the request.",
                                  attempts if type(attempts) is int and 0 <= attempts <= 3 else 0, elapsed())
