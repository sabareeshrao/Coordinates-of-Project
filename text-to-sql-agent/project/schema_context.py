"""Approved schema discovery, deterministic join linking and prompt projection."""

import logging
import sqlite3
from collections import defaultdict, deque
from contextlib import closing
from datetime import datetime
from pathlib import Path

from contracts import Catalog, ColumnInfo, DateContext, ForeignKeyInfo, GlossaryMatch, SchemaContext, TableInfo
from db import DEFAULT_DB, connect_readonly, quote_identifier, verify_snapshot

LOG = logging.getLogger(__name__)
SAMPLE_LIMIT = 3

# Explicit analytics policy, conservative for customer/employee contact data.
# It is a prompt-context allowlist now; Batch 3 must enforce it at execution.
ANALYTICS_COLUMNS: dict[str, tuple[str, ...]] = {
    "Album": ("AlbumId", "Title", "ArtistId"),
    "Artist": ("ArtistId", "Name"),
    "Customer": ("CustomerId", "Country"),
    "Genre": ("GenreId", "Name"),
    "Invoice": ("InvoiceId", "CustomerId", "InvoiceDate", "BillingCountry", "Total"),
    "InvoiceLine": ("InvoiceLineId", "InvoiceId", "TrackId", "UnitPrice", "Quantity"),
    "MediaType": ("MediaTypeId", "Name"),
    "Playlist": ("PlaylistId", "Name"),
    "PlaylistTrack": ("PlaylistId", "TrackId"),
    "Track": ("TrackId", "Name", "AlbumId", "MediaTypeId", "GenreId", "Composer", "Milliseconds", "Bytes", "UnitPrice"),
}
TABLE_DESCRIPTIONS = {
    "Album": "Catalog albums and their artist key.",
    "Artist": "Catalog artist identifiers and public artist names.",
    "Customer": "Pseudonymous customer identifiers and customer country for analytics.",
    "Genre": "Catalog genre identifiers and names.",
    "Invoice": "Purchase header: invoice, customer ID, timestamp, billing country, recorded total.",
    "InvoiceLine": "Purchased track, recorded unit price and quantity; line-level revenue.",
    "MediaType": "Catalog media type identifiers and names.",
    "Playlist": "Playlist identifiers and names.",
    "PlaylistTrack": "Bridge between playlists and their catalog track memberships.",
    "Track": "Catalog tracks, genre/album/media keys, duration, size, composer credit, catalog price.",
}


class SchemaPolicyError(ValueError):
    """Safe failure for incomplete metadata or unapproved selection."""


def _read_columns(conn: sqlite3.Connection, table: str) -> tuple[list[ColumnInfo], int]:
    """Read verified declared types and PK positions; discard all other columns."""
    if table not in ANALYTICS_COLUMNS:
        raise SchemaPolicyError("Table is not approved")
    rows = conn.execute(f"PRAGMA table_info({quote_identifier(table)})").fetchall()
    actual = {r[1]: r for r in rows}
    allowed = ANALYTICS_COLUMNS[table]
    if not set(allowed) <= actual.keys() or any(r[5] and r[1] not in allowed for r in rows):
        raise SchemaPolicyError("Approved schema does not match the pinned database")
    columns: list[ColumnInfo] = [
        {"name": name, "declared_type": actual[name][2],
         "not_null": bool(actual[name][3]), "primary_key_position": actual[name][5]}
        for name in allowed
    ]
    return columns, len(rows)


