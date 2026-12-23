import re
from app.backend.schemas.documents import PageText


def clean_text(text: str) -> str:
    text = (
    text.replace("\r\n", "\n")
    .replace("\r", "\n")
    .replace("\u00a0", " ")
    .replace("\u200b", "")
)
    cleaned_lines = []
    for line in text.splitlines():
        line = line.rstrip()
        rest = line.lstrip(" ")
        indent = line[: len(line) - len(rest)]
        rest = re.sub(r"[ \t]+", " ", rest)
        cleaned_lines.append(indent + rest)

    text = "\n".join(cleaned_lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text

def clean_pages(pages:list[PageText]) -> list[PageText]:
    cleaned_pages = []
    for page in pages:
        cleaned_text = clean_text(page.text)
        cleaned_pages.append(
            PageText(
                page_number=page.page_number,
                text=cleaned_text,
                is_empty=not cleaned_text.strip(),
            )
        )
    return cleaned_pages
    