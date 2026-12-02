# PDF & Image Text Extractor

Simple Python project to extract text from PDFs and images using `pypdf`, `Pillow`, and `pytesseract` (with automatic macOS Apple Vision fallback if `tesseract` is not installed).

## Files

- `01pytext.py` — Main script (takes a PDF or image and extracts its text).
- `text.py` — Extracts text from PDFs (with OCR fallback for scanned pages).
- `image_ext.py` — Extracts text from images (OCR) and saves embedded images from PDFs.
- `explore.py` — Inspects a PDF's pages, image count, and text preview.
- `requirements.txt` — Required Python packages.

## Setup & Usage

```bash
pip install -r requirements.txt

# Extract text from a PDF or image
.venv/bin/python 01pytext.py sample.pdf
.venv/bin/python 01pytext.py photo.png output.txt

# Extract embedded images from a PDF
.venv/bin/python -c "from image_ext import extract_images_from_pdf; print(extract_images_from_pdf('sample.pdf'))"

# Inspect a PDF
.venv/bin/python explore.py sample.pdf

# Run tests
.venv/bin/python -m unittest discover -s tests -v
```
# gen-ai-
