"""Extract text from images (OCR) and embedded images from PDFs."""

from io import BytesIO
from pathlib import Path
import shutil
import sys

from PIL import Image
from pypdf import PdfReader
import pytesseract


def ocr_image(img):
    """Extract text from a PIL Image using Tesseract (or macOS Vision fallback)."""
    if shutil.which("tesseract"):
        return pytesseract.image_to_string(img).strip()

    if sys.platform == "darwin":
        from Foundation import NSData
        import Vision

        buf = BytesIO()
        img.convert("RGB").save(buf, format="PNG")
        data = NSData.dataWithBytes_length_(buf.getvalue(), len(buf.getvalue()))

        req = Vision.VNRecognizeTextRequest.alloc().init()
        req.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelFast)
        req.setUsesCPUOnly_(True)

        handler = Vision.VNImageRequestHandler.alloc().initWithData_options_(data, None)
        ok, _ = handler.performRequests_error_([req], None)
        if ok:
            lines = [o.topCandidates_(1)[0].string() for o in (req.results() or [])]
            return "\n".join(str(line) for line in lines).strip()

    raise RuntimeError("Tesseract not found. Install it with: brew install tesseract")


def extract_text_from_image(image_path):
    """Open an image file and extract its text."""
    with Image.open(image_path) as img:
        return ocr_image(img)


def extract_images_from_pdf(pdf_path, output_dir="extracted_images"):
    """Save all embedded images from a PDF into output_dir."""
    reader = PdfReader(pdf_path)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    saved_files = []
    for page_no, page in enumerate(reader.pages, start=1):
        for img_no, img_file in enumerate(page.images, start=1):
            name = Path(img_file.name).name or f"image_{img_no}.png"
            dest = out / f"page{page_no}_img{img_no}_{name}"
            dest.write_bytes(img_file.data)
            saved_files.append(dest)
    return saved_files


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else input("Enter image path: ").strip()
    print(extract_text_from_image(path))
