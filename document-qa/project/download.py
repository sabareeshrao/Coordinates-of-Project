"""Download only the fixed public corpus; verify page counts and record hashes."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from pypdf import PdfReader
from config import Config


def download(data):
    data.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((data / "sources.json").read_text())
    records = []
    for item in manifest:
        target = data / item["file"]
        if not target.exists():
            temp = target.with_suffix(".tmp")
            with urlopen(item["url"], timeout=90) as response, temp.open("wb") as out:
                while block := response.read(1024 * 1024):
                    out.write(block)
                    if out.tell() > 100 * 1024 * 1024:
                        raise ValueError("PDF exceeds download limit")
            if len(PdfReader(temp).pages) != item["pages"]:
                raise ValueError("Unexpected PDF page count")
            temp.replace(target)
        if len(PdfReader(target).pages) != item["pages"]:
            raise ValueError(f"Unexpected page count: {target.name}")
        records.append({**item, "sha256": hashlib.sha256(target.read_bytes()).hexdigest()})
    (data / "downloads.json").write_text(json.dumps(records, indent=2))
    return records


if __name__ == "__main__":
    print(json.dumps(download(Config.load().data), indent=2))
