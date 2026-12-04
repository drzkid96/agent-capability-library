import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from grip_lab import compile_spec, witness


class Grip(unittest.TestCase):
    def setUp(self):
        self.spec=json.loads((ROOT/"examples/arm.json").read_text())
        self.observed=json.loads((ROOT/"examples/witness.json").read_text())

    def test_seed(self):
        source=compile_spec(self.spec)
        self.assertIn('(11 8.0 0.0 0.0)',source)
        self.assertNotIn("@NAME@",source)

    def test_custom_handoff(self):
        spec = {"name": "PIVOT_ARM", "length": 12.5, "angles_degrees": [37, -58]}
        source = compile_spec(spec)
        self.assertIn('(2 . "PIVOT_ARM")', source)
        self.assertIn('(11 12.5 0.0 0.0)', source)
        self.assertIn('37, -58', source)
        obs = {"base": [100, 200], "start": [100, 200], "end": [109.98294387559116, 207.5226877894006]}
        self.assertTrue(witness(spec, obs, 37)["match"])
        self.assertFalse(witness(spec, obs, -58)["match"])

    def test_angle_and_anchor(self):
        self.assertTrue(witness(self.spec,self.observed,90)["match"])
        self.assertFalse(witness(self.spec,self.observed,30)["match"])
        self.observed["start"]=[1,1]
        self.assertFalse(witness(self.spec,self.observed,90)["match"])

    def test_reverse_endpoints(self):
        self.observed["start"],self.observed["end"]=self.observed["end"],self.observed["start"]
        self.assertTrue(witness(self.spec,self.observed,90)["match"])

    def test_invalid_spec(self):
        for patch in [{"name":"bad name"},{"length":0},{"angles_degrees":[0,360]}]:
            with self.assertRaises(ValueError):
                compile_spec(dict(self.spec,**patch))

    def test_equivalent_angle(self):
        self.observed["end"]=[8/2**0.5,-8/2**0.5]
        self.assertTrue(witness(self.spec,self.observed,315)["match"])

