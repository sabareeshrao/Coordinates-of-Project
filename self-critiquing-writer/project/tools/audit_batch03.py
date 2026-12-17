"""Independent stdlib reconciliation of captured Batch 03 results."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--results-dir", type=Path, default=ROOT / "results")
    out = p.parse_args().results_dir
    probe = json.loads((out / "batch03-probe.json").read_bytes())
    require(probe["status"] == "pass" and probe["provenance"] == "scripted_not_measured", "provenance")
    for source, module, constant in (("corpus", "fixtures", "CORPUS_SHA256"),
                                     ("graph-corpus", "graph_fixtures", "GRAPH_CORPUS_SHA256")):
        pin = re.search(rf'^{constant} = "([a-f0-9]{{64}})"$', (ROOT / f"src/technical_writer/{module}.py").read_text(), re.M)
        sha = hashlib.sha256((ROOT / f"evals/{source}.jsonl").read_bytes()).hexdigest()
        require(pin and pin.group(1) == sha == probe[constant.lower()], "corpus pin mismatch")
    rows = probe["rows"]
    tasks = [json.loads(line) for line in (ROOT / "evals/tasks.jsonl").read_text().splitlines()]
    require([r["task_id"] for r in rows] == [t["id"] for t in tasks] == [f"T{i:02d}" for i in range(1,21)], "task inventory")
    for row, task in zip(rows, tasks, strict=True):
        require(row["task_fingerprint"] == digest(task) and row["split"] == task["split"], "task identity")
        scores = list(map(Decimal, row["scripted_scores"]))
        require(len(scores) == row["drafts"] == row["critiques"] == 2 and row["revisions"] == 1, "round inventory")
        expected = "quality_threshold" if scores[1] >= 8 else "diminishing_returns"
        require(row["stop_reason"] == expected and (scores[1] >= 8 or scores[1]-scores[0] < Decimal("0.3")), "stop decision")
        require(row["selected_round"] == max(range(len(scores)), key=scores.__getitem__), "best eligible round")
        require(len(set(row["draft_fingerprints"])) == 2, "fingerprints differ")
        require(len(row["evidence_ids"]) == 2 and row["new_revision_evidence_ids"] == row["evidence_ids"][1:], "new evidence")
        require(row["search_attempts"] == row["model_attempts"] == 4 and row["provider_attempts"] == 0, "attempt counts")
        require(row["scripted_units"] == {"input_tokens":400,"output_tokens":160,"search_credits":4,"embedding_tokens":0}, "scripted usage")
        require(row["configured_live_cost_microusd"] is None, "no invented cost")
    for key, value in probe["totals"].items():
        require(sum(r[key] for r in rows) == value, "totals")
    require(probe["real_provider_cost"] is None and probe["human_calibration"] == "Pending", "no live claim")
    for row in rows[:3]:
        sample = json.loads((out / f"batch03-trace-{row['task_id']}.json").read_bytes())
        require(sample["provenance"] == "scripted_not_measured" and sample["elapsed_ms_omitted_for_determinism"], "trace provenance")
        tr = sample["trace"]
        r = tr["report"]
        ev = {e["evidence_id"]: e for e in tr["evidence"]}
        require(list(ev) == row["evidence_ids"], "trace evidence inventory")
        for eid, e in ev.items():
            require(e["origin"] == "scripted_fixture" and e["task_id"] == row["task_id"], "evidence provenance")
            require(eid == "E-" + digest({k:e[k] for k in ("url","excerpt","origin")}), "evidence identity")
            require(e["source_id"] == "S-" + digest(e["url"]), "source identity")
        require([digest(d) for d in r["drafts"]] == row["draft_fingerprints"], "draft identity")
        for i, (d,c) in enumerate(zip(r["drafts"],r["critiques"],strict=True)):
            require(d["round"] == c["round"] == i and c["draft_fingerprint"] == digest(d), "round links")
            body = "\n\n".join(claim["text"] for claim in d["claims"])
            require(len((d["title"]+" "+body).split()) <= 700, "word cap")
            require(all(issue["quote"] in body for issue in c["issues"]), "critic quote")
            require(set(c["scores"]) == {"correctness","completeness","clarity","evidence","concision"} and all(type(n) is int and 1 <= n <= 10 for n in c["scores"].values()), "score criteria")
            require(Decimal(sum(c["scores"].values())) / 5 == Decimal(row["scripted_scores"][i]), "mean arithmetic")
            expected = [(j, cite["evidence_id"], cite["quote"]) for j,claim in enumerate(d["claims"],1) for cite in claim["citations"]]
            actual = [(a["claim"],a["evidence_id"],a["quote"]) for a in tr["rounds"][i]["attributions"]]
            require(expected == actual and all(quote in ev[eid]["excerpt"] for _,eid,quote in actual), "citation evidence")
        rev = r["revisions"][0]
        require(rev["draft"] == r["drafts"][1] and rev["previous_draft_fingerprint"] == digest(r["drafts"][0]), "revision links")
        require({c["issue_id"] for c in rev["changes"]} == {i["id"] for i in r["critiques"][0]["issues"]}, "changelog")
        require(r["drafts"][0]["claims"][0] in r["drafts"][1]["claims"], "preserved claim")
        require([n["stage"] for n in tr["nodes"]] == ["initial_search","actor","critic","revision_search","revisor","critic","finalize"], "node sequence")
        require([s["status"] for s in tr["searches"]] == ["retrieved","duplicate_only","duplicate_only","retrieved"], "search sequence")
        require(tr["searches"][-1]["new_evidence_ids"] == row["new_revision_evidence_ids"], "revision search link")
        require([i for n in tr["nodes"] for i in n["attempts"]] == list(range(1,9)), "attempt linkage")
        require(r["selected_round"] == row["selected_round"] and r["stop_reason"] == row["stop_reason"], "trace stop")
        require(all(e["status"] == "ok" and e["measurement"] == "scripted" and "elapsed_ms" not in e for e in r["usage"]["entries"]), "usage provenance")
    xml = ET.parse(out / "batch03-pytest.xml").getroot()
    suite = xml.find("testsuite") if xml.tag == "testsuites" else xml
    require(suite is not None and all(int(suite.get(k,-1)) == 0 for k in ("errors","failures","skipped")), "pytest result")
    tests = int(suite.get("tests",0))
    new = sum(1 for x in suite.iter("testcase") if "test_batch03" in x.attrib.get("classname",""))
    require(tests >= 259 and new >= 90 and tests - new >=169, "test inventory")
    print(json.dumps({"status":"pass", "task_graph_runs":20, "complete_traces":3,
        "stop_reasons":dict(Counter(r["stop_reason"] for r in rows)), "totals":probe["totals"],
        "pytest_passed":tests, "new_batch03_tests":new, "real_provider_attempts":0}, indent=2))


if __name__ == "__main__":
    main()
