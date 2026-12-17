"""Lossless positional conversion of validated SQLite scalar rows to pandas."""

from dataclasses import dataclass
import math

import pandas as pd

from api_models import ColumnMetadata
from contracts import QueryResult, Scalar
from sql_policy import MAX_COLUMNS, MAX_ROWS


@dataclass
class ResultFrame:
    frame: pd.DataFrame
    columns: list[str]
    rows: list[list[Scalar]]
    metadata: list[ColumnMetadata]
    truncated: bool


def scalar_kind(value: Scalar) -> str:
    if value is None:
        return "null"
    if type(value) is int:
        return "integer"
    if type(value) is float and math.isfinite(value):
        return "real"
    if type(value) is str:
        return "text"
    raise ValueError("Unsupported returned scalar.")


def to_result_frame(result: QueryResult) -> ResultFrame:
    columns, rows = list(result["columns"]), [list(row) for row in result["rows"]]
    if not 1 <= len(columns) <= MAX_COLUMNS or len(rows) > MAX_ROWS or any(len(row) != len(columns) for row in rows):
        raise ValueError("Invalid validated result shape.")
    if any(type(col) is not str for col in columns) or type(result["truncated"]) is not bool:
        raise ValueError("Invalid result metadata.")
    metadata = []
    for i, name in enumerate(columns):
        types = {scalar_kind(row[i]) for row in rows}
        present = types - {"null"}
        kind = (next(iter(present)) if len(present) == 1 else
                "numeric_mixed" if present == {"integer", "real"} else
                "mixed" if present else "null" if rows else "empty")
        metadata.append(ColumnMetadata(index=i, name=name, kind=kind, has_null="null" in types))
    # object dtype is intentional: pandas inference would convert nullable integer
    # columns to floating point, and could silently round 64-bit SQLite integers.
    frame = pd.DataFrame(rows, columns=columns, dtype=object)
    return ResultFrame(frame, columns, rows, metadata, result["truncated"])


def display_frame(result: ResultFrame) -> pd.DataFrame:
    """Arrow-compatible UI view without lossy numeric coercion or duplicate labels."""
    series = []
    seen = set()
    for meta in result.metadata:
        vals = result.frame.iloc[:, meta.index].tolist()
        name = meta.name or f"Column {meta.index + 1}"
        original = name
        suffix = 2
        while name in seen:
            name = f"{original} ({suffix})"
            suffix += 1
        seen.add(name)
        if meta.kind == "integer" and all(v is None or abs(v) <= 2**53 - 1 for v in vals):
            data = pd.array(vals, dtype="Int64")
        elif meta.kind == "real":
            data = pd.array(vals, dtype="Float64")
        else:
            # Mixed, text, empty, null or unsafe JS integer: lossless display
            # as text; the original DataFrame and API scalars remain unchanged.
            data = pd.array([None if v is None else str(v) for v in vals], dtype="string")
        series.append(pd.Series(data, name=name))
    return pd.concat(series, axis=1)
