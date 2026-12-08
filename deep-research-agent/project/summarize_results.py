"""Aggregate real benchmark records without replacing missing values with zero."""
import argparse
import json
from pathlib import Path
from statistics import mean


def average(values):
    measured = [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]
    return (mean(measured), len(measured)) if measured else (None, 0)


def load_json(directory, name):
    return json.loads((directory / name).read_text(encoding="utf-8"))


def summarize(directory):
    rows = load_json(directory, "runs.json")
    blind = load_json(directory, "blind_review.json")
    key = load_json(directory, "blind_key.json")
    calibration = load_json(directory, "calibration.json")
    labels = [p for p in calibration if isinstance(p.get("human_supported"), bool)]
    output = ["# Measured benchmark results", "", "Missing measurements are N/A; averages show the number of measured runs.",
              "", "| Metric | Baseline | Enhanced |", "|---|---:|---:|"]
    specs = [("Citation coverage", "comparison", "citation_coverage", 100, "%"),
             ("Broken-citation rate", "comparison", "broken_citation_rate", 100, "%"),
             ("Sampled supported-citation rate", "comparison", "support_rate", 100, "%"),
             ("Resolved cited sources", "comparison", "source_count", 1, ""),
             ("Latency (seconds)", "metrics", "latency_seconds", 1, ""),
             ("Estimated cost (USD)", "metrics", "estimated_cost_usd", 1, "")]
    for label, group, field, scale, suffix in specs:
        cells = []
        for system in ("baseline", "deep"):
            value, n = average([r.get(group, {}).get(field) for r in rows if r["system"] == system and r["verdict"] in ("baseline", "passed")])
            cells.append("N/A" if value is None else f"{value * scale:.4g}{suffix} (n={n})")
        output.append(f"| {label} | {cells[0]} | {cells[1]} |")
    for system in ("baseline", "deep"):
        group = [r for r in rows if r["system"] == system]
        good = sum(r["verdict"] in ("baseline", "passed") and bool(r["report"]) for r in group)
        ratings = [r["quality_1_to_5"] for r in blind if key.get(r["id"]) == system and isinstance(r.get("quality_1_to_5"), int) and 1 <= r["quality_1_to_5"] <= 5]
        output.append(f"\n- {system}: {good}/{len(group)} reports returned; blind quality " + (f"{mean(ratings):.2f}/5 (n={len(ratings)})" if ratings else "pending"))
    agreement = sum(p["human_supported"] == p["judge_supported"] for p in labels) / len(labels) if labels else None
    output.append("\n- Judge agreement: " + (f"{agreement:.1%} (n={len(labels)}; minimum 20 requested)" if agreement is not None else "pending human calibration"))
    output.append("- Manual research timing: record separately; no manual timings inferred.")
    return "\n".join(output) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    directory = Path(args.out)
    (directory / "results.md").write_text(summarize(directory), encoding="utf-8")


if __name__ == "__main__":
    main()
