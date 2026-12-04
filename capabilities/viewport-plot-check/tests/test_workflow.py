import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from viewports import report
import ezdxf


class Workflow(unittest.TestCase):
    def test_sheet_exceptions(self):
        rows = list(report(ezdxf.readfile(ROOT / "examples/sheets.dxf"), 0.2))
        self.assertEqual([r["count"] for r in rows], [2, 2])
        self.assertEqual(rows[0]["issue"], "")
        self.assertIn("unlocked", rows[1]["issue"])
        self.assertIn("check scale", rows[1]["issue"])

    def test_no_floating_view(self):
        self.assertEqual(list(report(ezdxf.new()))[0]["count"], 0)

    def test_nonplan_and_layout_scale(self):
        d = ezdxf.readfile(ROOT / "examples/sheets.dxf")
        l = d.layouts.get("Layout1")
        v = next(v for v in l.query("VIEWPORT") if v.dxf.id == 2)
        v.dxf.view_direction_vector = (1, 0, 1)
        l.dxf_layout.dxf.scale_denominator = 2
        issue = list(report(d, 0.2))[0]["issue"]
        self.assertIn("non-plan", issue)
        self.assertIn("layout plot scale", issue)
