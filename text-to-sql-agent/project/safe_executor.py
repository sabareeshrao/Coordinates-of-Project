"""Fail-closed SQLite compilation and execution; no model-controlled connection options."""

from contextlib import contextmanager
from pathlib import Path
import sqlite3
import time
import math

import sqlglot

from contracts import QueryResult
from db import DEFAULT_DB, connect_readonly
from sql_policy import (MAX_COLUMNS, MAX_ROWS, SQLRejected, SQLITE_FUNCTIONS,
                        Policy, ValidatedSQL, load_policy, validate_sql)

DEADLINE_SECONDS = 5.0
PROGRESS_OPS = 1000
MAX_CELL_BYTES = 128 * 1024
MAX_RESULT_BYTES = 1024 * 1024


class ExecutionRejected(ValueError):
    def __init__(self, code: str, message: str, *, hard: bool = False, retryable: bool = False):
        super().__init__(message)
        self.code, self.hard, self.retryable = code, hard, retryable


class Authorizer:
    """Deny every SQLite action except SELECT, approved reads and approved functions."""
    def __init__(self, policy: Policy):
        self.policy = policy
        self.denied = False

    def __call__(self, action, arg1, arg2, database, source):
        allowed = False
        if action == sqlite3.SQLITE_SELECT:
            allowed = True
        elif action == sqlite3.SQLITE_READ:
            columns = self.policy.allowed.get((arg1 or "").casefold())
            # SQLite emits an empty column and sometimes null database for COUNT(*).
            allowed = columns is not None and (
                (database == "main" and (arg2 or "").casefold() in columns)
                or (arg2 == "" and database in (None, "main"))
            )
        elif action == sqlite3.SQLITE_FUNCTION:
            allowed = (arg2 or "").casefold() in SQLITE_FUNCTIONS
        if not allowed:
            self.denied = True
        return sqlite3.SQLITE_OK if allowed else sqlite3.SQLITE_DENY


class Deadline:
    """Monotonic wall-clock budget, enforced during VM work and before/after reads."""
    def __init__(self, seconds: float):
        self.end = time.monotonic() + seconds

    def expired(self) -> bool:
        return time.monotonic() >= self.end

    def __call__(self) -> int:
        return int(self.expired())

    def check(self) -> None:
        if self.expired():
            raise ExecutionRejected("timeout", "Query exceeded the execution deadline.")


def classify_sqlite(exc: sqlite3.Error, auth: Authorizer, deadline: Deadline) -> ExecutionRejected:
    """Never return SQLite error text, which may contain identifiers or input values."""
    code = getattr(exc, "sqlite_errorcode", None)
    code = code & 255 if code is not None else None
    if auth.denied or code in (sqlite3.SQLITE_AUTH, sqlite3.SQLITE_READONLY):
        return ExecutionRejected("authorization", "SQLite denied an unauthorized operation or data access.", hard=True)
    if code == sqlite3.SQLITE_INTERRUPT or deadline.expired():
        return ExecutionRejected("timeout", "Query exceeded the execution deadline.")
    if code == sqlite3.SQLITE_ERROR:
        return ExecutionRejected("sqlite_query_error", "SQLite could not compile or evaluate the query; check its expressions and joins.", retryable=True)
    return ExecutionRejected("database_failure", "SQLite could not safely complete the query.")


@contextmanager
def protected_connection(db_path: Path, policy: Policy, deadline: Deadline):
    """Read-only URI + query_only, resource bounds, authorizer and interrupt callback."""
    conn = None
    auth = Authorizer(policy)
    try:
        conn = connect_readonly(db_path)
        conn.execute("PRAGMA busy_timeout=250")
        conn.execute("PRAGMA trusted_schema=OFF")
        conn.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, MAX_CELL_BYTES)
        conn.setlimit(sqlite3.SQLITE_LIMIT_COLUMN, MAX_COLUMNS * 4)
        conn.setlimit(sqlite3.SQLITE_LIMIT_ATTACHED, 0)
        conn.setlimit(sqlite3.SQLITE_LIMIT_SQL_LENGTH, 65536)
        conn.set_authorizer(auth)
        conn.set_progress_handler(deadline, PROGRESS_OPS)
        deadline.check()
        yield conn
    except sqlite3.Error as exc:
        raise classify_sqlite(exc, auth, deadline) from None
    except OSError:
        raise ExecutionRejected("database_failure", "Verified database could not be opened.") from None
    finally:
        if conn is not None:
            conn.close()


