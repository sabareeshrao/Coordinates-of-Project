"""Independently check Chromium acceptance output and original screenshot dimensions."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

parser = argparse.ArgumentParser()
parser.add_argument("evidence", type=Path)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
root = args.evidence
report = json.loads((root / "browser-audit.json").read_text())
# Require these acceptance results, not merely the presence of a screenshot.
expected = dict(status="passed", scopes=23, coordinates=1097, events=1185,
                files=88, creationChecks=88, actualDomTransitions=2370,
                clipboardChecks=1097, desktopAndNarrow=True, external=[],
                errors=[], legacyReleases=0)
for key, value in expected.items():
    assert report[key] == value, (key, report[key], value)
assert report["browser"]
mobile = report["mobile"]
assert mobile["body"] <= mobile["viewport"] == 390
assert mobile["canvas"] >= 80 and mobile["editor"] >= 100
assert mobile["step"] == report["events"]
sizes = {"desktop.png": (1440, 900), "overview.png": (1440, 900),
         "writer-graph.png": (1440, 900), "narrow.png": (800, 720),
         "mobile.png": (390, 844)}
assert set(report["screenshots"]) == sizes.keys()
captures = {}
for name, size in sizes.items():
    data = (root / name).read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR", name
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == size, (name, width, height)
    captures[name] = dict(width=width, height=height, bytes=len(data),
                          sha256=hashlib.sha256(data).hexdigest())
result = dict(status="passed", original_screenshots=captures, browser=report["browser"],
              actual_dom_transitions=report["actualDomTransitions"],
              clipboard_checks=report["clipboardChecks"])
content = json.dumps(result, indent=2, sort_keys=True) + "\n"
if args.output:
    args.output.write_text(content)
print(content, end="")
