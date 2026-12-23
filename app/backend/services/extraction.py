import pymupdf
from app.backend.schemas.documents import PageText
from pathlib import Path


class ExtractionError(Exception):
    pass

def extract_pdf(path:Path):
    try:
       with pymupdf.open(path) as document:
           if document.needs_pass:
               raise ExtractionError("PDF is Password protected")
           
           pages=[]
           for index, page in enumerate(document):
               text = page.get_text()
               is_empty = not text.strip()
               new_page = PageText(page_number=index + 1, text=text, is_empty=is_empty)
               pages.append(new_page)

       return pages

    except Exception as err:
        raise  ExtractionError("Could not Open the File ")
