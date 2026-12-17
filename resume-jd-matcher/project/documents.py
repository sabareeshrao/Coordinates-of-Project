"""Bounded local extraction. Input contents never become filenames or log messages."""
from dataclasses import dataclass, field
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

MAX_BYTES = 8 * 1024 * 1024
MAX_PAGES = 20
MAX_TEXT = 100_000
WORKER_TIMEOUT = 12

@dataclass(frozen=True)
class DocumentText:
    status: str
    text: str = field(default="", repr=False)
    flags: tuple[str, ...] = ()

def normalize_text(text):
    # Preserve line boundaries and meaning; only normalize horizontal spaces, bullets and line breaks.
    lines = []
    for raw in unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n")).split("\n"):
        line = re.sub(r"[\t \u00a0\u2007\u202f]+", " ", raw).strip()
        line = re.sub(r"^[•●▪◦‣⁃]\s*", "- ", line)
        if line:
            lines.append(line)
    return "\n".join(lines)

def extract_document(filename: str, data: bytes) -> DocumentText:
    suffix = Path(filename).suffix.casefold()
    if suffix not in {".pdf", ".docx", ".txt"}:
        return DocumentText("failed", flags=("unsupported_type",))
    if not isinstance(data, bytes) or not data:
        return DocumentText("failed", flags=("empty_input",))
    if len(data) > MAX_BYTES:
        return DocumentText("failed", flags=("file_too_large",))
    if suffix == ".pdf" and not data.startswith(b"%PDF-"):
        return DocumentText("failed", flags=("type_mismatch",))
    if suffix == ".docx" and not data.startswith(b"PK\x03\x04"):
        return DocumentText("failed", flags=("type_mismatch",))
    if suffix == ".txt":
        try:
            raw = data.decode("utf-8-sig", errors="strict")
            if "\0" in raw or raw.startswith(("%PDF-", "PK\x03\x04")):
                return DocumentText("failed", flags=("type_mismatch",))
        except UnicodeError:
            return DocumentText("failed", flags=("invalid_text_encoding",))
        return finish(raw, ())
    try:
        # Binary data over stdin; no uploaded filename, disk file, macro or URL resolution.
        worker = Path(__file__).with_name("document_worker.py")
        p = subprocess.run([sys.executable, str(worker), suffix], input=data,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           timeout=WORKER_TIMEOUT, check=False)
        if p.returncode != 0 or len(p.stdout) > 1_000_000:
            return DocumentText("failed", flags=("parser_resource_or_process_failure",))
        parsed = json.loads(p.stdout)
        if parsed["status"] == "failed":
            return DocumentText("failed", flags=tuple(parsed["flags"]))
        return finish(parsed["text"], tuple(parsed["flags"]))
    except subprocess.TimeoutExpired:
        return DocumentText("failed", flags=("parser_timeout",))
    except (OSError, ValueError, KeyError, TypeError):
        return DocumentText("failed", flags=("parser_failure",))

def finish(raw, flags):
    if len(raw) > MAX_TEXT:
        return DocumentText("failed", flags=("text_limit_exceeded",))
    text = normalize_text(raw)
    flags = list(flags)
    if not text.strip():
        flags.append("image_only_or_empty_text")
    elif len(re.findall(r"\b\w+\b", text)) < 12:
        flags.append("sparse_text")
    if any(unicodedata.category(c) in {"Cf", "Cc"} and c not in "\n\t" for c in text):
        flags.append("unsupported_control_characters")
    blockers = {"image_only_or_empty_text", "sparse_text", "possible_multi_column",
                "page_without_text", "unsupported_docx_layout", "unsupported_control_characters"}
    return DocumentText("review" if blockers.intersection(flags) else "ready",
                        text, tuple(dict.fromkeys(flags)))
