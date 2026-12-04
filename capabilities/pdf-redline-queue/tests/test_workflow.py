import csv, hashlib, io, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from markups import issues, visible
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import FreeText, Text
from pypdf.generic import DecodedStreamObject, NameObject, NumberObject, RectangleObject, TextStringObject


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

    def test_thread_state_rich_text_and_indirect_rectangle(self):
        writer = PdfWriter()
        page = writer.add_blank_page(width=200, height=100)
        page[NameObject("/UserUnit")] = NumberObject(2)
        writer.set_page_label(0, 0, prefix="C-17")
        parent = writer.add_annotation(0, Text(rect=(20, 30, 40, 50), text="Check the sign."))
        parent[NameObject("/NM")] = TextStringObject("comment-17")
        parent[NameObject("/Rect")] = writer._add_object(RectangleObject((20, 30, 40, 50)))
        reply = writer.add_annotation(0, Text(rect=(20, 30, 40, 50), text="Backcheck complete."))
        reply[NameObject("/IRT")] = parent.indirect_reference
        reply[NameObject("/StateModel")] = TextStringObject("Review")
        reply[NameObject("/State")] = TextStringObject("Completed")
        rich = writer.add_annotation(0, FreeText(text="", rect=(90, 70, 120, 82)))
        xml = DecodedStreamObject()
        xml.set_data(b"<body><p>Move the <b>stake</b> east.</p></body>")
        rich[NameObject("/RC")] = writer._add_object(xml)
        stream = io.BytesIO()
        writer.write(stream)
        first, reply, rich = issues(PdfReader(stream))
        self.assertEqual((first["page_label"], first["annotation_name"]), ("C-17", "comment-17"))
        self.assertEqual((first["from_left_pt"], first["from_top_pt"]), (60, 120))
        self.assertEqual((reply["reply_to"], reply["source_state_model"], reply["source_state"]),
                         (first["review_id"], "Review", "Completed"))
        self.assertEqual(reply["disposition"], "open")
        self.assertEqual(rich["comment"], "Move the stake east.")

    def test_cli_identifies_the_source_revision(self):
        pdf = ROOT / "examples/review.pdf"
        result = subprocess.run([sys.executable, "-B", ROOT / "src/markups.py", pdf],
                                capture_output=True, text=True, check=True)
        rows = list(csv.DictReader(io.StringIO(result.stdout)))
        self.assertEqual({r["source_pdf"] for r in rows}, {pdf.name})
        self.assertEqual({r["source_sha256"] for r in rows}, {hashlib.sha256(pdf.read_bytes()).hexdigest()})
