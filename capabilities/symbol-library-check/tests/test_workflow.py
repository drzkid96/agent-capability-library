import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from symbols import inspect
import ezdxf


class Workflow(unittest.TestCase):
    def test_nested_override(self):
        d = ezdxf.readfile(ROOT / "examples/symbol.dxf")
        r = inspect(d, "SAMPLE")
        self.assertEqual(r["visited_definitions"], 2)
        self.assertEqual(r["base_point"], [2, 3, 0])
        self.assertEqual({x["block"] for x in r["findings"]}, {"INNER"})
        self.assertEqual(len(r["findings"]), 2)

    def test_clean_symbol(self):
        d = ezdxf.new()
        b = d.blocks.new("CLEAN")
        b.add_line((0, 0), (1, 0))
        self.assertEqual(inspect(d, "CLEAN")["findings"], [])

    def test_nested_attached_attribute(self):
        d = ezdxf.new()
        b = d.blocks.new("ROOT")
        d.blocks.new("CHILD")
        ref = b.add_blockref("CHILD", (0, 0))
        attr = ref.add_attrib("ID", "A", (0, 0), dxfattribs={"color": 1})
        self.assertTrue(
            any(r["handle"] == attr.dxf.handle for r in inspect(d, "ROOT")["findings"])
        )

    def test_inline_color_checks_rendered_runs_and_reports_stored_units(self):
        d = ezdxf.new(units=2)
        block = d.blocks.new("SIGN")
        block.block_record.dxf.units = 1
        red = block.add_mtext(r"{\C1;STOP}")
        green = block.add_mtext(r"{\c65280;EXIT}")
        block.add_mtext(r"\\C1;literal {\C256;ByLayer} {\C0;ByBlock}")
        line = block.add_line((0, 0), (4, 0), dxfattribs={"lineweight": -3})
        result = inspect(d, "SIGN")
        self.assertEqual(result["drawing_unit_code"], 2)
        self.assertEqual(result["block_unit_code"], 1)
        self.assertEqual(
            [(r["handle"], r["reason"]) for r in result["findings"]],
            [(red.dxf.handle, "fixed inline text color"), (green.dxf.handle, "fixed inline text color"),
             (line.dxf.handle, "uses drawing default lineweight")],
        )
