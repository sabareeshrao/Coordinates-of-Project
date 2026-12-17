"""Deterministic SQLite AST and physical-object policy for the pinned Chinook database."""

from dataclasses import dataclass
from contextlib import closing
from pathlib import Path
import sqlite3
import logging

import sqlglot
from sqlglot import exp
from sqlglot.optimizer.qualify import qualify
from sqlglot.optimizer.scope import Scope, traverse_scope

from db import DEFAULT_DB, connect_readonly, quote_identifier, verify_snapshot
from schema_context import ANALYTICS_COLUMNS

# SQLGlot fallback warnings can include input SQL. Do not emit raw parser logs.
logging.getLogger("sqlglot").addFilter(lambda _record: False)

MAX_ROWS = 200
MAX_COLUMNS = 32
MAX_SQL_CHARS = 16000
MAX_AST_NODES = 1500
MAX_AST_DEPTH = 40
MAX_OFFSET = 100000

# A deliberately small SQLite analytics grammar. Unknown AST types fail closed.
# UNION is supported inside a SELECT's CTE/subquery, but not as the root.
NODE_TYPES = frozenset("""
Select With CTE Union Subquery Table TableAlias From Join Column Identifier Alias
Literal Null Boolean Star Distinct Where Group Having Order Ordered Limit Offset
Paren And Or Not EQ NEQ GT GTE LT LTE Is In Between Like Escape Exists
Add Sub Mul Div Mod Neg DPipe Case If Cast DataType
Count Sum Avg Min Max Round Coalesce Nullif Abs Lower Upper Length Trim
Substring Replace Concat ConcatWs Date TimeToStr TsOrDsToTimestamp Anonymous Var
""".split())
SQLITE_FUNCTIONS = frozenset("""
count sum avg min max total round coalesce ifnull nullif abs lower upper length
trim ltrim rtrim substr substring replace concat concat_ws date strftime
datetime julianday unixepoch like glob typeof
""".split())
# Only these anonymous functions are allowed, not arbitrary parser-recognized calls.
ANONYMOUS_FUNCTIONS = SQLITE_FUNCTIONS
ALLOWED_TYPES = frozenset({"INT", "BIGINT", "DOUBLE", "FLOAT", "DECIMAL", "TEXT", "VARCHAR", "BOOLEAN", "DATE", "DATETIME"})


class SQLRejected(ValueError):
    """Known static error, with a constant, safe-to-display message."""
    def __init__(self, code: str, message: str, *, hard: bool = False):
        super().__init__(message)
        self.code = code
        self.hard = hard


@dataclass(frozen=True)
class Policy:
    schema: dict[str, dict[str, str]]
    allowed: dict[str, frozenset[str]]


@dataclass(frozen=True)
class ValidatedSQL:
    sql: str
    capped: bool


def reject(code: str, message: str, *, hard: bool = True):
    raise SQLRejected(code, message, hard=hard)


def load_policy(db_path: Path = DEFAULT_DB, selected_tables: list[str] | None = None) -> Policy:
    """Read physical table/column metadata, including denied names, locally only."""
    verify_snapshot(db_path)
    with closing(connect_readonly(db_path)) as conn:
        names = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        schema = {
            name.casefold(): {r[1].casefold(): r[2] or "TEXT" for r in
                              conn.execute(f"PRAGMA table_info({quote_identifier(name)})")}
            for (name,) in names
        }
    approved = {t.casefold(): frozenset(c.casefold() for c in cols)
                for t, cols in ANALYTICS_COLUMNS.items()}
    if any(t not in schema or not cols <= schema[t].keys() for t, cols in approved.items()):
        reject("schema_changed", "Approved database schema is unavailable.")
    scope = set(approved) if selected_tables is None else {t.casefold() for t in selected_tables}
    if not scope <= approved.keys():
        reject("table_denied", "The selected table scope is not approved.")
    return Policy(schema, {t: approved[t] for t in scope})


def parse_select(sql: str) -> exp.Select:
    if not isinstance(sql, str) or not sql.strip() or len(sql) > MAX_SQL_CHARS:
        reject("invalid_sql", "SQL is empty or exceeds the query size bound.", hard=False)
    try:
        # Tokenize to detect separate statement segments even if the second
        # statement is malformed. Semicolons inside comments/strings are not tokens.
        tokens = sqlglot.Dialect.get_or_raise("sqlite").tokenize(sql)
        segments, occupied = 0, False
        for token in tokens:
            if token.token_type == sqlglot.TokenType.SEMICOLON:
                segments += int(occupied)
                occupied = False
            else:
                occupied = True
        if segments + int(occupied) > 1:
            reject("statement_count", "Exactly one executable SELECT statement is permitted.")
        first = next((t for t in tokens if t.token_type != sqlglot.TokenType.SEMICOLON), None)
        if first and first.token_type not in (sqlglot.TokenType.SELECT, sqlglot.TokenType.WITH):
            reject("not_select", "Only a read-only SELECT statement is permitted.")
        statements = [s for s in sqlglot.parse(sql, read="sqlite", error_level=sqlglot.ErrorLevel.RAISE)
                      if s is not None and not isinstance(s, exp.Semicolon)]
    except SQLRejected:
        raise
    except (sqlglot.errors.SqlglotError, RecursionError, ValueError):
        reject("invalid_sql", "SQL cannot be parsed as SQLite.", hard=False)
    if len(statements) != 1:
        reject("statement_count", "Exactly one executable SELECT statement is permitted.")
    if not isinstance(statements[0], exp.Select):
        reject("not_select", "Only a read-only SELECT statement is permitted.")
    return statements[0]


