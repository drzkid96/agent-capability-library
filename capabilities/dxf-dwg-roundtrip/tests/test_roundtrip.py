import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile
import ezdxf
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/"src"),str(ROOT/"examples")]
from roundtrip import compare, convert
from make_fixture import make


class Conversion(unittest.TestCase):
    def assert_changed_record(self, before, after, record_type):
        diff = compare(before, after)
        self.assertEqual((diff["missing"],diff["added"]), (1, 1), diff)
        self.assertEqual(json.loads(diff["missing_examples"][0])[0], record_type)
        self.assertEqual(diff["unmeasured"], [])

    def test_geometry_and_multiplicity(self):
        a,b=ezdxf.new(),ezdxf.new()
        for doc in (a,b):
            doc.modelspace().add_line((0,0),(2,0))
        self.assertEqual(compare(a,b)["missing"],0)
        b.modelspace().add_line((0,0),(2,0))
        self.assertEqual(compare(a,b)["added"],1)
        list(b.modelspace())[0].dxf.end=(7,0)
        self.assertGreater(compare(a,b)["added"],0)

    def test_unsupported_is_explicit(self):
        d=ezdxf.new()
        d.modelspace().add_spline([(0,0),(1,2),(3,4)])
        self.assertIn("SPLINE",compare(d,d)["unmeasured"])

    def test_changed_drawing_default(self):
        a,b=ezdxf.new(),ezdxf.new()
        b.header["$DIMSTYLE"]="different"
        self.assertEqual(compare(a,b)["missing"],1)

    def test_plot_and_layer_settings(self):
        for field, value in [("plot", 0), ("true_color", 0x00FF00)]:
            with self.subTest(field=field):
                a, b = ezdxf.new(), ezdxf.new()
                b.layers.get("0").dxf.set(field, value)
                self.assert_changed_record(a, b, "layer")
        a, b = ezdxf.new(), ezdxf.new()
        b.layout().dxf.scale_denominator = 200
        self.assert_changed_record(a, b, "layout")
        b.layout().dxf.scale_denominator = 1
        b.header["$DIMSCALE"] = 48
        self.assert_changed_record(a, b, "header")

    def test_block_units_and_editability(self):
        for field, value in [("units", 4), ("explode", 0), ("scale", 1)]:
            with self.subTest(field=field):
                a, b = ezdxf.new(), ezdxf.new()
                for doc in (a,b):
                    doc.blocks.new("ARM")
                b.blocks.get("ARM").block_record.dxf.set(field, value)
                self.assert_changed_record(a, b, "block")

    def test_symbol_definitions_and_transparency(self):
        a, b = ezdxf.new(), ezdxf.new()
        for doc in (a,b):
            doc.modelspace().add_line((0, 0), (1, 0))
        b.modelspace().query("LINE").first.transparency = 0.75
        self.assert_changed_record(a, b, "entity")
        a, b = ezdxf.new(), ezdxf.new()
        b.styles.get("Standard").dxf.font = "romans.shx"
        self.assert_changed_record(a, b, "text-style")
        a, b = ezdxf.new(), ezdxf.new()
        a.linetypes.add("DASH", [1, 0.5, -0.5])
        b.linetypes.add("DASH", [1, 0.75, -0.25])
        self.assert_changed_record(a, b, "linetype")

    def test_mtext_spatial_direction_and_spacing(self):
        for field, value in [("text_direction", (1, 0, -1)), ("line_spacing_factor", 2), ("flow_direction", 3)]:
            with self.subTest(field=field):
                a, b = ezdxf.new(), ezdxf.new()
                for doc in (a, b):
                    doc.modelspace().add_mtext("Line 1\\PLine 2", dxfattribs={
                        "extrusion": (0, 1, 0), "text_direction": (1, 0, 1)})
                b.modelspace().query("MTEXT").first.dxf.set(field, value)
                self.assert_changed_record(a, b, "entity")

    def test_extra_block_data_and_complex_linetypes(self):
        doc = ezdxf.new()
        doc.blocks.new("ARM").block_record.new_extension_dict()
        doc.linetypes.add("GAS", 'A,.5,-.2,["GAS",STANDARD,S=.1],-.25', length=0.95)
        self.assertEqual(compare(doc, doc)["unmeasured"], ["block extension data", "complex linetype: GAS"])

    def test_stable_sketch_ids_are_compared(self):
        a,b=ezdxf.new(),ezdxf.new()
        for doc,key in [(a,"A"),(b,"B")]:
            doc.appids.new("SKETCH_ID")
            obj=doc.modelspace().add_line((0,0),(1,1))
            obj.set_xdata("SKETCH_ID",[(1000,key)])
        result=compare(a,b)
        self.assertEqual(result["missing"],1)
        self.assertEqual(result["unmeasured"],[])

    @unittest.skipUnless(shutil.which("dxf2dwg") and shutil.which("dwg2dxf"),"install LibreDWG")
    def test_native_roundtrip(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t); src=p/"input.dxf"; out=p/"result.zip"
            make(src)
            report=convert(src,out,"r2000")
            self.assertEqual(report["status"],"checked-fields-match",report)
            with zipfile.ZipFile(out) as z:
                self.assertEqual(z.read("drawing.dwg")[:6],b"AC1015")
                self.assertEqual(json.loads(z.read("report.json")),report)
            with self.assertRaises(FileExistsError):
                convert(src,out,"r2000")

    @unittest.skipUnless(shutil.which("dxf2dwg") and shutil.which("dwg2dxf"),"install LibreDWG")
    def test_native_nonplot_readback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            doc = ezdxf.new("R2018")
            doc.header["$DIMSTYLE"] = "Standard"
            doc.layers.add("NO-PLOT", plot=0)
            doc.modelspace().add_line((0, 0), (1, 0), dxfattribs={"layer": "NO-PLOT"})
            doc.saveas(root / "in.dxf")
            report = convert(root / "in.dxf", root / "review.zip", "r2018", review=True)
            with zipfile.ZipFile(root / "review.zip") as packet:
                readback = Path(packet.extract("readback.dxf", root))
            if ezdxf.readfile(readback).layers.get("NO-PLOT").dxf.plot:
                self.assertEqual(report["status"], "review-required")
                self.assertTrue(any('"plot":0' in row for row in report["comparison"]["missing_examples"]))
            else:
                self.assertEqual(report["status"], "checked-fields-match", report)
