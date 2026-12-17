"""Strict public HTTP contracts, separate from the internal LangGraph state."""

from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

from sql_policy import MAX_COLUMNS, MAX_ROWS, MAX_SQL_CHARS

Scalar = str | int | float | None
Kind = Literal["integer", "real", "numeric_mixed", "text", "mixed", "null", "empty"]


class PublicModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)


class QueryRequest(PublicModel):
    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]


class ColumnMetadata(PublicModel):
    index: int
    name: str
    kind: Kind
    has_null: bool


class ChartSeries(PublicModel):
    column_index: int
    label: str
    values: list[int | float]


class ChartPayload(PublicModel):
    kind: Literal["bar", "grouped_bar", "line"]
    title: str
    x_column_index: int
    x_labels: list[str | int]
    row_indices: list[int]
    series: list[ChartSeries]
    image_png_base64: str = Field(max_length=800000)


class QueryIssue(PublicModel):
    code: str
    message: str


class QueryResponse(PublicModel):
    status: Literal["completed", "clarification_required", "refused", "error"]
    sql: str | None = Field(default=None, max_length=MAX_SQL_CHARS)
    columns: list[str] = Field(default_factory=list, max_length=MAX_COLUMNS)
    column_metadata: list[ColumnMetadata] = Field(default_factory=list, max_length=MAX_COLUMNS)
    rows: list[list[Scalar]] = Field(default_factory=list, max_length=MAX_ROWS)
    answer: str = Field(max_length=2000)
    attempts: int = Field(ge=0, le=3)
    latency_ms: float = Field(ge=0)
    chart: ChartPayload | None = None
    clarification: str | None = Field(default=None, max_length=500)
    refusal: QueryIssue | None = None
    error: QueryIssue | None = None
    truncated: bool = False
    row_cap: int = MAX_ROWS
    assumptions: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_shape(self):
        if self.status == "completed":
            if not self.sql or not self.columns or self.clarification or self.error or self.refusal:
                raise ValueError("Completed response needs validated SQL and columns only.")
            if len(self.column_metadata) != len(self.columns) or any(len(row) != len(self.columns) for row in self.rows):
                raise ValueError("Result shape mismatch.")
            if any(m.index != i or m.name != self.columns[i] for i, m in enumerate(self.column_metadata)):
                raise ValueError("Column metadata does not match the result.")
            if self.chart:
                chart = self.chart
                if self.truncated or sorted(chart.row_indices) != list(range(len(self.rows))) or not 0 <= chart.x_column_index < len(self.columns):
                    raise ValueError("Chart must represent all returned rows.")
                if chart.x_labels != [self.rows[r][chart.x_column_index] for r in chart.row_indices]:
                    raise ValueError("Chart labels must match returned rows.")
                if not chart.series:
                    raise ValueError("Chart requires a series.")
                for series in chart.series:
                    if not 0 <= series.column_index < len(self.columns) or series.values != [self.rows[r][series.column_index] for r in chart.row_indices]:
                        raise ValueError("Chart series must match returned rows.")
        elif self.sql or self.columns or self.rows or self.column_metadata or self.chart or self.truncated:
            raise ValueError("Incomplete response may not expose SQL or result data.")
        if self.row_cap != MAX_ROWS or (self.truncated and len(self.rows) != MAX_ROWS):
            raise ValueError("Invalid row cap metadata.")
        if self.status != "completed" and self.assumptions:
            raise ValueError("Only completed results may include context notes.")
        if self.status != "clarification_required" and self.clarification is not None:
            raise ValueError("Unexpected clarification.")
        if self.status != "refused" and self.refusal is not None:
            raise ValueError("Unexpected refusal.")
        if self.status != "error" and self.error is not None:
            raise ValueError("Unexpected error.")
        if self.status == "clarification_required" and not self.clarification:
            raise ValueError("Clarification is required.")
        if self.status == "refused" and self.refusal is None:
            raise ValueError("Refusal is required.")
        if self.status == "error" and self.error is None:
            raise ValueError("Error is required.")
        return self


class HealthResponse(PublicModel):
    status: Literal["ok", "degraded"]
    database_ready: bool
    api_key_configured: bool
    provider_configured: bool
