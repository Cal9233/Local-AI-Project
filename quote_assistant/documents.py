from pypdf import PdfReader
from pathlib import Path


def read_pdf_pages(path: Path) -> list[tuple[int, str]]:
    """Return (page_number, text) for each page of a text-based PDF; page_number starts at 1."""
    results = []
    pdf = PdfReader(path).pages
    for i, page in enumerate(pdf, start=1):
        results.append((i, page.extract_text()))
    return results


if __name__ == "__main__":
    # Runs only with `python -m quote_assistant.documents`, never on import.
    sample_pdf = Path(__file__).resolve().parent.parent / "data" / "pdfs" / "fabrikam_quote.pdf"
    for page_number, text in read_pdf_pages(sample_pdf):
        print(f"--- Page {page_number} ---")
        print(text)
