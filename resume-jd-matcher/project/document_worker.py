"""Isolated parser process: bounded bytes, pages, ZIP expansion, text and wall time."""
from io import BytesIO
import json
import re
import sys
from zipfile import ZipFile

from documents import MAX_BYTES, MAX_PAGES, MAX_TEXT

class Rejected(Exception):
    pass

def set_limits():
    # Parent timeout is universal. POSIX resource limits bound parser CPU/address space.
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
        resource.setrlimit(resource.RLIMIT_CPU, (8, 9))
    except (ImportError, ValueError, OSError):
        pass

def append_text(parts, text):
    if sum(map(len, parts)) + len(text) > MAX_TEXT:
        raise Rejected("text_limit_exceeded")
    parts.append(text)

def extract_pdf(data):
    from pypdf import PdfReader
    reader = PdfReader(BytesIO(data), strict=True)
    if reader.is_encrypted:
        raise Rejected("encrypted_pdf")
    if not len(reader.pages) or len(reader.pages) > MAX_PAGES:
        raise Rejected("pdf_page_limit")
    parts, flags = [], []
    for page in reader.pages:
        positions = []
        def visitor(text, cm, tm, font, font_size):
            if text.strip():
                positions.append((float(tm[4]), float(tm[5]), text.strip()))
        text = page.extract_text(visitor_text=visitor) or ""
        if not text.strip():
            flags.append("page_without_text")
        # Heuristic: repeated distinct x bands on the same baseline indicate columns.
        left = [(x,y) for x,y,t in positions if x < float(page.mediabox.width) * .40 and len(t) > 4]
        right = [(x,y) for x,y,t in positions if x > float(page.mediabox.width) * .46 and len(t) > 4]
        matched_rows = {round(y / 6) for x,y in left if any(abs(y-r_y) <= 4 and r_x-x >= 120 for r_x,r_y in right)}
        if len(matched_rows) >= 2:
            flags.append("possible_multi_column")
        append_text(parts, text)
        # Image content is not decoded/OCR'd; consider it as a limitation.
        resources = page.get("/Resources")
        if resources:
            xobjects = resources.get_object().get("/XObject")
            if xobjects and any(obj.get_object().get("/Subtype") == "/Image" for obj in xobjects.get_object().values()):
                flags.append("images_ignored")
    return "\n".join(parts), flags

def zip_preflight(data):
    with ZipFile(BytesIO(data)) as archive:
        entries = archive.infolist()
        if len(entries) > 250 or sum(x.file_size for x in entries) > 24 * 1024**2:
            raise Rejected("docx_expansion_limit")
        names = [x.filename for x in entries]
        if len(set(names)) != len(names) or any(x.flag_bits & 1 or x.file_size > 8 * 1024**2 or
            (x.compress_size and x.file_size / x.compress_size > 350) for x in entries):
            raise Rejected("docx_expansion_or_encryption")
        if any(n.startswith(("/", "\\")) or ".." in n.replace("\\", "/").split("/") for n in names):
            raise Rejected("docx_invalid_package")
        if "[Content_Types].xml" not in names or "word/document.xml" not in names:
            raise Rejected("docx_invalid_package")
        content_types = archive.read("[Content_Types].xml").lower()
        if b"macroenabled" in content_types or any(any(x in n.lower() for x in ("vbaproject", "/embeddings/", "/activex/")) for n in names):
            raise Rejected("docx_active_content")
        # Never fetch relationships. Reject external document/template objects and flag links.
        flags = []
        for name in names:
            if name.endswith(".rels"):
                relationship = archive.read(name)
                if re.search(br'TargetMode\s*=\s*["\']External["\']', relationship, re.I):
                    flags.append("external_links_ignored")
        return flags

def extract_docx(data):
    flags = zip_preflight(data)
    from docx import Document
    from docx.text.paragraph import Paragraph
    from docx.table import Table
    document = Document(BytesIO(data))
    parts = []
    def visit(blocks, depth=0):
        if depth > 4:
            raise Rejected("docx_layout_limit")
        for block in blocks:
            if isinstance(block, Paragraph):
                append_text(parts, block.text)
            elif isinstance(block, Table):
                seen = set()
                for row in block.rows:
                    for cell in row.cells:
                        if cell._tc in seen:
                            continue
                        seen.add(cell._tc)
                        visit(cell.iter_inner_content(), depth+1)
            else:
                flags.append("unsupported_docx_layout")
    visit(document.iter_inner_content())
    xml = document.element.xml
    if any(tag in xml for tag in ("<w:txbxContent", "<w:altChunk", "<w:sdt", "<w:ins ", "<w:del ")):
        flags.append("unsupported_docx_layout")
    if "<w:drawing" in xml or "<w:pict" in xml:
        flags.append("images_ignored")
    # Headers/footers are omitted (often personal details); flag nonempty content.
    for section in document.sections:
        for part in (section.header, section.footer, section.first_page_header, section.first_page_footer,
                     section.even_page_header, section.even_page_footer):
            if not part.is_linked_to_previous and any(p.text.strip() for p in part.paragraphs):
                flags.append("headers_footers_omitted")
    return "\n".join(parts), flags

def main():
    set_limits()
    try:
        data = sys.stdin.buffer.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise Rejected("file_too_large")
        text, flags = extract_pdf(data) if sys.argv[1] == ".pdf" else extract_docx(data)
        result = {"status":"ready","text":text,"flags":list(dict.fromkeys(flags))}
    except Rejected as e:
        result = {"status":"failed","flags":[str(e)]}
    except MemoryError:
        result = {"status":"failed","flags":["parser_resource_limit"]}
    except Exception:
        result = {"status":"failed","flags":["corrupt_or_unsupported_document"]}
    print(json.dumps(result, ensure_ascii=False))

if __name__ == "__main__":
    main()
