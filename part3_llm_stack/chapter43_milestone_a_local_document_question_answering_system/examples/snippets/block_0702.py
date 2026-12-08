from pathlib import Path
from pypdf import PdfReader


def extract_pdf_pages(path: str) -> list[tuple[int, str]]:
    reader = PdfReader(path)
    extracted = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            extracted.append((page_number, text))

    return extracted