def check_grammar(tree: exp.Select) -> None:
    """Inspect every expression, even unused CTEs and nested expressions."""
    for index, node in enumerate(tree.walk()):
        if index >= MAX_AST_NODES or node.depth > MAX_AST_DEPTH:
            reject("complexity", "Query exceeds the supported AST complexity bound.")
        if type(node).__name__ not in NODE_TYPES:
            reject("unsupported_ast", "Query contains an unsupported or unsafe SQL expression.")
        if isinstance(node, exp.Star) and not (isinstance(node.parent, exp.Count) and node.parent.this is node and not any(node.args.values())):
            reject("wildcard", "Wildcard projection is prohibited; list approved columns.")
        if isinstance(node, exp.Column) and node.name.casefold() in {"rowid", "_rowid_", "oid"}:
            reject("column_denied", "SQLite hidden row identifiers are not approved.")
        if isinstance(node, exp.Table) and (not isinstance(node.this, exp.Identifier) or node.db or node.catalog):
            reject("table_source", "Only unqualified physical tables or scoped derived sources are supported.")
        if isinstance(node, exp.With) and node.args.get("recursive"):
            reject("recursive", "Recursive CTEs are not supported.")
        if isinstance(node, exp.Join) and (node.args.get("using") or node.args.get("method")):
            reject("join_form", "NATURAL and USING joins are unsupported; use explicit ON joins.")
        if isinstance(node, exp.Anonymous) and node.name.casefold() not in ANONYMOUS_FUNCTIONS:
            reject("function_denied", "Query uses an unapproved SQL function.")
        if isinstance(node, exp.Var) and not (isinstance(node.parent, exp.Limit) and node.name.upper() == "ALL"):
            reject("unsupported_var", "Query uses an unsupported SQL variable.")
        if isinstance(node, exp.DataType) and node.this.name not in ALLOWED_TYPES:
            reject("cast_type", "Query uses an unsupported cast type.")
        if isinstance(node, exp.Select) and len(node.expressions) > MAX_COLUMNS:
            reject("too_many_columns", "Query selects too many result columns.")
        if isinstance(node, exp.Offset):
            amount = nonnegative_int(node.expression)
            if amount is None or amount > MAX_OFFSET:
                reject("offset", "OFFSET must be a bounded nonnegative integer.")
        # Unsupported modifier arguments may be normalized or dropped by a dialect.
        if isinstance(node, (exp.Select, exp.Union)) and any(node.args.get(key) for key in
            ("into", "locks", "hint", "operation_modifiers", "settings", "format", "options", "qualify", "sample", "connect", "match")):
            reject("unsupported_modifier", "Query uses an unsupported SELECT modifier.")


def nonnegative_int(node: exp.Expression | None) -> int | None:
    if isinstance(node, exp.Literal) and node.is_int:
        try:
            value = int(node.this)
            return value if value >= 0 else None
        except ValueError:
            pass
    return None


def physical_sources(tree: exp.Select, policy: Policy) -> None:
    """Resolve source identities (not alias spelling) before qualification."""
    try:
        scopes = traverse_scope(tree)
        accounted = set()
        unknown = False
        for scope in scopes:
            for _, (node, source) in scope.selected_sources.items():
                if isinstance(node, exp.Table):
                    accounted.add(id(node))
                if isinstance(source, exp.Table):
                    name = source.name.casefold()
                    if name.startswith("sqlite_") or name in policy.schema and name not in policy.allowed:
                        reject("table_denied", "Query references a prohibited or out-of-scope table.")
                    if name not in policy.schema:
                        unknown = True
                elif not isinstance(source, Scope):
                    reject("table_source", "Query contains an unsupported source.")
            # Scope tables include references to CTEs, whose definitions are separately walked.
            accounted.update(id(t) for t in scope.tables if t.alias_or_name in scope.sources)
        if unknown:
            approved_names = {c.casefold() for cols in ANALYTICS_COLUMNS.values() for c in cols}
            private_names = {c for cols in policy.schema.values() for c in cols} - approved_names
            if any(c.name.casefold() in private_names for c in tree.find_all(exp.Column)):
                reject("column_denied", "A potentially prohibited column could not be safely resolved.")
            reject("unknown_table", "Query references an unknown table; use the approved schema.", hard=False)
        if any(id(t) not in accounted for t in tree.find_all(exp.Table)):
            reject("unresolved_source", "A query source could not be safely resolved.")
    except SQLRejected:
        raise
    except (sqlglot.errors.SqlglotError, RecursionError, ValueError):
        reject("unresolved_source", "A query source could not be safely resolved.")


