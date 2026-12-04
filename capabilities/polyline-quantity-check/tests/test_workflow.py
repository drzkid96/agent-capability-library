import csv, io, math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from lengths import measure, arc_length, report
import ezdxf


class Workflow(unittest.TestCase):
    def test_chord_vs_arc(self):
        r = list(measure(ezdxf.readfile(ROOT / "examples/quantity.dxf"), {"measure"}))
        self.assertEqual(r[0]["length"], 5)
        self.assertAlmostEqual(r[1]["length"], math.pi)
        self.assertIsNone(r[2]["length"])

    def test_closed_return_and_sign(self):
        d = ezdxf.new()
        d.modelspace().add_lwpolyline([(0, 0), (0, 3), (4, 0)], close=True)
        self.assertEqual(list(measure(d, set()))[0]["length"], 12)
        self.assertAlmostEqual(arc_length(2, -1), math.pi)

    def test_combines_layer_spelling_and_reports_empty_and_unknown_layers(self):
        doc = ezdxf.new(units=2)
        doc.layers.add("CURB")
        doc.layers.add("EMPTY")
        space = doc.modelspace()
        space.add_line((0, 0), (3, 4), dxfattribs={"layer": "CURB"})
        space.add_line((10, 0), (14, 0), dxfattribs={"layer": "curb"})
        space.add_arc((0, 0), 1, 0, 360, dxfattribs={"layer": "CURB"})
        output = io.StringIO()
        report(doc, ["cuRb", "EMPTY"], True, output)
        curb, empty = csv.DictReader(io.StringIO(output.getvalue()))
        self.assertEqual((curb["layer"], curb["measured_entities"]), ("CURB", "3"))
        self.assertAlmostEqual(float(curb["measured_length"]), 9 + 2 * math.pi)
        self.assertEqual((empty["layer"], empty["measured_entities"]), ("EMPTY", "0"))
        with self.assertRaisesRegex(ValueError, "CRUB"):
            report(doc, ["CRUB"], True, io.StringIO())

    def test_detail_carries_units_and_totals_count_coincident_vertex_warning(self):
        doc = ezdxf.new(units=2)
        doc.modelspace().add_lwpolyline([(0, 0), (0, 0), (1, 0)])
        for totals, column, expected in (
            (False, "drawing_unit_code", "2"), (True, "flagged_measured_entities", "1")
        ):
            output = io.StringIO()
            report(doc, ["0"], totals, output)
            row, = csv.DictReader(io.StringIO(output.getvalue()))
            self.assertEqual(row[column], expected)