def _read_foreign_keys(conn: sqlite3.Connection, table: str) -> tuple[list[ForeignKeyInfo], int]:
    """Discover actual FK edges without exposing disallowed endpoints."""
    if table not in ANALYTICS_COLUMNS:
        raise SchemaPolicyError("Table is not approved")
    rows = conn.execute(f"PRAGMA foreign_key_list({quote_identifier(table)})").fetchall()
    groups: dict[int, list[tuple]] = defaultdict(list)
    for row in rows:
        groups[row[0]].append(row)
    allowed_edges: list[ForeignKeyInfo] = []
    for group in groups.values():
        # The pinned Chinook schema has single-column FKs. Never represent a
        # partially approved composite FK as an independent usable relationship.
        if len(group) != 1:
            raise SchemaPolicyError("Unexpected composite foreign key in the pinned schema")
        _, _, target, source_col, target_col, *_ = group[0]
        if source_col in ANALYTICS_COLUMNS[table] and target_col in ANALYTICS_COLUMNS.get(target, ()):
            allowed_edges.append({"source_table": table, "source_column": source_col,
                                  "target_table": target, "target_column": target_col})
    return sorted(allowed_edges, key=lambda e: (e["target_table"], e["source_column"])), len(groups)


def _date_context(conn: sqlite3.Connection) -> DateContext:
    """Use the purchase dataset's clock, not today's date or model knowledge."""
    timestamp, start = conn.execute(
        "SELECT MAX(InvoiceDate), date(MAX(InvoiceDate), '-12 months') FROM Invoice"
    ).fetchone()
    if not timestamp or not start:
        raise SchemaPolicyError("Dataset has no usable purchase dates")
    as_of = datetime.fromisoformat(timestamp).date()
    return {"latest_invoice_timestamp": timestamp, "as_of_date": as_of.isoformat(),
            "latest_calendar_year": as_of.year, "previous_calendar_year": as_of.year - 1,
            "active_window_start_exclusive": start}


def discover_catalog(db_path: Path = DEFAULT_DB) -> Catalog:
    """Trusted read-only discovery; no values or raw CREATE statements in the table-selection catalog."""
    verify_snapshot(db_path)
    names = tuple(ANALYTICS_COLUMNS)
    placeholders = ",".join("?" for _ in names)
    with closing(connect_readonly(db_path)) as conn:
        found = {r[0] for r in conn.execute(
            f"SELECT name FROM sqlite_master WHERE type='table' AND name IN ({placeholders})",
            names,
        )}
        if found != set(names):
            raise SchemaPolicyError("One or more approved tables are absent")
        tables: list[TableInfo] = []
        edges: list[ForeignKeyInfo] = []
        for name in names:
            columns, _ = _read_columns(conn, name)
            fks, _ = _read_foreign_keys(conn, name)
            tables.append({"name": name, "description": TABLE_DESCRIPTIONS[name], "columns": columns})
            edges.extend(fks)
        return {"tables": tables, "foreign_keys": edges, "date_context": _date_context(conn)}


def normalize_tables(requested: list[str], catalog: Catalog) -> list[str]:
    """Accept canonical names case-insensitively, deduplicate, reject unknowns as a whole."""
    canon = {t["name"].casefold(): t["name"] for t in catalog["tables"]}
    selected: list[str] = []
    for raw in requested:
        canonical = canon.get(raw.strip().casefold())
        if canonical not in ANALYTICS_COLUMNS:
            raise SchemaPolicyError("Model selected an unknown or disallowed table")
        if canonical not in selected:
            selected.append(canonical)
    return selected


def glossary_tables(matches: list[GlossaryMatch], catalog: Catalog) -> list[str]:
    """Get required table identities for the retrieved—not total—glossary."""
    return normalize_tables(
        [column.split(".", 1)[0] for m in matches for column in m["columns"]], catalog
    )


def _shortest_path(connected: set[str], target: str, neighbors: dict[str, set[str]]) -> list[str]:
    """Multi-source BFS; lexical order makes ties reproducible."""
    queue = deque([[table] for table in sorted(connected)])
    seen = set(connected)
    while queue:
        path = queue.popleft()
        if path[-1] == target:
            return path
        for nxt in sorted(neighbors[path[-1]]):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(path + [nxt])
    raise SchemaPolicyError("Selected tables have no approved foreign-key connection")


