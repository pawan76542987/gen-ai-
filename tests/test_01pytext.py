"""Simple tests for 01pytext, text, and image_ext."""

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import explore
import image_ext
import text as pdf_text

spec = importlib.util.spec_from_file_location("pytext_main", ROOT / "01pytext.py")
pytext = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pytext)


def make_test_image(label):
    img = Image.new("RGB", (600, 140), "white")
    draw = ImageDraw.Draw(img)
    font_path = Path("/System/Library/Fonts/Helvetica.ttc")
    font = ImageFont.truetype(str(font_path), 36) if font_path.exists() else None
    draw.text((20, 45), label, fill="black", font=font)
    return img


class TestProject(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_image_and_scanned_pdf_ocr(self):
        img_path = self.dir / "hello.png"
        img = make_test_image("HELLO 2026")
        img.save(img_path)

        self.assertIn("HELLO", pytext.extract_text(img_path).upper())

        pdf_path = self.dir / "scanned.pdf"
        img.save(pdf_path, format="PDF")
        self.assertIn("HELLO", pdf_text.extract_text_from_pdf(pdf_path).upper())

        saved = image_ext.extract_images_from_pdf(pdf_path, self.dir / "imgs")
        self.assertEqual(len(saved), 1)
        explore.inspect_pdf(pdf_path)

    def test_tesseract_used_when_installed(self):
        img = Image.new("RGB", (50, 30), "white")
        with (
            patch.object(image_ext.shutil, "which", return_value="/usr/bin/tesseract"),
            patch.object(image_ext.pytesseract, "image_to_string", return_value="OK\n"),
        ):
            self.assertEqual(image_ext.ocr_image(img), "OK")

    def test_invalid_inputs(self):
        with self.assertRaises(FileNotFoundError):
            pytext.extract_text(self.dir / "missing.pdf")

        bad = self.dir / "note.txt"
        bad.write_text("hi", encoding="utf-8")
        with self.assertRaises(ValueError):
            pytext.extract_text(bad)


if __name__ == "__main__":
    unittest.main()
