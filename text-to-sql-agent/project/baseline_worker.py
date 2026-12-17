"""Run in the isolated legacy interpreter. Original baseline files stay untouched.

Only the runtime database tool's _execute method is externally instrumented:
model-suggested SQL passes through the same enhanced deterministic execution
policy. The original model, toolkit, prompt and SQLDatabase.run formatting stay.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent


def import_original():
    spec = importlib.util.spec_from_file_location("preserved_baseline", ROOT / "baseline/agent.py")
    original = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(original)
    return original


def install_guarded_tool(db, enhanced_python: Path, db_path: Path):
    from sqlalchemy.exc import SQLAlchemyError
    trace = []

    def execute(command, fetch="all", *, parameters=None, execution_options=None):
        # QuerySQLDataBaseTool calls db.run_no_throw -> original db.run -> this
        # bound instance hook. SQLAlchemy metadata discovery is not model SQL.
        start = perf_counter()
        if not isinstance(command, str) or fetch not in ("all", "one") or parameters or execution_options:
            trace.append({"status": "refused", "error_code": "unsupported_tool_input"})
            raise SQLAlchemyError("Unsupported query tool input.")
        entry = {"candidate_sha256": hashlib.sha256(command.encode()).hexdigest()}
        try:
            result = subprocess.run([str(enhanced_python), str(ROOT / "baseline_bridge.py"), "--db", str(db_path)],
                                    input=json.dumps({"sql": command}), encoding="utf-8", capture_output=True,
                                    timeout=15, check=True)
            details = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, ValueError):
            details = {"status": "query_error", "error_code": "bridge_failure", "message": "Guarded executor unavailable."}
        entry.update(details, latency_ms=round((perf_counter() - start) * 1000, 3))
        trace.append(entry)
        if details["status"] != "executed":
            raise SQLAlchemyError(details["message"])
        data = details["result"]
        rows = data["rows"][:1] if fetch == "one" else data["rows"]
        # Match the legacy _execute row mappings; the original run method still
        # performs its own string truncation and tuple rendering.
        return [dict(zip(data["columns"], row)) for row in rows]

    db._execute = execute
    return trace


def worker(db_path, enhanced_python, question=None, smoke=False):
    original = import_original()
    if smoke:
        from langchain_community.utilities import SQLDatabase
        db = SQLDatabase.from_uri(original.sqlite_uri(str(db_path), read_only=True))
        trace = install_guarded_tool(db, enhanced_python, db_path)
        count = db.run_no_throw("SELECT COUNT(*) FROM Track")
        denied = db.run_no_throw("SELECT Email FROM Customer")
        return {"status": "smoke_completed", "legacy_python": sys.version.split()[0],
                "original_sql_database_tool_output": count, "denial_output": denied, "tool_trace": trace}
    if not os.environ.get("OPENAI_API_KEY", "").strip():
        return {"status": "pending", "reason": "OPENAI_API_KEY absent; no provider call."}
    start = perf_counter()
    trace = []
    try:
        agent, db = original.build_agent(str(db_path), read_only=True)
        trace = install_guarded_tool(db, enhanced_python, db_path)
        answer = agent.invoke({"input": question})
        return {"status": "completed", "answer": answer["output"], "tool_trace": trace,
                "latency_ms": round((perf_counter() - start) * 1000, 3)}
    except Exception as exc:
        return {"status": "failed", "error_type": type(exc).__name__, "tool_trace": trace,
                "latency_ms": round((perf_counter() - start) * 1000, 3)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", type=Path, required=True)
    p.add_argument("--enhanced-python", type=Path, required=True)
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--question")
    args = p.parse_args()
    if not args.smoke and not args.question:
        p.error("Provide a question or smoke mode.")
    result = worker(args.db, args.enhanced_python, args.question, args.smoke)
    print("B5_RECORD:" + json.dumps(result, allow_nan=False, ensure_ascii=False))


if __name__ == "__main__":
    main()
