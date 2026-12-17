"""Acceptance tests use the exact official local database, without model calls."""

import json
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from decimal import Decimal
from pathlib import Path

import pytest
import sqlglot
from sqlglot import exp

from baseline_run import initial_cases, run_baseline
from db import DEFAULT_DB, ROOT, SOURCE, connect_readonly, inspect_snapshot, prove_readonly, verify_snapshot
from download import install_snapshot
from run_gold import EXPECTED, GOLD_RESULTS, execute_gold, load_cases
from verify_baseline import verify_baseline


def test_baseline_bytes_unchanged():
    assert len(verify_baseline()) == 6


def test_actual_snapshot_identity():
    assert verify_snapshot(DEFAULT_DB) == SOURCE["sha256"]


def test_verified_offline_install_with_special_uri_characters(tmp_path):
    db = tmp_path / "path # with spaces %.db"
    assert install_snapshot(db, DEFAULT_DB) == SOURCE["sha256"]
    with closing(connect_readonly(db)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM Invoice").fetchone() == (412,)
    assert install_snapshot(db) == SOURCE["sha256"]


def test_invalid_existing_snapshot_not_overwritten(tmp_path):
    db = tmp_path / "bad.db"
    db.write_bytes(b"invalid")
    with pytest.raises(ValueError, match="size mismatch"):
        install_snapshot(db, DEFAULT_DB)
    assert db.read_bytes() == b"invalid"


def test_invalid_offline_copy_not_installed(tmp_path):
    source = tmp_path / "corrupt.db"
    source.write_bytes(b"0" * SOURCE["size_bytes"])
    db = tmp_path / "destination.db"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        install_snapshot(db, source)
    assert not db.exists()
    assert not list(tmp_path.glob("*.part"))


def test_missing_db_never_created(tmp_path):
    absent = tmp_path / "missing.db"
    with pytest.raises(FileNotFoundError):
        connect_readonly(absent)
    assert not absent.exists()


def test_snapshot_actual_schema_and_dates():
    actual = inspect_snapshot()
    assert actual["table_count"] == 11
    assert actual["quick_check"] == actual["foreign_key_check"] == "ok"
    assert actual["invoice_count"] == 412
    assert actual["invoice_date_min"] == "2009-01-01 00:00:00"
    assert actual["invoice_date_max"] == "2013-12-22 00:00:00"
    assert {table["name"] for table in actual["tables"]} == {
        "Album", "Artist", "Customer", "Employee", "Genre", "Invoice", "InvoiceLine",
        "MediaType", "Playlist", "PlaylistTrack", "Track"
    }
    invoice_line = next(t for t in actual["tables"] if t["name"] == "InvoiceLine")
    assert {c["name"] for c in invoice_line["columns"]} >= {"InvoiceId", "TrackId", "UnitPrice", "Quantity"}


def test_mode_ro_itself_blocks_write_and_digest_stays_same():
    proof = prove_readonly()
    assert proof["write_blocked"] and proof["sha256_unchanged"]
    assert proof["sqlite_error"] == "SQLITE_READONLY"


def test_readonly_helper_also_disables_writes():
    with closing(connect_readonly()) as conn:
        assert conn.execute("PRAGMA query_only").fetchone() == (1,)
        with pytest.raises(sqlite3.OperationalError):
            conn.execute("UPDATE Invoice SET Total = 0")
    assert verify_snapshot() == SOURCE["sha256"]


def test_benchmark_inventory_and_clarifications():
    cases = load_cases()
    assert Counter(c["type"] for c in cases) == EXPECTED
    for case in cases[-3:]:
        assert case["gold_sql"] is None and case["expected_clarification"].endswith("?")
    for case in cases[:27]:
        assert case["expected_clarification"] is None
        assert type(case["ordered"]) is bool
        parsed = sqlglot.parse(case["gold_sql"], read="sqlite")
        assert len(parsed) == 1 and isinstance(parsed[0], exp.Select)


def test_all_gold_sql_reexecutes_and_matches_saved_rows():
    actual = execute_gold()
    assert actual["answerable_executed"] == 27
    assert actual["clarification_expected"] == 3
    assert actual == json.loads(GOLD_RESULTS.read_text(encoding="utf-8"))


def test_revenue_demo_against_independent_python_aggregation():
    # Independent aggregation from raw facts and lookup maps, not Q23 SQL.
    with closing(connect_readonly()) as conn:
        genres = dict(conn.execute("SELECT GenreId, Name FROM Genre"))
        tracks = dict(conn.execute("SELECT TrackId, GenreId FROM Track"))
        invoices = dict(conn.execute("SELECT InvoiceId, InvoiceDate FROM Invoice"))
        latest = max(int(date[:4]) for date in invoices.values())
        sums = defaultdict(Decimal)
        for invoice_id, track_id, unit_price, qty in conn.execute(
            "SELECT InvoiceId, TrackId, UnitPrice, Quantity FROM InvoiceLine"
        ):
            genre_id = tracks[track_id]
            if genre_id is not None:
                sums[(int(invoices[invoice_id][:4]), genre_id)] += Decimal(str(unit_price)) * qty
    ranks = sorted((gid for yr, gid in sums if yr == latest),
                   key=lambda gid: (-sums[(latest, gid)], gid))[:5]
    expected = []
    for gid in ranks:
        current, prior = sums[(latest, gid)], sums[(latest - 1, gid)]
        expected.append([genres[gid], latest, float(current), latest-1, float(prior), float(current-prior)])
    actual = next(r["rows"] for r in execute_gold()["results"] if r["id"] == "Q23")
    assert actual == expected


def test_revenue_consistency_across_country_and_media_groups():
    with closing(connect_readonly()) as conn:
        actual = sum(Decimal(str(price))*qty for price, qty in conn.execute("SELECT UnitPrice, Quantity FROM InvoiceLine"))
    results = {r["id"]: r for r in execute_gold()["results"]}
    for case_id in ("Q11", "Q15"):
        assert sum(Decimal(str(row[1])) for row in results[case_id]["rows"]) == actual


def test_baseline_plan_and_no_key_no_provider(monkeypatch, tmp_path):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert [c["id"] for c in initial_cases()] == ["Q01", "Q03", "Q12", "Q23", "Q28"]
    result = run_baseline(tmp_path/"missing-python", DEFAULT_DB, tmp_path/"report.json", 1)
    assert result["status"] == "blocked"
    assert result["runs"] == []
    assert "OPENAI_API_KEY" in result["reason"]
