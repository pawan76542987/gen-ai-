"""Extract text from PDF files using pypdf (with OCR fallback for scanned pages)."""

from io import BytesIO
import sys

from PIL import Image
from pypdf import PdfReader

from image_ext import ocr_image


def extract_text_from_pdf(pdf_path):
    """Extract text from every page of a PDF file."""
    reader = PdfReader(pdf_path)
    if reader.is_encrypted:
        reader.decrypt("")

    pages_text = []
    for page_no, page in enumerate(reader.pages, start=1):
        page_text = (page.extract_text() or "").strip()

        # If a page has no selectable text, run OCR on its embedded images
        if not page_text and page.images:
            ocr_parts = []
            for img_file in page.images:
                with Image.open(BytesIO(img_file.data)) as img:
                    ocr_parts.append(ocr_image(img))
            page_text = "\n".join(part for part in ocr_parts if part)

        pages_text.append(f"--- Page {page_no} ---\n{page_text}")

    return "\n\n".join(pages_text).strip()


if __name__ == "__main__":
    pdf = sys.argv[1] if len(sys.argv) > 1 else input("Enter PDF path: ").strip()
    print(extract_text_from_pdf(pdf))
