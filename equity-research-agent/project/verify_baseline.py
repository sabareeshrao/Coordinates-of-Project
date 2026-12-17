"""Check preserved source blobs without running the original agent."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify() -> int:
    manifest = json.loads((ROOT / "baseline-provenance.json").read_text())
    expected = {"agent.py", "README.md", "requirements.txt", ".env.example",
                "metadata.yaml", "LICENSE"}
    records = manifest["files"]
    if len(records) != len(expected) or {
        item["local_path"] for item in records
    } != {f"baseline/{name}" for name in expected}:
        raise ValueError("Unexpected baseline manifest inventory")
    for item in records:
        path = ROOT / item["local_path"]
        if path.is_symlink():
            raise ValueError("Archived source must not be a symlink")
        data = path.read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if (len(data) != item["bytes"] or blob != item["git_blob_sha1"]
                or hashlib.sha256(data).hexdigest() != item["sha256"]):
            raise ValueError(f"Archive differs: {item['local_path']}")
    return len(records)


if __name__ == "__main__":
    print(f"Verified {verify()} unchanged original source/license blobs")
