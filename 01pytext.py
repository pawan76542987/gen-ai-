"""Main script to extract text from a PDF or image file."""

from pathlib import Path
import sys

from image_ext import extract_text_from_image
from text import extract_text_from_pdf

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp"}


def extract_text(file_path):
    """Detect file type (.pdf or image) and return extracted text."""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    ext = path.suffix.lower()
    if ext == ".pdf":
        return extract_text_from_pdf(path)
    if ext in IMAGE_EXTENSIONS:
        return extract_text_from_image(path)
    raise ValueError(f"Unsupported file type: {ext}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else input("Enter PDF or image path: ").strip()
    try:
        result = extract_text(target)
    except Exception as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    print(result)

    if len(sys.argv) > 2:
        out_file = Path(sys.argv[2])
        out_file.write_text(result, encoding="utf-8")
        print(f"\nSaved output to {out_file}")
