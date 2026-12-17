"""Fetch/verify the exact official Chinook SQLite snapshot."""

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path
from urllib.request import urlopen

from db import DEFAULT_DB, SOURCE, inspect_snapshot, prove_readonly, verify_snapshot


def install_snapshot(destination: Path, source_file: Path | None = None) -> str:
    """Install verified bytes, or verify an existing DB without replacing it."""
    destination = Path(destination)
    if destination.exists():
        return verify_snapshot(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(
        prefix="chinook-", suffix=".part", dir=destination.parent
    )
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as output:
            if source_file is not None:
                verify_snapshot(source_file)
                with Path(source_file).open("rb") as handle:
                    shutil.copyfileobj(handle, output)
            else:
                with urlopen(SOURCE["url"], timeout=30) as response:
                    # Read no more than the verified size plus a failure byte.
                    output.write(response.read(SOURCE["size_bytes"] + 1))
        digest = verify_snapshot(temp_path)
        if destination.exists():
            return verify_snapshot(destination)
        os.replace(temp_path, destination)
        return digest
    finally:
        temp_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--from-file", type=Path, help="Install an exact verified offline copy")
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--report", type=Path, help="Optional local schema/read-only JSON report")
    args = parser.parse_args()
    if args.verify_only:
        verify_snapshot(args.db)
    else:
        install_snapshot(args.db, args.from_file)
    report = {"snapshot": inspect_snapshot(args.db), "read_only": prove_readonly(args.db)}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
