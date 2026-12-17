"""Trusted Batch 1 database setup and inspection; not the SQL agent executor."""

import hashlib
import json
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = json.loads((ROOT / "data/source.json").read_text(encoding="utf-8"))
DEFAULT_DB = ROOT / SOURCE["destination"]


def sha256_file(path: Path) -> str:
    """Hash exact database bytes without loading the whole file into memory."""
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def verify_snapshot(path: Path = DEFAULT_DB) -> str:
    """Reject missing or altered databases; the benchmark uses one pinned snapshot."""
    path = Path(path)
    actual_size = path.stat().st_size
    if actual_size != SOURCE["size_bytes"]:
        raise ValueError(f"Chinook size mismatch: {actual_size} bytes")
    actual_sha = sha256_file(path)
    if actual_sha != SOURCE["sha256"]:
        raise ValueError("Chinook SHA-256 mismatch; use the pinned official snapshot")
    return actual_sha


def readonly_uri(path: Path = DEFAULT_DB) -> str:
    """Resolve an existing path and encode special URI characters (incl. Windows)."""
    return Path(path).resolve(strict=True).as_uri() + "?mode=ro"


def connect_readonly(path: Path = DEFAULT_DB) -> sqlite3.Connection:
    """Open a read-only connection and additionally set SQLite query_only.

    A later batch must implement an independent AST, column and execution policy.
    """
    conn = sqlite3.connect(readonly_uri(path), uri=True)
    try:
        conn.execute("PRAGMA query_only=ON")
    except Exception:
        conn.close()
        raise
    return conn


def quote_identifier(name: str) -> str:
    """Quote identifiers returned by trusted SQLite schema discovery."""
    return '"' + name.replace('"', '""') + '"'


def inspect_snapshot(path: Path = DEFAULT_DB) -> dict:
    """Collect actual schema/row counts and invoice dates, but no personal rows."""
    digest = verify_snapshot(path)
    with closing(connect_readonly(path)) as conn:
        integrity = conn.execute("PRAGMA quick_check").fetchall()
        if integrity != [("ok",)]:
            raise ValueError("SQLite quick_check failed")
        foreign_key_errors = conn.execute("PRAGMA foreign_key_check").fetchall()
        if foreign_key_errors:
            raise ValueError("SQLite foreign_key_check failed")
        tables = []
        for name, ddl in conn.execute(
            "SELECT name, sql FROM sqlite_master "
            "WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ):
            quoted = quote_identifier(name)
            columns = conn.execute(f"PRAGMA table_info({quoted})").fetchall()
            count = conn.execute(f"SELECT COUNT(*) FROM {quoted}").fetchone()[0]
            tables.append({
                "name": name,
                "row_count": count,
                "columns": [
                    {"name": column[1], "type": column[2], "primary_key": column[5]}
                    for column in columns
                ],
                "create_sql": ddl,
            })
        first, last, invoices = conn.execute(
            "SELECT MIN(InvoiceDate), MAX(InvoiceDate), COUNT(*) FROM Invoice"
        ).fetchone()
    return {
        "sha256": digest,
        "sqlite_version": sqlite3.sqlite_version,
        "quick_check": "ok",
        "foreign_key_check": "ok",
        "invoice_date_min": first,
        "invoice_date_max": last,
        "invoice_count": invoices,
        "table_count": len(tables),
        "tables": tables,
    }


def prove_readonly(path: Path = DEFAULT_DB) -> dict:
    """Prove mode=ro itself blocks a harmless rolled-back DDL write probe."""
    before = verify_snapshot(path)
    with closing(sqlite3.connect(readonly_uri(path), uri=True)) as conn:
        row_count = conn.execute("SELECT COUNT(*) FROM Invoice").fetchone()[0]
        conn.execute("BEGIN")
        try:
            conn.execute("CREATE TABLE __day04_readonly_probe (id INTEGER)")
        except sqlite3.OperationalError as exc:
            if getattr(exc, "sqlite_errorcode", None) != sqlite3.SQLITE_READONLY:
                raise
            error_code = exc.sqlite_errorname
            error_message = str(exc)
        else:
            raise AssertionError("mode=ro unexpectedly allowed a write")
        finally:
            conn.rollback()
    after = verify_snapshot(path)
    if before != after:
        raise AssertionError("Database changed during read-only probe")
    return {
        "invoice_count": row_count,
        "write_blocked": True,
        "sqlite_error": error_code,
        "message": error_message,
        "sha256_unchanged": before == after,
    }
