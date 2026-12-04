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

    def test_conflicting_tags_keep_quantity_out_of_either_class(self):
        doc = ezdxf.readfile(ROOT / "examples/takeoff.dxf")
        ref = doc.modelspace().add_blockref("POST", (12, 0))
        ref.add_attrib("TYPE", "P1")
        ref.add_attrib("type", "P2")
        rows = {r["attribute"]: r for r in schedule(doc, tag="TYPE")}
        self.assertEqual(rows["P1"]["count"], 5)
        self.assertEqual((rows[""]["count"], rows[""]["handles"]), (1, ref.dxf.handle))
        self.assertIn("conflicting tag values", rows[""]["review"])
        self.assertIn("'P1' | 'P2'", rows[""]["review"])

    def test_nested_instances_and_paper_legend_do_not_inflate_model_quantity(self):
        doc = ezdxf.readfile(ROOT / "examples/takeoff.dxf")
        assembly = doc.blocks.new("ASSEMBLY")
        assembly.add_blockref("POST", (0, 0))
        assembly.add_blockref("POST", (4, 0))
        doc.modelspace().add_blockref("ASSEMBLY", (20, 0))
        doc.modelspace().add_blockref("ASSEMBLY", (40, 0))
        doc.layouts.new("Legend").add_blockref("POST", (0, 0))
        doc.add_xref_def("base.dwg", "BASE")
        doc.modelspace().add_blockref("BASE", (0, 0))
        rows = {r["block"]: r for r in schedule(doc)}
        self.assertEqual(
            {name: r["count"] for name, r in rows.items()}, {"POST": 5, "ASSEMBLY": 2}
        )
        self.assertIn("nested INSERTs excluded", rows["ASSEMBLY"]["review"])
        self.assertEqual([r["count"] for r in schedule(doc, "Legend")], [1])
