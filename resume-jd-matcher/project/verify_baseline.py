"""Verify original Git blob identities offline, without running upstream code."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def verify() -> int:
    manifest = json.loads((ROOT / "baseline-provenance.json").read_text())
    for entry in manifest["files"]:
        data = (ROOT / entry["path"]).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if blob != entry["git_blob"]:
            raise ValueError(f"Baseline hash mismatch: {entry['path']}")
    return len(manifest["files"])

if __name__ == "__main__":
    print(f"{verify()} original Git blobs verified")
