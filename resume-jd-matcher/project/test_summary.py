"""Convert a local pytest JUnit report into a sanitized aggregate artifact."""
import argparse
from collections import Counter
import json
from pathlib import Path
import xml.etree.ElementTree as ET

def summarize(path):
    root = ET.parse(path).getroot()
    counts = Counter()
    modules = {}
    for case in root.iter("testcase"):
        outcome = next((k for k in ("failure", "error", "skipped") if case.find(k) is not None), "passed")
        counts[outcome] += 1
        module = case.get("classname", "unknown").split(".")[-1]
        modules.setdefault(module, Counter())[outcome] += 1
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    return {"scope": "Actual local pytest run, no provider efficacy claims; aggregate only.",
            "command": "uv run --locked pytest -q --junitxml=results/batch5-pytest.xml",
            "total": sum(counts.values()), "passed": counts["passed"], "failed": counts["failure"],
            "errors": counts["error"], "skipped": counts["skipped"],
            "junit_elapsed_seconds": sum(float(s.get("time", "0")) for s in suites),
            "modules": {m: dict(sorted(c.items())) for m, c in sorted(modules.items())}}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("junit", type=Path)
    args = p.parse_args()
    result = summarize(args.junit)
    target = Path(__file__).resolve().parent / "evals/batch5_test_summary.json"
    if result["failed"] or result["errors"] or result["total"] == 0:
        raise SystemExit("Refusing to overwrite final passing summary with failed/empty run")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
