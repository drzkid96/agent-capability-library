import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from takeoff import schedule
import ezdxf


class Workflow(unittest.TestCase):
    def test_arrays_in_scope(self):
        d = ezdxf.readfile(ROOT / "examples/takeoff.dxf")
        row = list(schedule(d, tag="TYPE"))[0]
        self.assertEqual((row["count"], row["attribute"]), (5, "P1"))
        self.assertEqual(len(row["handles"].split()), 2)

    def test_layout_boundary(self):
        d = ezdxf.readfile(ROOT / "examples/takeoff.dxf")
        self.assertEqual(list(schedule(d, "Layout1")), [])
        d.modelspace().add_blockref("*U9", (0, 0))
        self.assertTrue(any("missing definition" in r["review"] for r in schedule(d)))

    def test_constant_tag_and_reference_case(self):
        d = ezdxf.readfile(ROOT / "examples/takeoff.dxf")
        d.blocks["POST"].add_attdef(
            "MATERIAL", (0, 0), text="STEEL", dxfattribs={"flags": 2}
        )
        d.modelspace().add_blockref("post", (0, 0))
        rows = list(schedule(d, tag="material"))
        self.assertEqual(
            [(r["block"], r["attribute"], r["count"]) for r in rows],
            [("POST", "STEEL", 6)],
        )
