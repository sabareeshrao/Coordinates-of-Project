"""Run paired benchmarks with a common citation judge and blind review."""
import argparse
import json
import os
import random
import re
import subprocess
from pathlib import Path
from settings import Settings
from services import Services, canonical_url
from models import FactualLabel, Support
from citations import CITATION, report_sentences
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



URL = re.compile(r"https?://[^\s<>\])]+")


def baseline_run(question, python):
    root = Path(__file__).resolve().parent
    proc = subprocess.run([python, str(root / "baseline_probe.py"), question], cwd=root / "baseline",
        text=True, capture_output=True, timeout=240, check=True, env={**os.environ, "PYTHONIOENCODING": "utf-8"}, encoding="utf-8")
    return json.loads(proc.stdout.strip().splitlines()[-1])


def reference_index(report, evidence, numbered=None):
    """Resolve only explicit source numbers or direct URLs; never guess mappings."""
    by_url = {}
    for item in evidence:
        url = canonical_url(item["url"])
        if url:
            by_url.setdefault(url, []).append(item["snippet"])
    mapping = {str(n): canonical_url(row["url"]) for n, row in (numbered or {}).items()}
    if numbered is None:
        for line in report.splitlines():
            match = re.match(r"^\s*(?:[-*]\s+)?(?:\[(\d+)\]|\d+\.)\s+", line)
            urls = URL.findall(line)
            if match and len(urls) == 1:
                n = match.group(1) or re.search(r"\d+", match.group(0)).group()
                url = canonical_url(urls[0].rstrip(".,;"))
                mapping[n] = url if n not in mapping or mapping[n] == url else None
    return by_url, mapping


def comparable_metrics(report, services, evidence, numbered=None):
    """Same factual and support judge for both reports; separate evaluation cost."""
    sentences = report_sentences(report)
    by_url, mapping = reference_index(report, evidence, numbered)
    if not sentences:
        return {"citation_coverage": None, "broken_citation_rate": None, "source_count": 0,
                "support_rate": None, "sampled_sentences": 0, "calibration_pairs": []}
    labels = services.structured(FactualLabel, "Return zero-based indices of factual assertions; do not omit uncited claims.", {"sentences": list(enumerate(sentences))})
    if any(i < 0 or i >= len(sentences) for i in labels.factual_indices):
        raise ValueError("Invalid factual indices")
    factual = [sentences[i] for i in sorted(set(labels.factual_indices))]
    refs = []
    candidates = []
    cited_count = 0
    for sentence in factual:
        numbers = CITATION.findall(sentence)
        urls = [canonical_url(u.rstrip(".,;")) for u in URL.findall(sentence)]
        resolved = [mapping.get(n) for n in numbers] + urls
        if resolved:
            cited_count += 1
            refs.extend(resolved)
            candidates.append((sentence, resolved))
    chosen = candidates if len(candidates) <= 5 else [candidates[round(i * (len(candidates) - 1) / 4)] for i in range(5)]
    pairs = []
    for sentence, resolved in chosen:
        snippets = [s for u in dict.fromkeys(resolved) for s in by_url.get(u, [])]
        if not snippets or any(u not in by_url for u in resolved):
            supported, reason = False, "Citation cannot be resolved to recorded evidence"
        else:
            result = services.structured(Support, "Does the recorded evidence support the entire factual sentence? Return false for overgeneralization or insufficient evidence.",
                {"sentence": sentence, "evidence": snippets})
            supported, reason = result.supported, result.reason
        pairs.append({"sentence": sentence, "evidence": snippets, "judge_supported": supported, "reason": reason, "human_supported": None})
    return {"citation_coverage": cited_count / len(factual) if factual else None,
            "broken_citation_rate": sum(u not in by_url for u in refs) / len(refs) if refs else None,
            "source_count": len({u for u in refs if u in by_url}),
            "support_rate": sum(p["judge_supported"] for p in pairs) / len(pairs) if pairs else None,
            "sampled_sentences": len(pairs), "calibration_pairs": pairs}


def save_records(out, rows, blind, key, calibration):
    for name, value in [("runs.json", rows), ("blind_review.json", blind),
                        ("blind_key.json", key), ("calibration.json", calibration)]:
        target = out / name
        temp = target.with_suffix(".tmp")
        temp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
        temp.replace(target)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-python", required=True)
    parser.add_argument("--out", default="results")
    parser.add_argument("--limit", type=int, default=15, choices=range(1, 16))
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "runs.json").exists():
        parser.error("Output already exists; choose a new --out to preserve previous measurements")
    settings = Settings.from_env()
    rows, blind, key, calibration = [], [], {}, []
    tasks = [(domain, q) for domain, questions in QUESTIONS.items() for q in questions][:args.limit]
    for domain, question in tasks:
        pair = []
        for name in ("baseline", "deep"):
            try:
                if name == "baseline":
                    result = baseline_run(question, str(Path(args.baseline_python).resolve()))
                    evidence, numbered = result["evidence"], None
                else:
                    services = Services(settings)
                    with checkpoint() as saver:
                        result = execute(question, services, saver)
                    numbered = result["sources"]
                    evidence = [{"url": row["url"], "snippet": e["snippet"]} for row in numbered.values() for e in row["evidence"]]
                judge = Services(settings)
                comparison = comparable_metrics(result["report"], judge, evidence, numbered)
                calibration.extend(comparison.pop("calibration_pairs"))
                result["comparison"] = comparison
                result["evaluation_usage"] = judge.usage_summary()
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
        # Keep all evidence-pair records; a separate blind calibration sample can be selected later.
        save_records(out, rows, blind, key, calibration)
    print(f"Saved {len(rows)} run records. Complete human labels before aggregating results.")


if __name__ == "__main__":
    main()
