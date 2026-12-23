import pymupdf
from app.backend.schemas.documents import PageText
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from pathlib import Path


class ExtractionError(Exception):
    pass


def extract_pdf(path: Path) -> list[PageText]:
    try:
        document = pymupdf.open(path)
    except Exception as err:
        raise ExtractionError(f"Could not open PDF: {err}") from err

    with document:
        if document.needs_pass:
            raise ExtractionError("PDF is password-protected.")

        pages = []
        for index, page in enumerate(document):
            text = page.get_text()
            is_empty = not text.strip()
            pages.append(PageText(page_number=index + 1, text=text, is_empty=is_empty))

    return pages

def extract_docx(path: Path) -> list[PageText]:
    try:
        document = Document(str(path))
    except Exception as err:
        raise ExtractionError(f"Could not open the file: {path}") from err

    blocks: list[str] = []
    for child in document.element.body.iterchildren():
        tag = child.tag.rsplit("}", 1)[-1]

        if tag == "p":
            paragraph = Paragraph(child, document)
            text = paragraph.text.strip()
            if not text:
                continue
            if paragraph.style and paragraph.style.name.startswith("Heading"):
                text = f"# {text}"
            blocks.append(text)

        elif tag == "tbl":
            table = Table(child, document)
            rows = [
                " | ".join(cell.text.strip() for cell in row.cells)
                for row in table.rows
            ]
            blocks.append("\n".join(rows))

    full_text = "\n\n".join(blocks)
    return [PageText(page_number=None, text=full_text, is_empty=not full_text.strip())]


def extract_text_file(path: Path) -> list[PageText]:
    try:
        raw = path.read_bytes()
    except Exception as err:
        raise ExtractionError(f"Could not read the file: {path}") from err

    text = None
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            text = raw.decode(encoding)
            break
        except UnicodeDecodeError:
            continue

    if text is None:
        raise ExtractionError(f"Could not decode the file: {path}")

    return [PageText(page_number=None, text=text, is_empty=not text.strip())]


def extract(path: Path, file_type: str) -> list[PageText]:
    extractors = {
        "pdf": extract_pdf,
        "docx": extract_docx,
        "txt": extract_text_file,
        "md": extract_text_file,
    }
    if file_type not in extractors:
        raise ExtractionError(f"Unsupported file type: {file_type}")

    return extractors[file_type](path)