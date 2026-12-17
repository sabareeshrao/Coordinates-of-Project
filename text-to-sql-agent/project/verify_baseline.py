"""Verify preserved upstream files by their exact Git blob identities."""

import hashlib
import json

from db import ROOT


def verify_baseline() -> dict[str, str]:
    source = json.loads((ROOT / "data/baseline-provenance.json").read_text(encoding="utf-8"))
    verified = {}
    for filename, expected in source["files"].items():
        payload = (ROOT / "baseline" / filename).read_bytes()
        actual = hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()
        if actual != expected:
            raise ValueError(f"Preserved baseline file differs: {filename}")
        verified[filename] = actual
    return verified


if __name__ == "__main__":
    for filename, digest in verify_baseline().items():
        print(filename, digest)
