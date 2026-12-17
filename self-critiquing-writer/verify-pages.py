"""Fetch the exact public release via HTTPS (no TLS bypass), compare bytes to local Git."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent
BASE = "https://sabareeshrao.github.io/Coordinates-of-Project/self-critiquing-writer/"
assets = json.loads((ROOT / "assets.json").read_text())
version = assets["version"]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()

class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
    def handle_starttag(self, tag, attrs):
        if tag == "script" and "src" in dict(attrs):
            self.scripts.append(dict(attrs)["src"])

def check(name):
    url = urljoin(BASE, name) + "?v=" + version
    body = subprocess.check_output(
        ["curl", "--fail", "--silent", "--show-error", "--location", "--max-time", "60", "--retry", "2", url]
    )
    local = (ROOT / name).read_bytes()
    assert body == local, (name, hashlib.sha256(body).hexdigest(), hashlib.sha256(local).hexdigest())
    if name == "index.html":
        html = Scripts()
        html.feed(body.decode())
        assert html.scripts == [n + "?v=" + version for n in assets["scripts"]]
    return {"path": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}

names = ["index.html", "assets.json", "coverage.html", "history.html", *assets["scripts"]]
with ThreadPoolExecutor(max_workers=8) as pool:
    checks = list(pool.map(check, names))
# Verify availability at the exact user launch URL, not merely the explicit index path.
body = subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location", "--max-time", "60", BASE + "?v=" + version])
assert body == (ROOT / "index.html").read_bytes()
out = {"status": "passed", "checked_utc": datetime.now(timezone.utc).isoformat(),
       "launch_url": BASE + "?v=" + version, "source_revision": assets["revision"], "version": version,
       "asset_count": len(checks), "scripts": len(assets["scripts"]), "assets": checks}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(out, indent=2) + "\n")
print("PASS authenticated HTTPS byte identity of", len(checks), "Pages assets and versioned launch")
