import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from markups import issues, visible
from pypdf import PdfReader
from pypdf.generic import RectangleObject


class Workflow(unittest.TestCase):
    def test_rotated_cropped_page(self):
        r = list(issues(PdfReader(ROOT / "examples/review.pdf")))
        self.assertEqual(len(r), 2)
        self.assertEqual((r[0]["from_left_pt"], r[0]["from_top_pt"]), (60, 50))
        self.assertEqual(r[1]["comment"], "Move label clear of linework.")

    def test_all_orientations(self):
        b = RectangleObject([1, 2, 11, 22])
        self.assertEqual(
            [visible(3, 5, b, n) for n in (0, 90, 180, 270)],
            [(2, 17), (3, 2), (8, 3), (17, 8)],
        )
