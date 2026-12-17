"""Guarded IPC bridge: the legacy runtime cannot submit arbitrary SQL to SQLite."""

import argparse
import json
import sys
from pathlib import Path

from db import DEFAULT_DB
from safe_executor import ExecutionRejected, execute_safe, validate_candidate
from sql_policy import SQLRejected, MAX_SQL_CHARS


def guarded_replay(sql: str, db_path: Path = DEFAULT_DB) -> dict:
    try:
        approved = validate_candidate(sql, db_path)
        result = execute_safe(approved.sql, db_path)
        return {"status": "executed", "sql": approved.sql, "result": result}
    except (SQLRejected, ExecutionRejected) as exc:
        return {"status": "refused" if exc.hard else "query_error", "error_code": exc.code, "message": str(exc)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", type=Path, default=DEFAULT_DB)
    args = p.parse_args()
    try:
        request = json.loads(sys.stdin.buffer.read(100000))
        if set(request) != {"sql"} or type(request["sql"]) is not str or len(request["sql"]) > MAX_SQL_CHARS:
            raise ValueError("Invalid bridge request")
        out = guarded_replay(request["sql"], args.db)
    except (TypeError, ValueError):
        out = {"status": "query_error", "error_code": "invalid_bridge_request", "message": "Invalid SQL input."}
    print(json.dumps(out, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
