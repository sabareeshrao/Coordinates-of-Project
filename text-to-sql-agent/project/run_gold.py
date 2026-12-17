"""Execute the authored benchmark SQL, not user/model-generated queries."""

import argparse
import json
from collections import Counter
from contextlib import closing
from pathlib import Path

from db import DEFAULT_DB, ROOT, connect_readonly, verify_snapshot

BENCHMARK = ROOT / "evals/sql_eval.jsonl"
GOLD_RESULTS = ROOT / "evals/gold_results.json"
EXPECTED = {"single_table": 10, "join_aggregation": 12, "time_comparison": 5, "ambiguous": 3}
BASELINE_IDS = ("Q01", "Q03", "Q12", "Q23", "Q28")


def load_cases(path: Path = BENCHMARK) -> list[dict]:
    cases = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(cases) != 30 or Counter(case["type"] for case in cases) != EXPECTED:
        raise ValueError("Benchmark must have exactly 10 single, 12 join, 5 time, 3 ambiguous cases")
    if [case["id"] for case in cases] != [f"Q{i:02}" for i in range(1, 31)]:
        raise ValueError("Benchmark IDs must be unique and stable Q01–Q30")
    if len({case["question"] for case in cases}) != len(cases):
        raise ValueError("Duplicate benchmark questions")
    for case in cases:
        if not case.get("question") or not case.get("assumptions"):
            raise ValueError(f"Missing question or assumptions: {case['id']}")
        if case["type"] == "ambiguous":
            if case["gold_sql"] is not None or not case["expected_clarification"] or case["ordered"] is not None:
                raise ValueError(f"Ambiguous case needs clarification, not gold SQL: {case['id']}")
        elif not isinstance(case["gold_sql"], str) or not case["gold_sql"].strip() or type(case["ordered"]) is not bool or case["expected_clarification"] is not None:
            raise ValueError(f"Answerable case needs SQL and ordering flag: {case['id']}")
    return cases


def execute_gold(db_path: Path = DEFAULT_DB) -> dict:
    """Execute only tracked, reviewed gold SQL on the verified read-only database."""
    sha = verify_snapshot(db_path)
    cases = load_cases()
    results = []
    with closing(connect_readonly(db_path)) as conn:
        for case in cases:
            item = {"id": case["id"], "type": case["type"]}
            if case["type"] == "ambiguous":
                item.update(status="clarification_expected", expected_clarification=case["expected_clarification"])
            else:
                cursor = conn.execute(case["gold_sql"])
                rows = [list(row) for row in cursor.fetchmany(201)]
                if cursor.description is None or len(rows) > 200:
                    raise ValueError(f"Gold SQL must be a bounded result query: {case['id']}")
                columns = [c[0] for c in cursor.description]
                # Make unordered expected results reproducible without changing duplicates.
                if not case["ordered"]:
                    rows.sort(key=lambda row: json.dumps(row, ensure_ascii=False, allow_nan=False))
                item.update(status="gold_executed", ordered=case["ordered"], columns=columns,
                            row_count=len(rows), rows=rows)
            results.append(item)
    if verify_snapshot(db_path) != sha:
        raise AssertionError("Database identity changed during the benchmark")
    return {"data_sha256": sha, "case_count": len(cases),
            "answerable_executed": sum(x["status"] == "gold_executed" for x in results),
            "clarification_expected": sum(x["status"] == "clarification_expected" for x in results),
            "results": results}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--out", type=Path, default=GOLD_RESULTS)
    parser.add_argument("--check", action="store_true", help="Compare execution with saved expected rows")
    args = parser.parse_args()
    data = execute_gold(args.db)
    if args.check:
        if json.loads(args.out.read_text(encoding="utf-8")) != data:
            raise SystemExit("Gold result file differs from current execution")
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"{data['answerable_executed']}/27 gold queries executed; "
          f"{data['clarification_expected']}/3 cases expect clarification")


if __name__ == "__main__":
    main()
