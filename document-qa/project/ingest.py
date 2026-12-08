"""Extract page text, strip repeated edge lines and chunk without crossing pages."""
from collections import Counter
from hashlib import sha256
from uuid import NAMESPACE_URL, uuid5
from pypdf import PdfReader
from llama_index.core.schema import TextNode
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import Document


def strip_repeated_edges(pages):
    lines = [[line.strip() for line in page.splitlines() if line.strip()] for page in pages]
    if len(lines) < 4:
        return ["\n".join(p) for p in lines]
    counts = Counter(line for p in lines for line in set(p[:3] + p[-3:]) if len(line) >= 8)
    repeated = {line for line, n in counts.items() if n >= max(3, len(lines) * .6)}
    return ["\n".join(line for i, line in enumerate(p) if not ((i < 3 or i >= len(p)-3) and line in repeated)) for p in lines]


def load_pages(data):
    pages, skipped = [], []
    for path in sorted(data.glob("*.pdf")):
        reader = PdfReader(path)
        raw = [p.extract_text() or "" for p in reader.pages]
        cleaned = strip_repeated_edges(raw)
        digest = sha256(path.read_bytes()).hexdigest()
        for i, text in enumerate(cleaned, 1):
            if len(text.strip()) < 10:
                skipped.append({"file": path.name, "page": i, "reason": "empty or image-only; OCR may be required"})
                continue
            pages.append(Document(text=text, id_=f"{digest}:{i}", metadata={"file_name": path.name, "page_label": str(i), "page": i, "sha256": digest}))
    if not pages:
        raise ValueError("No extractable PDF pages; run download.py first")
    return pages, skipped


def chunk_pages(pages, size):
    splitter = SentenceSplitter(chunk_size=size, chunk_overlap=round(size * .125))
    nodes = []
    for page in pages:
        for i, chunk in enumerate(splitter.split_text(page.text)):
            identity = str(uuid5(NAMESPACE_URL, f"{page.id_}:{size}:{i}:{chunk}"))
            nodes.append(TextNode(id_=identity, text=chunk, metadata=dict(page.metadata),
                                  excluded_embed_metadata_keys=["sha256"], excluded_llm_metadata_keys=["sha256"]))
    return nodes
