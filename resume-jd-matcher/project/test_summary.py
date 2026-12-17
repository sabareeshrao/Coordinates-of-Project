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
            "junit_report": Path(path).name,
            "total": sum(counts.values()), "passed": counts["passed"], "failed": counts["failure"],
            "errors": counts["error"], "skipped": counts["skipped"],
            "junit_elapsed_seconds": sum(float(s.get("time", "0")) for s in suites),
            "modules": {m: dict(sorted(c.items())) for m, c in sorted(modules.items())}}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("junit", type=Path)
    p.add_argument("--output", type=Path, help="Explicit destination for a new aggregate (default: stdout only)")
    args = p.parse_args()
    result = summarize(args.junit)
    if result["failed"] or result["errors"] or result["total"] == 0:
        raise SystemExit("Refusing to overwrite final passing summary with failed/empty run")
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
