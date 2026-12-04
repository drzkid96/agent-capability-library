import json
from pathlib import Path
import sys
import unittest
from urllib.parse import parse_qs,urlsplit
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from placement import solve
from review import links, validate


class Review(unittest.TestCase):
    def job(self):
        return json.loads((ROOT/"examples/local-grid.json").read_text())

    def test_known_transform(self):
        result=solve(self.job())
        self.assertEqual(result["assets"][0]["target"],[94,204])
        self.assertEqual(result["rotation_deg"],90)

    def test_withhold_failed_fit(self):
        job=self.job()
        job["controls"][-1]["target"][0]+=0.1
        self.assertEqual(solve(job)["assets"],[])

    def test_distinct_checkpoint(self):
        job=self.job()
        job["controls"][-1]["source"]=[0,0]
        with self.assertRaises(ValueError):
            solve(job)

    def test_url_axes(self):
        url=links(0.25,-0.75,-90)["street_view"]
        query=parse_qs(urlsplit(url).query)
        self.assertEqual(query["heading"],["270"])
        self.assertEqual(query["viewpoint"],["0.2500000,-0.7500000"])

    def test_observation(self):
        row=json.loads((ROOT/"examples/observation.json").read_text())
        self.assertEqual(validate(row),"occluded")
        row["status"]="field-confirmed"
        with self.assertRaises(ValueError):
            validate(row)

    def test_projection(self):
        try:
            from project import project
        except ImportError:
            self.skipTest("optional pyproj dependency")
        x,y,unit=project(0,0,"EPSG:3857")
        self.assertEqual((x,y),(0,0))
        self.assertIn("met",unit)
        with self.assertRaisesRegex(ValueError,"area of use"):
            project(0,89,"EPSG:3857")

    def test_field_record_requires_evidence_and_actual_date(self):
        row=json.loads((ROOT/"examples/observation.json").read_text())
        row.update(method="site-visit",status="field-confirmed")
        with self.assertRaisesRegex(ValueError,"field_evidence_id"):
            validate(row)
        row["field_evidence_id"]="synthetic-A"
        self.assertEqual(validate(row),"field-confirmed")
        row["reviewed_on"]="2100-01-01"
        with self.assertRaisesRegex(ValueError,"future"):
            validate(row)

