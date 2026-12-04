import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sketch import compile_job
import ezdxf, json


class Workflow(unittest.TestCase):
    def job(self):
        return json.loads((ROOT / "examples/sketch.json").read_text())

    def test_geometry(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "plan.dxf"
            self.assertEqual(compile_job(self.job(), out)["objects"], 3)
            d = ezdxf.readfile(out)
            self.assertEqual(d.units, 6)
            circle = list(d.modelspace().query("CIRCLE"))[0]
            self.assertEqual(tuple(circle.dxf.center), (6, 5, 0))
            self.assertAlmostEqual(circle.dxf.radius, 0.2)
            with self.assertRaises(ValueError):
                compile_job(self.job(), out)

    def test_rejects_outside_footprint_and_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bad.dxf"
            for key, val in [("center", [0, 0]), ("id", "EDGE-1")]:
                j = self.job()
                j["objects"][1][key] = val
                with self.assertRaises(ValueError):
                    compile_job(j, out)
                self.assertFalse(out.exists())

    def test_rejects_geometry_that_would_be_silently_dropped(self):
        job = self.job()
        job["objects"][0]["bulges"] = [1, 0, 0]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "curb.dxf"
            with self.assertRaisesRegex(ValueError, "bulges"):
                compile_job(job, out)
            self.assertFalse(out.exists())

    def test_survey_feet_and_repeated_ring_endpoint(self):
        job = self.job()
        job["unit"] = "us-ft"
        edge = job["objects"][0]
        edge["closed"] = True
        edge["points"].append(edge["points"][0])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "overlay.dxf"
            compile_job(job, out)
            doc = ezdxf.readfile(out)
            self.assertEqual(doc.units, 21)
            self.assertEqual(doc.dxfversion, "AC1032")
            self.assertEqual(doc.header["$MEASUREMENT"], 0)
            ring, = doc.modelspace().query("LWPOLYLINE")
            self.assertTrue(ring.closed)
            self.assertEqual(list(ring.get_points("xy")), [(2, 2), (24, 2), (24, 15)])
