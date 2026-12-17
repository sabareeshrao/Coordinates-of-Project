"""Record installed distribution metadata, not a legal/compliance certification."""
import argparse
import hashlib
import importlib.metadata as metadata
import json
import platform
from pathlib import Path


def package_record(dist: metadata.Distribution) -> dict:
    meta = dist.metadata
    expression = meta.get("License-Expression")
    text = meta.get("License")
    classifiers = [x for x in meta.get_all("Classifier", []) if x.startswith("License ::")]
    license_paths = list(meta.get_all("License-File", []))
    evidence = []
    for entry in dist.files or []:
        if ".dist-info/" not in str(entry):
            continue
        basename = entry.name.lower()
        if not ("/licenses/" in str(entry) or basename.startswith(("license", "copying", "notice"))):
            continue
        p = Path(dist.locate_file(entry))
        if p.is_file():
            evidence.append({
                "path": str(entry),
                "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            })
    return {
        "name": meta["Name"], "version": dist.version,
        "license_expression": expression,
        "license_metadata": text.strip() if text and len(text.strip()) <= 240 else None,
        "license_metadata_long_or_missing": not text or len(text.strip()) > 240,
        "license_classifiers": classifiers,
        "declared_license_files": license_paths,
        "installed_notice_files": sorted(evidence, key=lambda item: item["path"]),
        "review_status": (
            "declared_metadata_only" if expression or text or classifiers or evidence
            else "license_metadata_unavailable_review_required"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment", choices=("baseline", "enhanced"), required=True)
    args = parser.parse_args()
    records = sorted((package_record(dist) for dist in metadata.distributions()),
                     key=lambda item: item["name"].lower())
    print(json.dumps({
        "environment": args.environment,
        "python": platform.python_version(),
        "platform": platform.system(),
        "machine": platform.machine(),
        "scope": "Installed distributions; metadata and notice hashes only, not legal approval",
        "package_count": len(records),
        "packages": records,
    }, indent=2))


if __name__ == "__main__":
    main()
