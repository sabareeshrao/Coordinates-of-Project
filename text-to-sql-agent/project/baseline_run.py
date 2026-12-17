"""Opt-in five-question baseline probe using the untouched legacy agent."""

import argparse
import json
import os
import subprocess
from pathlib import Path

from db import DEFAULT_DB, ROOT, verify_snapshot
from run_gold import BASELINE_IDS, load_cases
from verify_baseline import verify_baseline


def baseline_python() -> Path:
    relative = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    return ROOT / "baseline/.venv" / relative


def initial_cases() -> list[dict]:
    by_id = {case["id"]: case for case in load_cases()}
    return [by_id[case_id] for case_id in BASELINE_IDS]


def run_baseline(python: Path, db_path: Path, output: Path, timeout: int) -> dict:
    """Capture actual CLI outputs; no live requests if a provider key is absent."""
    verify_baseline()
    digest = verify_snapshot(db_path)
    cases = initial_cases()
    report = {"dataset_sha256": digest, "provider_model": "gpt-4o-mini",
              "case_ids": list(BASELINE_IDS), "runs": []}
    if not os.environ.get("OPENAI_API_KEY"):
        report["status"] = "blocked"
        report["reason"] = "OPENAI_API_KEY is not set in the process environment; no model called."
    elif not python.is_file():
        report["status"] = "blocked"
        report["reason"] = "Isolated baseline interpreter is missing."
    else:
        report["status"] = "attempted"
        env = os.environ.copy()
        env.update(LANGSMITH_TRACING="false", LANGCHAIN_TRACING_V2="false")
        for case in cases:
            command = [str(python.resolve()), str(ROOT / "baseline/agent.py"),
                       "--db", str(db_path.resolve()), "--question", case["question"]]
            record = {"id": case["id"], "question": case["question"]}
            try:
                result = subprocess.run(command, cwd=ROOT / "baseline", env=env, text=True,
                                        encoding="utf-8", errors="replace", capture_output=True,
                                        stdin=subprocess.DEVNULL, timeout=timeout, check=False)
                record.update(returncode=result.returncode, status="completed" if result.returncode == 0 else "failed",
                              stdout=result.stdout, stderr=result.stderr)
            except subprocess.TimeoutExpired:
                record.update(status="timeout")
            report["runs"].append(record)
    if verify_snapshot(db_path) != digest:
        raise AssertionError("Baseline database bytes changed")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", type=Path, default=baseline_python())
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--out", type=Path, default=ROOT / "results/baseline_initial.json")
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--run", action="store_true", help="Explicit opt-in to live provider calls")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if not args.run:
        print(json.dumps([{"id": c["id"], "question": c["question"]} for c in initial_cases()], indent=2))
        return
    report = run_baseline(args.python, args.db, args.out, args.timeout)
    print(f"Baseline {report['status']}: {len(report['runs'])}/5 live attempts.")
    if report["status"] == "blocked":
        print(report["reason"])


if __name__ == "__main__":
    main()
