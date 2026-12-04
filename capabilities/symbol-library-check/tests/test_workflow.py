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
