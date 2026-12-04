import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from lengths import measure, arc_length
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
