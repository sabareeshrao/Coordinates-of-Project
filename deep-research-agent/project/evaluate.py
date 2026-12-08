"""Run 15 paired benchmarks; save measured outputs and blind review sheets."""
import argparse
import json
import os
import random
import re
import subprocess
import time
from pathlib import Path
from settings import Settings
from services import Services
from models import FactualLabel, Support
from citations import report_sentences
from run import execute, checkpoint


QUESTIONS = {
    "technology": [
        "How are mid-size banks using AI agents in fraud operations?",
        "What are the tradeoffs of retrieval-augmented generation versus fine-tuning?",
        "What evidence supports or challenges AI coding assistant productivity gains?",
        "How do organizations mitigate indirect prompt injection in tool-using agents?",
        "What are the current challenges in evaluating autonomous AI agents?",
    ],
    "energy": [
        "What limits grid-scale lithium-ion battery storage adoption?",
        "What evidence exists for the cost competitiveness of offshore wind?",
        "How can grid interconnection queues constrain renewable deployment?",
        "What are the tradeoffs of heat pumps in cold climates?",
        "What are the challenges in recycling photovoltaic panels?",
    ],
    "health policy": [
        "What evidence supports telehealth access in rural communities?",
        "What are the limitations of clinical AI validation studies?",
        "What are the major barriers to interoperability of health records?",
        "How do heat-warning systems affect public health outcomes?",
        "What evidence supports community-based diabetes prevention programs?",
    ],
}


def baseline_run(question, python):
    start = time.perf_counter()
    proc = subprocess.run([python, "agent.py", "--query", question], cwd=Path(__file__).parent / "baseline",
        text=True, capture_output=True, timeout=180, check=True)
    report = proc.stdout.split("RESEARCH REPORT", 1)[-1].strip().strip("=").strip()
    return {"report": report, "verdict": "baseline", "metrics": {"latency_seconds": round(time.perf_counter() - start, 3), "estimated_cost_usd": None}}


def comparable_metrics(report, services, known_sources=None):
    sentences = report_sentences(report)
    if not sentences:
        return {"citation_coverage": None, "broken_citation_rate": None, "source_count": 0}
    labels = services.structured(FactualLabel, "Return zero-based indices of factual assertions.", {"sentences": list(enumerate(sentences))})
    factual = [sentences[i] for i in sorted(set(labels.factual_indices)) if 0 <= i < len(sentences)]
    pattern = r"\[\d+\]|https?://[^\s)]+"
    refs = re.findall(pattern, report)
    # Baseline sources are not verified fetched evidence; do not invent a support or broken-link score.
    return {"citation_coverage": sum(bool(re.search(pattern, s)) for s in factual) / len(factual) if factual else None,
        "broken_citation_rate": None, "source_count": len(set(re.findall(r"https?://[^\s)]+", report))) if known_sources is None else len(known_sources)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-python", required=True, help="Absolute path to Python in isolated baseline environment")
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    settings = Settings.from_env()
    rows, blind, key = [], [], {}
    for domain, questions in QUESTIONS.items():
        for question in questions:
            pair = []
            for name in ("baseline", "deep"):
                services = Services(settings)
                try:
                    if name == "baseline":
                        result = baseline_run(question, str(Path(args.baseline_python).resolve()))
                        result["metrics"].update(comparable_metrics(result["report"], services))
                    else:
                        with checkpoint() as saver:
                            result = execute(question, services, saver)
                        # Use the verifier metrics, including actual sampled support.
                    entry = {"domain": domain, "question": question, "system": name, **result}
                except Exception as exc:
                    entry = {"domain": domain, "question": question, "system": name, "verdict": "error", "report": "", "metrics": {}, "error_type": type(exc).__name__}
                rows.append(entry)
                pair.append(entry)
            random.SystemRandom().shuffle(pair)
            for row in pair:
                label = f"R{len(blind) + 1:02}"
                key[label] = row["system"]
                blind.append({"id": label, "question": question, "report": row["report"], "quality_1_to_5": None})
            (out / "runs.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
            (out / "blind_review.json").write_text(json.dumps(blind, ensure_ascii=False, indent=2), encoding="utf-8")
            (out / "blind_key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
    print(f"Saved {len(rows)} measured run records; fill blind ratings before reading blind_key.json.")


if __name__ == "__main__":
    main()
