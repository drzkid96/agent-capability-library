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