def link_selection(requested: list[str], matches: list[GlossaryMatch], catalog: Catalog) -> tuple[list[str], list[str], list[str], list[str]]:
    """Return requested tables, semantic additions, intermediate joins and final scope.

    Empty selection is clarification-only; it never grants implicit database context.
    """
    original = normalize_tables(requested, catalog)
    if not original:
        return [], [], [], []
    semantic = [name for name in glossary_tables(matches, catalog) if name not in original]
    terminals = original + semantic
    neighbors: dict[str, set[str]] = {t["name"]: set() for t in catalog["tables"]}
    for edge in catalog["foreign_keys"]:
        a, b = edge["source_table"], edge["target_table"]
        neighbors[a].add(b)
        neighbors[b].add(a)
    connected = {terminals[0]}
    bridges: list[str] = []
    for target in terminals[1:]:
        if target not in connected:
            path = _shortest_path(connected, target, neighbors)
            connected.update(path)
            bridges.extend(v for v in path if v not in terminals and v not in bridges)
    return original, semantic, bridges, terminals + bridges


def _project_create(table: str, columns: list[ColumnInfo], edges: list[ForeignKeyInfo]) -> str:
    """An explicitly labeled schema projection built from verified actual metadata."""
    parts = [
        f"{quote_identifier(c['name'])} {c['declared_type']}" +
        (" NOT NULL" if c["not_null"] else "")
        for c in columns
    ]
    pk = sorted((c for c in columns if c["primary_key_position"]), key=lambda c: c["primary_key_position"])
    if pk:
        parts.append("PRIMARY KEY (" + ", ".join(quote_identifier(c["name"]) for c in pk) + ")")
    for e in edges:
        parts.append(
            f"FOREIGN KEY ({quote_identifier(e['source_column'])}) "
            f"REFERENCES {quote_identifier(e['target_table'])} ({quote_identifier(e['target_column'])})"
        )
    return f"CREATE TABLE {quote_identifier(table)} (\n  " + ",\n  ".join(parts) + "\n)"


def build_schema_context(selected: list[str], catalog: Catalog, db_path: Path = DEFAULT_DB) -> list[SchemaContext]:
    """Fetch source CREATE text and sample only approved columns on selected tables.

    Exact DDL is forwarded only when every real column and FK is in scope.
    Otherwise expose a labeled safe projection, never the unredacted CREATE text.
    """
    verify_snapshot(db_path)
    tables = normalize_tables(selected, catalog)
    contexts: list[SchemaContext] = []
    with closing(connect_readonly(db_path)) as conn:
        for table in tables:
            raw_record = conn.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
            ).fetchone()
            if not raw_record or not raw_record[0]:
                raise SchemaPolicyError("Selected table has no verified CREATE statement")
            raw_ddl = raw_record[0]
            columns, actual_count = _read_columns(conn, table)
            fks, actual_fk_count = _read_foreign_keys(conn, table)
            scoped_fks = [edge for edge in fks if edge["target_table"] in tables]
            exact = len(columns) == actual_count and len(scoped_fks) == actual_fk_count
            statement = raw_ddl if exact else _project_create(table, columns, scoped_fks)
            pk = sorted((c for c in columns if c["primary_key_position"]), key=lambda c: c["primary_key_position"])
            if not pk:
                raise SchemaPolicyError("Missing approved primary key for deterministic sampling")
            names = [c["name"] for c in columns]
            projection = ", ".join(quote_identifier(name) for name in names)
            order_by = ", ".join(quote_identifier(c["name"]) for c in pk)
            # All interpolated identifiers derive from static allowlist + verified metadata;
            # the only parameter is the fixed sample-row bound. Never use model SQL here.
            rows = conn.execute(
                f"SELECT {projection} FROM {quote_identifier(table)} ORDER BY {order_by} LIMIT ?",
                (SAMPLE_LIMIT,),
            ).fetchall()
            contexts.append({"table": table, "description": TABLE_DESCRIPTIONS[table],
                             "create_statement": statement,
                             "ddl_origin": "exact_source" if exact else "approved_projection",
                             "columns": columns, "foreign_keys": scoped_fks,
                             "sample_rows": [dict(zip(names, row, strict=True)) for row in rows]})
    LOG.info("Prompt schema tables: %s", ", ".join(tables) or "(none; clarification only)")
    return contexts
