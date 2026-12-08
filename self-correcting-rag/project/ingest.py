"""Page-preserving ingestion with offline estimated-token chunks."""
from collections import Counter
from hashlib import sha256
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re


def strip_repeated_edges(pages):
    lines = [[l.strip() for l in p.splitlines() if l.strip()] for p in pages]
    if len(lines)<4:
        return ["\n".join(p) for p in lines]
    counts = Counter(l for p in lines for l in set(p[:3]+p[-3:]) if len(l)>=8)
    repeated = {l for l,n in counts.items() if n>=max(3,len(lines)*.6)}
    return ["\n".join(l for i,l in enumerate(p) if not ((i<3 or i>=len(p)-3) and l in repeated)) for p in lines]


def corpus_identity(config):
    files = [{"file":p.name,"sha256":sha256(p.read_bytes()).hexdigest()} for p in sorted(config.data.glob("*.pdf"))]
    if not files:
        raise ValueError("No PDFs; download the corpus before indexing")
    return {"files":files,"embedding":config.embed_model,"chunk_size":config.chunk_size,"overlap":round(config.chunk_size*.125),"schema":1}


def load_chunks(config):
    splitter = RecursiveCharacterTextSplitter(length_function=lambda s:len(re.findall(r"\w+|[^\w\s]",s)),
        chunk_size=config.chunk_size, chunk_overlap=round(config.chunk_size*.125))
    chunks, skipped = [], []
    for path in sorted(config.data.glob("*.pdf")):
        digest = sha256(path.read_bytes()).hexdigest()
        pages = strip_repeated_edges([p.extract_text() or "" for p in PdfReader(path).pages])
        for page,text in enumerate(pages,1):
            if len(text.strip())<10:
                skipped.append((path.name,page))
                continue
            for i,chunk in enumerate(splitter.split_text(text)):
                identity = sha256(f"{digest}:{page}:{i}:{chunk}".encode()).hexdigest()
                chunks.append(Document(id=identity,page_content=chunk,metadata={"file":path.name,"page":page,"source":"document","sha256":digest}))
    if not chunks:
        raise ValueError("No extractable PDF text")
    return chunks,skipped
