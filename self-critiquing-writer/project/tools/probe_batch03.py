"""Execute all 20 pinned tasks on the real graph; save reproducible traces."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from technical_writer.graph import run_offline
from technical_writer.graph_fixtures import GRAPH_CORPUS_SHA256
from technical_writer.fixtures import CORPUS_SHA256
from technical_writer.registry import load_pinned_registry


def deny_network(event, args):
    if event in {"socket.connect", "socket.connect_ex", "socket.getaddrinfo",
                 "socket.gethostbyname", "socket.gethostbyname_ex"}:
        raise RuntimeError("Batch 03 probe forbids network")


def stable_trace(result):
    # Runtime ledger retains actual elapsed_ms; omit nondeterministic measurements
    # in reproducible snapshots rather than replacing them with invented values.
    value = result.model_dump(mode="json")
    for entry in value["report"]["usage"]["entries"]:
        del entry["elapsed_ms"]
    # The report contains the actual immutable drafts, critiques and revisions.
    # Avoid repeating their bytes in per-round views; retain complete linkage.
    value["rounds"] = [{"round": row["draft"]["round"], "attributions": row["attributions"],
                        "searches": row["searches"]} for row in value["rounds"]]
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir", type=Path, default=ROOT / "results")
    out = p.parse_args().results_dir
    out.mkdir(parents=True, exist_ok=True)
    sys.addaudithook(deny_network)
    rows = []
    for task in load_pinned_registry().values():
        result = run_offline(task.id)
        report = result.report
        assert report.usage.provider_attempts == 0 and report.usage.configured_live_cost_microusd is None
        rows.append({"task_id": task.id, "split": task.split, "task_fingerprint": task.fingerprint(),
            "drafts": len(report.drafts), "critiques": len(report.critiques), "revisions": len(report.revisions),
            "draft_fingerprints": [d.fingerprint for d in report.drafts],
            "scripted_scores": [str(c.overall) for c in report.critiques],
            "selected_round": report.selected_round, "stop_reason": report.stop_reason,
            "search_attempts": report.usage.attempts_search, "model_attempts": report.usage.attempts_model,
            "provider_attempts": report.usage.provider_attempts, "configured_live_cost_microusd": None,
            "evidence_ids": [e.evidence_id for e in result.evidence],
            "new_revision_evidence_ids": list(result.searches[-1].new_evidence_ids),
            "scripted_units": report.usage.scripted.model_dump(mode="json")})
        if task.id in ("T01", "T02", "T03"):
            trace = {"schema_version": 1, "provenance": "scripted_not_measured",
                     "elapsed_ms_omitted_for_determinism": True, "trace": stable_trace(result)}
            (out / f"batch03-trace-{task.id}.json").write_text(json.dumps(trace, indent=2) + "\n")
    keys = ("drafts", "critiques", "revisions", "search_attempts", "model_attempts", "provider_attempts")
    probe = {"schema_version": 1, "status": "pass", "provenance": "scripted_not_measured",
             "scope": "actual compiled LangGraph, all 20 public pinned tasks, three complete representative traces",
             "corpus_sha256": CORPUS_SHA256, "graph_corpus_sha256": GRAPH_CORPUS_SHA256,
             "rows": rows, "totals": {key: sum(r[key] for r in rows) for key in keys},
             "trace_tasks": ["T01", "T02", "T03"], "real_provider_cost": None, "human_calibration": "Pending"}
    (out / "batch03-probe.json").write_text(json.dumps(probe, indent=2) + "\n")


if __name__ == "__main__":
    main()
