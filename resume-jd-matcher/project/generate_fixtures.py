"""Generate deterministic synthetic PDF/DOCX/TXT artifacts from the tracked corpus."""
import argparse
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from docx import Document
from PIL import Image, ImageDraw
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "fixtures/corpus.json"
MANIFEST = ROOT / "evals/fixture_manifest.json"

def make_pdf(path: Path, record: dict) -> None:
    pdf = canvas.Canvas(str(path), pagesize=(612, 792), invariant=1, pageCompression=0)
    pdf.setTitle(record["id"])
    pdf.setAuthor("Synthetic fixture generator")
    pdf.setFont("Helvetica", 10)
    if record["layout"] == "image-only":
        image = Image.new("RGB", (600, 130), "white")
        draw = ImageDraw.Draw(image)
        for i, line in enumerate(record["known_text"]):
            draw.text((10, 10 + i * 28), line, fill="black")
        pdf.drawImage(ImageReader(image), 36, 600, width=540, height=117)
    elif record["layout"] == "two-column":
        lines = record["known_text"]
        pdf.drawString(36, 756, lines[0])
        pdf.setFont("Helvetica", 8)
        for i, line in enumerate(lines[1:]):
            # Preserve readable content while challenging plain reading-order assumptions.
            x = 36 if i % 2 == 0 else 306
            y = 727 - (i // 2) * 36
            words = line.split()
            chunk = ""
            for word in words:
                proposed = (chunk + " " + word).strip()
                if pdf.stringWidth(proposed, "Helvetica", 8) > 250 and chunk:
                    pdf.drawString(x, y, chunk)
                    y -= 10
                    chunk = word
                else:
                    chunk = proposed
            if chunk:
                pdf.drawString(x, y, chunk)
    else:
        for i, line in enumerate(record["known_text"]):
            pdf.drawString(36, 756 - i * 18, line)
    pdf.showPage()
    pdf.save()

def make_docx(path: Path, record: dict) -> None:
    doc = Document()
    fixed = datetime(2026, 12, 16, tzinfo=timezone.utc)
    doc.core_properties.created = fixed
    doc.core_properties.modified = fixed
    doc.core_properties.author = "Synthetic fixture generator"
    doc.core_properties.last_modified_by = "Synthetic fixture generator"
    doc.core_properties.title = record["id"]
    lines = record["known_text"]
    doc.add_heading(lines[0], level=1)
    if record["layout"] == "table":
        table = doc.add_table(rows=0, cols=1)
        for line in lines[1:]:
            table.add_row().cells[0].text = line
    else:
        for line in lines[1:]:
            doc.add_paragraph(line)
    stream = io.BytesIO()
    doc.save(stream)
    stream.seek(0)
    # Normalize ZIP member timestamps and ordering for byte-repeatable fixtures.
    with ZipFile(stream) as original, ZipFile(path, mode="w") as normalized:
        for name in sorted(original.namelist()):
            entry = ZipInfo(name, date_time=(2026, 12, 16, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            normalized.writestr(entry, original.read(name))

def generate(out: Path) -> dict:
    corpus = json.loads(CORPUS.read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    for record in corpus["resumes"] + corpus["job_descriptions"]:
        path = out / f"{record['id']}.{record['format']}"
        if record["format"] == "pdf":
            make_pdf(path, record)
        elif record["format"] == "docx":
            make_docx(path, record)
        else:
            path.write_bytes(("\n".join(record["known_text"]) + "\n").encode())
        data = path.read_bytes()
        entries.append({"id":record["id"], "file":path.name, "format":record["format"],
                        "layout":record.get("layout", "text"), "bytes":len(data),
                        "sha256":hashlib.sha256(data).hexdigest(),
                        "expected_outcome":record.get("expected_outcome", "text_present")})
    return {"schema_version":1, "source_sha256":hashlib.sha256(CORPUS.read_bytes()).hexdigest(),
            "files":entries}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "fixtures/generated")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    manifest = generate(args.out)
    if args.check:
        assert manifest == json.loads(MANIFEST.read_text()), "fixture manifest changed"
    else:
        MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"{len(manifest['files'])} synthetic fixtures generated and hashed")

if __name__ == "__main__":
    main()
