import pymupdf
from app.backend.schemas.documents import PageText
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