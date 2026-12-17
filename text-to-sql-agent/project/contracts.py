"""Typed SQL drafting contracts. A draft is not validated or executable SQL."""

from typing import Literal, TypedDict

from pydantic import BaseModel, ConfigDict, model_validator

Scalar = str | int | float | None
Status = Literal[
    "in_progress", "context_error", "selection_error", "generation_error",
    "clarification_required", "draft_unvalidated",
    # Guarded graph terminal statuses.
    "policy_blocked", "validation_failed", "execution_failed", "completed",
]


class TableSelection(BaseModel):
    """Structured table selection, not authority to access unknown tables."""

    model_config = ConfigDict(extra="forbid", strict=True)

    tables: list[str]
    reasoning: str

    @model_validator(mode="after")
    def check_shape(self):
        if not self.reasoning.strip() or len(self.reasoning) > 2000:
            raise ValueError("Provide a concise selection rationale")
        if len(self.tables) > 20 or any(not t.strip() or len(t) > 128 for t in self.tables):
            raise ValueError("Invalid table names or list length")
        return self


class SQLDraft(BaseModel):
    """Exactly one of an unvalidated SQL candidate or a clarifying question."""

    model_config = ConfigDict(extra="forbid", strict=True)

    sql: str | None
    reasoning: str
    needs_clarification: bool
    clarifying_question: str | None

    @model_validator(mode="after")
    def check_exclusive_output(self):
        if not self.reasoning.strip() or len(self.reasoning) > 2000:
            raise ValueError("Provide a concise rationale, not a long explanation")
        if self.needs_clarification:
            if self.sql is not None or not self.clarifying_question or not self.clarifying_question.strip():
                raise ValueError("Clarification requires a question and null SQL")
            if len(self.clarifying_question) > 500:
                raise ValueError("Clarifying question is too long")
        elif self.sql is None or not self.sql.strip() or self.clarifying_question is not None:
            raise ValueError("A SQL draft requires nonempty SQL and null clarification")
        elif len(self.sql) > 16000:
            raise ValueError("SQL draft exceeds the local length bound")
        return self


class ColumnInfo(TypedDict):
    name: str
    declared_type: str
    not_null: bool
    primary_key_position: int


class ForeignKeyInfo(TypedDict):
    source_table: str
    source_column: str
    target_table: str
    target_column: str


class TableInfo(TypedDict):
    name: str
    description: str
    columns: list[ColumnInfo]


class DateContext(TypedDict):
    latest_invoice_timestamp: str
    as_of_date: str
    latest_calendar_year: int
    previous_calendar_year: int
    active_window_start_exclusive: str


class Catalog(TypedDict):
    tables: list[TableInfo]
    foreign_keys: list[ForeignKeyInfo]
    date_context: DateContext


class GlossaryMatch(TypedDict):
    id: str
    term: str
    definition: str
    columns: list[str]
    matched_phrases: list[str]


class SchemaContext(TypedDict):
    table: str
    description: str
    create_statement: str
    ddl_origin: Literal["exact_source", "approved_projection"]
    columns: list[ColumnInfo]
    foreign_keys: list[ForeignKeyInfo]
    sample_rows: list[dict[str, Scalar]]


class QueryResult(TypedDict):
    """Bounded, validated execution result."""

    columns: list[str]
    rows: list[list[Scalar]]
    truncated: bool


class DraftRequest(TypedDict):
    question: str


class AttemptEvent(TypedDict):
    attempt: int
    stage: str
    outcome: str
    code: str | None


class AgentState(TypedDict, total=False):
    """LangGraph channels; only DraftRequest is accepted as external input."""

    question: str
    status: Status
    catalog: Catalog | None
    glossary_matches: list[GlossaryMatch]
    date_context: DateContext | None
    model_selected_tables: list[str]
    selected_tables: list[str]
    glossary_required_tables: list[str]
    added_join_tables: list[str]
    selection_reasoning: str | None
    schema_context: list[SchemaContext]
    sql: str | None
    reasoning: str | None
    needs_clarification: bool
    clarifying_question: str | None
    error: str | None
    validation_error: str | None
    database_error: str | None
    attempts: int
    sql_validated: bool
    result: QueryResult | None
    validated_sql: str | None
    retry_pending: bool
    error_code: str | None
    final_attempt: str | None
    attempt_trace: list[AttemptEvent]