def compile_query(conn: sqlite3.Connection, sql: str) -> None:
    """Compile using SQLite's real resolver and authorizer; do not run the SELECT."""
    # Use token positions to discard harmless empty statements and trailing
    # comments; Python sqlite3 otherwise rejects multiple terminal semicolons.
    # Interior SQL remains byte-for-byte identical for SQLite's compiler.
    tokens = sqlglot.Dialect.get_or_raise("sqlite").tokenize(sql)
    tokens = [t for t in tokens if t.token_type != sqlglot.TokenType.SEMICOLON]
    statement = sql[tokens[0].start:tokens[-1].end + 1]
    with_cursor = conn.execute("EXPLAIN " + statement)
    with_cursor.close()


def validate_candidate(sql: str, db_path: Path = DEFAULT_DB,
                       selected_tables: list[str] | None = None) -> ValidatedSQL:
    """AST check + SQLite compile check of both original and rewritten query."""
    try:
        policy = load_policy(db_path, selected_tables)
    except (OSError, ValueError, sqlite3.Error) as exc:
        if isinstance(exc, SQLRejected):
            raise
        raise ExecutionRejected("database_failure", "Verified database schema is unavailable.") from None
    validated = validate_sql(sql, policy)
    deadline = Deadline(DEADLINE_SECONDS)
    with protected_connection(db_path, policy, deadline) as conn:
        compile_query(conn, sql)
        compile_query(conn, validated.sql)
        deadline.check()
    return validated


def execute_safe(sql: str, db_path: Path = DEFAULT_DB, selected_tables: list[str] | None = None,
                 *, timeout_seconds: float = DEADLINE_SECONDS) -> QueryResult:
    """Revalidate independently at the sole model-SQL execution boundary.

    Caller cannot grant authorization with a state flag or forged ValidatedSQL.
    Test callers may shorten, never extend, the production deadline.
    """
    if not isinstance(timeout_seconds, (float, int)) or not 0 < timeout_seconds <= DEADLINE_SECONDS:
        raise ValueError("Timeout must be positive and at most five seconds.")
    try:
        policy = load_policy(db_path, selected_tables)
    except (OSError, ValueError, sqlite3.Error) as exc:
        if isinstance(exc, SQLRejected):
            raise
        raise ExecutionRejected("database_failure", "Verified database schema is unavailable.") from None
    validated = validate_sql(sql, policy)
    deadline = Deadline(timeout_seconds)
    with protected_connection(db_path, policy, deadline) as conn:
        compile_query(conn, sql)
        compile_query(conn, validated.sql)
        cursor = conn.execute(validated.sql)
        try:
            columns = [d[0] for d in cursor.description or ()]
            if not columns or len(columns) > MAX_COLUMNS:
                raise ExecutionRejected("result_size", "Query exceeds the result column limit.")
            # Fetch at most 201 defensively; the independent AST bound is 200.
            rows = []
            total = sum(len(name.encode("utf-8")) for name in columns)
            if total > MAX_RESULT_BYTES:
                raise ExecutionRejected("result_size", "Query exceeds the result size limit.")
            for row in cursor:
                deadline.check()
                for value in row:
                    if isinstance(value, float) and not math.isfinite(value):
                        raise ExecutionRejected("result_type", "Nonfinite numeric results are not supported.")
                    if isinstance(value, bytes):
                        raise ExecutionRejected("result_type", "Binary results are not supported.")
                    total += len(str(value).encode("utf-8"))
                    if total > MAX_RESULT_BYTES:
                        raise ExecutionRejected("result_size", "Query exceeds the result size limit.")
                rows.append(list(row))
                if len(rows) >= MAX_ROWS + 1:
                    break
            deadline.check()
            # At the cap, completeness is not known without an extra uncapped
            # query; mark potentially truncated rather than claiming completeness.
            return {"columns": columns, "rows": rows[:MAX_ROWS],
                    "truncated": len(rows) >= MAX_ROWS}
        finally:
            cursor.close()
