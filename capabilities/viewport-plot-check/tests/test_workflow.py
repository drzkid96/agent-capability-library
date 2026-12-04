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

    def test_pan_target_and_paper_position_are_reported_separately(self):
        doc = ezdxf.readfile(ROOT / "examples/sheets.dxf")
        before = next(report(doc))
        view = doc.entitydb[before["handle"]]
        view.dxf.view_center_point = (10002, 20002)
        view.dxf.view_target_point = (10, 20, 30)
        view.dxf.center = (70, 90, 0)
        after = next(report(doc))
        self.assertEqual((before["view_center_x"], before["view_center_y"]), (2, 2))
        self.assertEqual(
            (after["view_center_x"], after["view_center_y"]), (10002, 20002)
        )
        self.assertEqual(
            (after["target_x"], after["target_y"], after["target_z"]), (10, 20, 30)
        )
        self.assertEqual((after["paper_center_x"], after["paper_center_y"]), (70, 90))
        self.assertEqual(before["paper_per_model"], after["paper_per_model"])

    def test_detail_and_cover_are_independent_layouts(self):
        doc = ezdxf.readfile(ROOT / "examples/sheets.dxf")
        doc.layouts.new("Cover")
        detail = doc.layouts.new("C-502")
        doc.layers.new("EX-UTIL")
        view = detail.add_viewport(
            (80, 40),
            (100, 40),
            (0, 0),
            view_height=80,
            dxfattribs={"flags": 16384, "view_twist_angle": 15},
        )
        view.freeze("EX-UTIL")
        rows = list(report(doc, 0.2))
        cover = next(r for r in rows if r["layout"] == "Cover")
        detail_row = next(r for r in rows if r["layout"] == "C-502")
        self.assertEqual(cover["count"], 0)
        self.assertEqual((detail_row["count"], detail_row["paper_per_model"]), (1, 0.5))
        self.assertEqual(detail_row["issue"], "check scale")
        self.assertEqual(
            (detail_row["twist_degrees"], detail_row["frozen_layers"]), (15, "EX-UTIL")
        )

    def test_active_standard_plot_scale_uses_preset_and_ignores_inactive_custom_fields(
        self,
    ):
        doc = ezdxf.readfile(ROOT / "examples/sheets.dxf")
        settings = doc.layouts.get("Layout1").dxf_layout.dxf
        settings.plot_layout_flags |= 16
        for preset, denominator, label, issue in [
            (0, 1, "fit to paper", "check layout plot scale"),
            (17, 1, "standard 1:2", "check layout plot scale"),
            (16, 2, "standard 1:1", ""),
        ]:
            with self.subTest(preset=preset):
                settings.standard_scale_type = preset
                settings.scale_denominator = denominator
                row = next(report(doc, 0.2))
                self.assertEqual(
                    (row["layout_plot_scale"], row["issue"]), (label, issue)
                )
