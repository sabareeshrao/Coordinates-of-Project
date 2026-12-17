"""Independent stdlib artifact reconciliation; does not import the application."""

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    ev = args.results_dir
    provenance = json.loads((ROOT / "baseline/provenance.json").read_bytes())
    result = json.loads((ev / "baseline-preflight.json").read_bytes())
    check(len(provenance["files"]) == len(result["files"]) == 4, "baseline count mismatch")
    check(provenance["source_revision"] == result["source_revision"] == "23961cff61a42b52525f3b20b4094d8d2fba1744", "unexpected baseline revision")
    for source, measured in zip(provenance["files"], result["files"], strict=True):
        data = (ROOT / "baseline" / source["local_path"]).read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        check(len(data) == source["bytes"] == measured["bytes"], "baseline byte count mismatch")
        check(blob == source["git_blob_sha"] == measured["git_blob"], "Git blob mismatch")
        check(digest(data) == source["sha256"] == measured["sha256"], "SHA-256 mismatch")
    check(result["status"] == "offline_preflight_passed" and result["provider_calls"] == 0, "baseline preflight failed")
    check(sum(r["syntax_compiled_cells"] for r in result["notebooks"]) == 23, "notebook syntax inventory mismatch")
    check(sum(r["skipped_install_magic_cells"] for r in result["notebooks"]) == 2, "magic cell inventory mismatch")
    check(result["original_routing"]["reflection_messages_7"] == result["original_routing"]["reflexion_trailing_ai_tool_6"] == "END", "routing check failed")

    raw = (ROOT / "evals/tasks.jsonl").read_bytes()
    raw_manifest = (ROOT / "evals/manifest.json").read_bytes()
    manifest = json.loads(raw_manifest)
    registry_source = (ROOT / "src/technical_writer/registry.py").read_text()
    pin = re.search(r'^MANIFEST_SHA256 = "([0-9a-f]{64})"$', registry_source, re.M)
    check(pin and pin.group(1) == digest(raw_manifest), "manifest digest is not pinned")
    check(digest(raw) == manifest["tasks_sha256"], "task registry digest mismatch")
    tasks = [json.loads(row) for row in raw.splitlines()]
    check(len(tasks) == manifest["task_count"] == 20, "incorrect task count")
    check([r["id"] for r in tasks] == [f"T{i:02d}" for i in range(1, 21)], "task ID mismatch")
    check([r["split"] for r in tasks] == ["acquisition"]*10 + ["held_out"]*10, "split mismatch")
    check([r["family"] for r in tasks[:10]] == [r["family"] for r in tasks[10:]], "family pair mismatch")
    check(sum(len(r["must_cover"]) for r in tasks) == 100, "requirement total differs")
    for row in tasks:
        b = json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        check(digest(b) == manifest["task_fingerprints"][row["id"]], f"fingerprint mismatch: {row['id']}")
    for name, expected in [("offline-preflight.json", "offline_ready"), ("live-preflight.json", "pending")]:
        report = json.loads((ev / name).read_bytes())
        check(report["status"] == expected and report["provider_calls"] == 0 and report["network_enabled"] is False, f"unsafe preflight evidence: {name}")
    xml = ET.parse(ev / "batch01-pytest.xml").getroot()
    suite = xml.find("testsuite") if xml.tag == "testsuites" else xml
    check(suite is not None and int(suite.get("tests", 0)) >= 81, "missing test execution results")
    check(all(int(suite.get(k, -1)) == 0 for k in ("errors","failures","skipped")), "test failures/errors/skips")
    print(json.dumps({"status":"pass","source_blobs":4,"task_rows":20,"requirements":100,"paired_families":10,"pytest_passed":int(suite.get("tests")),"provider_calls":0}, indent=2))


if __name__ == "__main__":
    main()