def check_columns(tree: exp.Select, policy: Policy) -> None:
    """Qualify a copy against actual metadata; check all resolved physical reads.

    This copy is analysis only. The executor uses SQLite-resolved canonical SQL,
    not an optimizer-rewritten query. SQLite authorization is the second check.
    """
    # Do not misclassify a globally approved name (e.g. Country) merely
    # because another physical table has a prohibited column with that name.
    global_approved = {c.casefold() for cols in ANALYTICS_COLUMNS.values() for c in cols}
    denied_names = {c for cols in policy.schema.values() for c in cols} - global_approved
    try:
        qualified = qualify(tree.copy(), dialect="sqlite", schema=policy.schema,
                            expand_stars=False, validate_qualify_columns=True,
                            quote_identifiers=False, identify=False)
        for scope in traverse_scope(qualified):
            for col in scope.columns:
                if col.is_star or col.db or col.catalog:
                    reject("column_denied", "Query uses an unsupported column reference.")
                source = scope.sources.get(col.table)
                parent = scope.parent
                # Correlated columns can be resolved in lexical parent scopes.
                while source is None and col.table and parent is not None:
                    source = parent.sources.get(col.table)
                    parent = parent.parent
                if isinstance(source, exp.Table):
                    table = source.name.casefold()
                    name = col.name.casefold()
                    if name not in policy.schema.get(table, {}):
                        reject("unknown_column", "Query references an unknown column; check the approved schema.", hard=False)
                    if name not in policy.allowed.get(table, ()):
                        reject("column_denied", "Query references a prohibited column.")
                elif isinstance(source, Scope):
                    # qualify validates derived names; its defining scope is also checked.
                    continue
                else:
                    reject("unresolved_column", "A column could not be safely resolved.")
    except SQLRejected:
        raise
    except (sqlglot.errors.SqlglotError, RecursionError, ValueError):
        # If ambiguity or invalid syntax prevents lineage resolution, never retry
        # a possible sensitive reference as a mere typo.
        if any(c.name.casefold() in denied_names for c in tree.find_all(exp.Column)):
            reject("column_denied", "A potentially prohibited column could not be safely resolved.")
        reject("unknown_column", "A column is unknown or ambiguous; qualify it using the approved schema.", hard=False)


def inspect_ast(tree: exp.Select, policy: Policy) -> None:
    check_grammar(tree)
    physical_sources(tree, policy)
    check_columns(tree, policy)


def validate_sql(sql: str, policy: Policy) -> ValidatedSQL:
    """Validate original AST, cap root output, then parse and validate emitted SQL."""
    tree = parse_select(sql)
    inspect_ast(tree, policy)
    limit = tree.args.get("limit")
    amount = nonnegative_int(limit.expression) if limit else None
    capped = amount is None or amount > MAX_ROWS
    if capped:
        tree.set("limit", exp.Limit(expression=exp.Literal.number(MAX_ROWS)))
    # Remove comments, including any prompt injection in them. Unknown generator
    # features raise, rather than silently producing a weaker SQL dialect.
    try:
        canonical = tree.sql(dialect="sqlite", comments=False, unsupported_level=sqlglot.ErrorLevel.RAISE)
    except (sqlglot.errors.SqlglotError, RecursionError, ValueError):
        reject("unsupported_dialect", "Query cannot be safely rendered as SQLite.")
    rewritten = parse_select(canonical)
    inspect_ast(rewritten, policy)
    if (amount := nonnegative_int(rewritten.args["limit"].expression)) is None or amount > MAX_ROWS:
        reject("row_bound", "Query row limit could not be enforced.")
    return ValidatedSQL(canonical, capped)


def safe_attempt(sql: str | None) -> str:
    """Diagnostic only: redact literal values, comments and identifiers not in allowlist."""
    if not sql:
        return "[no SQL candidate]"
    try:
        tree = parse_select(sql)
        allowed_names = {t.casefold() for t in ANALYTICS_COLUMNS}
        allowed_names.update(c.casefold() for cols in ANALYTICS_COLUMNS.values() for c in cols)
        for node in tree.walk():
            if isinstance(node, exp.Literal):
                node.replace(exp.Placeholder())
            elif isinstance(node, exp.Identifier) and node.name.casefold() not in allowed_names:
                node.set("this", "redacted")
        return tree.sql(dialect="sqlite", comments=False)
    except (SQLRejected, sqlglot.errors.SqlglotError, ValueError, RecursionError):
        return "[SQL omitted: candidate cannot be safely displayed]"
