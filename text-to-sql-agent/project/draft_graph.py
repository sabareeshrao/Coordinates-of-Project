"""Batch 2 LangGraph path: discovery → selection → context → unvalidated draft."""

import logging
import sqlite3
from pathlib import Path

from langgraph.graph import END, START, StateGraph

from contracts import AgentState, DraftRequest, SQLDraft, TableSelection
from db import DEFAULT_DB
from glossary import DEFAULT_GLOSSARY, load_glossary, match_glossary, verify_glossary_columns
from model_client import DraftModel, generation_messages, revalidate_output, selection_messages
from schema_context import SchemaPolicyError, build_schema_context, discover_catalog, link_selection

LOG = logging.getLogger(__name__)
MAX_QUESTION_CHARS = 4000


def initial_state(question: str) -> AgentState:
    """Reset every channel, including future validation and execution fields."""
    return {
        "question": question, "status": "in_progress", "catalog": None, "glossary_matches": [],
        "date_context": None, "model_selected_tables": [], "selected_tables": [],
        "glossary_required_tables": [], "added_join_tables": [], "selection_reasoning": None,
        "schema_context": [], "sql": None, "reasoning": None, "needs_clarification": False,
        "clarifying_question": None, "error": None, "validation_error": None,
        "database_error": None, "attempts": 0, "sql_validated": False, "result": None,
        "validated_sql": None, "retry_pending": False, "error_code": None,
        "final_attempt": None, "attempt_trace": [],
    }


class DraftNodes:
    """Nodes use a model interface and trusted metadata helpers, never an SQL executor."""

    def __init__(self, model: DraftModel, db_path: Path, glossary_path: Path):
        self.model = model
        self.db_path = db_path
        self.glossary_path = glossary_path

    def prepare(self, state: AgentState) -> AgentState:
        question = state.get("question")
        if not isinstance(question, str) or not question.strip() or len(question) > MAX_QUESTION_CHARS:
            return {**initial_state(""), "status": "context_error",
                    "error": "Provide a nonempty question of at most 4000 characters."}
        clean = initial_state(question.strip())
        try:
            catalog = discover_catalog(self.db_path)
            terms = load_glossary(self.glossary_path)
            verify_glossary_columns(terms, catalog)
            return {**clean, "catalog": catalog,
                    "glossary_matches": match_glossary(clean["question"], terms),
                    "date_context": catalog["date_context"]}
        except (OSError, ValueError, sqlite3.Error) as exc:
            LOG.warning("Approved context preparation failed (%s)", type(exc).__name__)
            return {**clean, "status": "context_error",
                    "error": "Verified database or glossary context is unavailable."}

    def select(self, state: AgentState) -> AgentState:
        try:
            result = revalidate_output(TableSelection, self.model.select(selection_messages(state)))
            catalog = state["catalog"]
            if catalog is None:
                raise SchemaPolicyError("Approved catalog unavailable")
            original, semantic, bridges, selected = link_selection(result.tables, state["glossary_matches"], catalog)
            LOG.info("Model-selected tables: %s; approved linked scope: %s",
                     ", ".join(original) or "(none)", ", ".join(selected) or "(none)")
            return {"model_selected_tables": original, "glossary_required_tables": semantic,
                    "added_join_tables": bridges, "selected_tables": selected,
                    "selection_reasoning": result.reasoning}
        except SchemaPolicyError as exc:
            LOG.warning("Selection rejected by schema policy (%s)", type(exc).__name__)
            return {"status": "selection_error", "error": str(exc)}
        except Exception as exc:
            # Provider error strings may include inputs or secrets; do not expose them.
            LOG.warning("Table selection failed (%s)", type(exc).__name__)
            return {"status": "selection_error", "error": "Structured table selection failed."}

    def context(self, state: AgentState) -> AgentState:
        try:
            catalog = state["catalog"]
            if catalog is None:
                raise SchemaPolicyError("Approved catalog unavailable")
            return {"schema_context": build_schema_context(state["selected_tables"], catalog, self.db_path)}
        except (OSError, ValueError, sqlite3.Error) as exc:
            LOG.warning("Selected context failed (%s)", type(exc).__name__)
            return {"status": "context_error", "error": "Selected schema context could not be verified."}

    def generate(self, state: AgentState) -> AgentState:
        attempts = state["attempts"] + 1
        try:
            result = revalidate_output(SQLDraft, self.model.generate(generation_messages(state)))
            if not result.needs_clarification and not state["selected_tables"]:
                return {"attempts": attempts, "status": "generation_error",
                        "error": "SQL output without an approved table scope was rejected."}
            if result.needs_clarification:
                return {"status": "clarification_required", "reasoning": result.reasoning,
                        "needs_clarification": True, "clarifying_question": result.clarifying_question,
                        "sql": None, "attempts": attempts, "sql_validated": False, "result": None}
            return {"status": "draft_unvalidated", "sql": result.sql, "reasoning": result.reasoning,
                    "needs_clarification": False, "clarifying_question": None,
                    "attempts": attempts, "sql_validated": False, "result": None}
        except Exception as exc:
            LOG.warning("Draft generation failed (%s)", type(exc).__name__)
            return {"status": "generation_error", "error": "Structured SQL draft generation failed.",
                    "attempts": attempts, "sql": None, "sql_validated": False, "result": None}


def proceed(state: AgentState) -> str:
    return "continue" if state["status"] == "in_progress" else "stop"


def build_draft_graph(model: DraftModel, db_path: Path = DEFAULT_DB, glossary_path: Path = DEFAULT_GLOSSARY):
    """Compile the draft-only graph. It stops rather than executing SQL."""
    nodes = DraftNodes(model, db_path, glossary_path)
    graph = StateGraph(AgentState, input_schema=DraftRequest)
    graph.add_node("prepare", nodes.prepare)
    graph.add_node("select", nodes.select)
    graph.add_node("context", nodes.context)
    graph.add_node("generate", nodes.generate)
    graph.add_edge(START, "prepare")
    graph.add_conditional_edges("prepare", proceed, {"continue": "select", "stop": END})
    graph.add_conditional_edges("select", proceed, {"continue": "context", "stop": END})
    graph.add_conditional_edges("context", proceed, {"continue": "generate", "stop": END})
    graph.add_edge("generate", END)
    return graph.compile()
