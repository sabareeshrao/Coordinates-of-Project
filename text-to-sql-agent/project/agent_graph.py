"""Batch 3 guarded LangGraph: every execution is validated, all retries are bounded."""

from pathlib import Path

from langgraph.graph import END, START, StateGraph

from ambiguity import focused_clarification
from contracts import AgentState, DraftRequest
from db import DEFAULT_DB
from draft_graph import DraftNodes, proceed
from glossary import DEFAULT_GLOSSARY
from model_client import DraftModel
from safe_executor import ExecutionRejected, execute_safe, validate_candidate
from sql_policy import SQLRejected, safe_attempt

MAX_ATTEMPTS = 3


def event(state: AgentState, stage: str, outcome: str, code: str | None = None) -> list:
    """Record only stage, outcome, and fixed code, never SQL, prompts, or rows."""
    return [*state.get("attempt_trace", []),
            {"attempt": state["attempts"], "stage": stage, "outcome": outcome, "code": code}]


def failed(state: AgentState, exc: SQLRejected | ExecutionRejected, stage: str) -> AgentState:
    hard = exc.hard
    retryable = (not exc.hard if isinstance(exc, SQLRejected) else exc.retryable and not exc.hard)
    retry = retryable and state["attempts"] < MAX_ATTEMPTS
    message = str(exc)
    status = "policy_blocked" if hard else ("validation_failed" if stage == "validate" else "execution_failed")
    return {
        "status": status, "error_code": exc.code,
        "error": message if retry or hard or not retryable else "Correction exhausted: " + message,
        "validation_error": message if stage == "validate" else None,
        "database_error": message if stage == "execute" else None,
        "sql_validated": False, "validated_sql": None, "result": None,
        "retry_pending": retry,
        # Raw SQL is retained only internally for eligible correction, never in
        # terminal failures. Hard policy blocks have no candidate echo.
        "sql": state.get("sql") if retry else None,
        "reasoning": None,
        "final_attempt": "[SQL omitted: policy block]" if hard else safe_attempt(state.get("sql")),
        "attempt_trace": event(state, stage, "policy_blocked" if hard else ("retry" if retry else "failed"), exc.code),
    }


class GuardedNodes(DraftNodes):
    def prepare(self, state: AgentState) -> AgentState:
        prepared = super().prepare(state)
        if prepared["status"] != "in_progress":
            return prepared
        question = focused_clarification(prepared["question"])
        if question:
            return {**prepared, "status": "clarification_required", "needs_clarification": True,
                    "clarifying_question": question, "sql": None, "result": None}
        return prepared

    def generate(self, state: AgentState) -> AgentState:
        if state["attempts"] >= MAX_ATTEMPTS:
            return {"status": "generation_error", "error": "Correction attempt limit reached.",
                    "sql": None, "validated_sql": None, "sql_validated": False, "result": None,
                    "retry_pending": False}
        update = super().generate(state)
        merged = {**state, **update}
        status = update["status"]
        return {
            **update, "error": update.get("error"), "validation_error": None, "database_error": None,
            "error_code": None, "validated_sql": None, "sql_validated": False, "result": None,
            "retry_pending": False, "sql": update.get("sql"), "reasoning": update.get("reasoning"),
            "final_attempt": safe_attempt(update.get("sql")) if status == "draft_unvalidated" else state.get("final_attempt"),
            "attempt_trace": event(merged, "generate", status),
        }

    def validate(self, state: AgentState) -> AgentState:
        try:
            approved = validate_candidate(state["sql"], self.db_path, state["selected_tables"])
            return {"status": "in_progress", "validated_sql": approved.sql, "sql_validated": True,
                    "attempt_trace": event(state, "validate", "approved")}
        except (SQLRejected, ExecutionRejected) as exc:
            return failed(state, exc, "validate")

    def execute(self, state: AgentState) -> AgentState:
        # The workflow gate is necessary but not sufficient: execute_safe
        # independently revalidates the exact SQL against fresh actual metadata.
        if not state.get("sql_validated") or not state.get("validated_sql"):
            return failed(state, ExecutionRejected("unvalidated", "Execution requires validated SQL.", hard=True), "execute")
        try:
            result = execute_safe(state["validated_sql"], self.db_path, state["selected_tables"])
            return {"status": "completed", "sql": state["validated_sql"], "result": result,
                    "error": None, "error_code": None, "final_attempt": safe_attempt(state["validated_sql"]),
                    "attempt_trace": event(state, "execute", "completed")}
        except (SQLRejected, ExecutionRejected) as exc:
            return failed(state, exc, "execute")


def after_generation(state: AgentState) -> str:
    return "validate" if state["status"] == "draft_unvalidated" else "end"


def after_validation(state: AgentState) -> str:
    if state.get("sql_validated") and state["status"] == "in_progress":
        return "execute"
    return "retry" if state.get("retry_pending") and state["attempts"] < MAX_ATTEMPTS else "end"


def after_execution(state: AgentState) -> str:
    return "retry" if state.get("retry_pending") and state["attempts"] < MAX_ATTEMPTS else "end"


def build_agent_graph(model: DraftModel, db_path: Path = DEFAULT_DB, glossary_path: Path = DEFAULT_GLOSSARY):
    nodes = GuardedNodes(model, db_path, glossary_path)
    graph = StateGraph(AgentState, input_schema=DraftRequest)
    for name in ("prepare", "select", "context", "generate", "validate", "execute"):
        graph.add_node(name, getattr(nodes, name))
    graph.add_edge(START, "prepare")
    graph.add_conditional_edges("prepare", proceed, {"continue": "select", "stop": END})
    graph.add_conditional_edges("select", proceed, {"continue": "context", "stop": END})
    graph.add_conditional_edges("context", proceed, {"continue": "generate", "stop": END})
    graph.add_conditional_edges("generate", after_generation, {"validate": "validate", "end": END})
    graph.add_conditional_edges("validate", after_validation, {"execute": "execute", "retry": "generate", "end": END})
    graph.add_conditional_edges("execute", after_execution, {"retry": "generate", "end": END})
    return graph.compile()


def summarize_result(state: AgentState) -> dict:
    """Public-facing result excludes raw failed SQL, samples and model rationale."""
    return {key: state.get(key) for key in (
        "status", "selected_tables", "sql_validated", "attempts", "final_attempt",
        "needs_clarification", "clarifying_question", "error", "error_code",
        "attempt_trace", "result",
    )}
