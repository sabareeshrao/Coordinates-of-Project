"""Independent release review: exact baseline, pinned application, fresh reports and Pages proof."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
PROJECT = ROOT / "project"
ASSETS = json.loads((ROOT / "assets.json").read_text())
PIN = ASSETS["revision"]
BATCH08 = "b126aeb0aac4019ce9ce6bcc6623b4424e408da4"
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("runtime", type=Path, help="fresh Batch 09 runtime evidence directory")
p.add_argument("--output", type=Path, required=True)
args = p.parse_args()
r = args.runtime
fresh = r / "day06-foundation"
def load(path): return json.loads(path.read_text())
def git(*command): return subprocess.check_output(["git", "-C", str(REPO), *command])
def sha(data): return hashlib.sha256(data).hexdigest()

# Guard the implementation and the original workflow in the Coordinate IDE pin.
assert not git("diff", "--name-only", PIN, "--", "self-critiquing-writer/project/", ".github/workflows/self-critiquing-writer.yml")
assert not git("diff", "--name-only", BATCH08, "--", "self-critiquing-writer/project/", ".github/workflows/self-critiquing-writer.yml")
baseline = load(PROJECT / "baseline/provenance.json")
preserved = []
for f in baseline["files"]:
    data = (PROJECT / "baseline" / f["local_path"]).read_bytes()
    assert len(data) == f["bytes"] and sha(data) == f["sha256"]
    assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == f["git_blob_sha"]
    preserved.append({k:f[k] for k in ("local_path", "bytes", "git_blob_sha", "sha256")})
# Check the baseline preflight & historical exact-scope and full-suite tests.
counts = {}
expected = [81, 169, 259, 336, 414, 491, 510]
for n, want in enumerate(expected, 1):
    root = ET.parse(fresh / f"batch{n:02}-pytest.xml").getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    assert int(suite.attrib["tests"]) == want and all(int(suite.attrib.get(k, 0)) == 0 for k in ("failures", "errors", "skipped"))
    counts[f"batch{n:02}"] = want
reports = {}
for name in ["foundation-audit", *[f"batch{n:02}-audit" for n in range(2,8)]]:
    report = load(fresh / (name + ".json"))
    assert report["status"] in ("pass", "passed"), (name, report)
    reports[name] = report
assert reports["batch06-audit"]["runs"] == 70 and reports["batch06-audit"]["actual_provider_calls"] == 0
assert load(fresh / "batch05-calibration.json")["human_labels"] == 0
assert load(fresh / "batch06-live-preflight-cli.json")["status"] == "Pending"
# The CI script independently reconciles raw metrics, but independently count actual
# file copies here too, rather than trusting existence. Runtime timing bytes vary.
for name in ("batch06-results.json", "batch06-manifest.json", "batch06-frozen.json", "batch07-probe.json"):
    assert (fresh/name).read_bytes() == (PROJECT/"results"/name).read_bytes()
assert len(load(r/"rebuild-audit.json")) == 41
for name,digest in load(r/"rebuild-audit.json").items():
    assert sha((ROOT/name).read_bytes()) == sha((r/"rebuild"/name).read_bytes()) == digest
pages = load(r/"pages-assets.json")
assert pages["status"] == "passed" and pages["source_revision"] == PIN and pages["version"] == ASSETS["version"]
assert pages["asset_count"] == len(ASSETS["scripts"])+4
for a in pages["assets"]:
    assert sha((ROOT/a["path"]).read_bytes()) == a["sha256"]
for name in ("ide-browser", "pages-browser"):
    b = load(r/name/"browser-audit.json")
    assert b["status"] == "passed" and b["actualDomTransitions"] == 2370 and b["clipboardChecks"] == 1097
    assert b["scopes"] == 23 and b["creationChecks"] == 88 and b["errors"] == b["external"] == []
assert load(r/"pages-browser/browser-audit.json")["target"] == pages["launch_url"]
assert load(r/"pages-browser/browser-audit.json")["sourceRevision"] == PIN
app = load(r/"app-browser-independent.json")
assert app["browser"] == "passed" and app["downloads"] == 5 and app["screenshots"] == 6
out = {"status":"passed", "source_pin":PIN, "verified_ide_commit":BATCH08,
       "application_unchanged":True,"preserved_baseline":preserved,"baseline_revision":baseline["source_revision"],
       "pytest_exact_scope_counts":counts,"independent_reports":reports,
       "deterministic_generated_artifacts":41,"pages_assets":pages["asset_count"],
       "local_and_pages_browser_passed":True,"actual_provider_calls":0,
       "human_calibration":"Pending"}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
