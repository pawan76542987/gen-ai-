"""Quick PDF explorer: prints page count, image count, and text preview."""

import sys

from pypdf import PdfReader


def inspect_pdf(pdf_path):
    """Print basic stats for each page in a PDF."""
    reader = PdfReader(pdf_path)
    print(f"Total pages: {len(reader.pages)}")
    for page_no, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        preview = text[:80].replace("\n", " ") if text else "(no selectable text)"
        print(f"Page {page_no}: {len(page.images)} image(s) | {preview}")


if __name__ == "__main__":
    pdf = sys.argv[1] if len(sys.argv) > 1 else input("Enter PDF path: ").strip()
    inspect_pdf(pdf)
