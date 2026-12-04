import json
import math
import subprocess
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from curve import solve


class Curves(unittest.TestCase):
    def test_known(self):
        data=solve([0,0],[12,4],0)
        self.assertAlmostEqual(data["radius"],10)
        self.assertEqual(data["vertices"][1][:2],[6,2])

    def test_independent_circle_and_tangents(self):
        for angle in [0, 0.75, 2.8, -1.5]:
            for side in [-9, 3, 12]:
                c,s=math.cos(angle),math.sin(angle)
                start=[800,1200]
                end=[800+12*c-side*s,1200+12*s+side*c]
                data=solve(start,end,angle)
                vs=data["vertices"]
                prev=None
                for a,b in zip(vs,vs[1:]):
                    chord=complex(b[0]-a[0],b[1]-a[1])
                    sweep=4*math.atan(a[2])
                    radius=abs(chord)/(2*abs(math.sin(sweep/2)))
                    self.assertAlmostEqual(radius,data["radius"])
                    direction=math.atan2(chord.imag,chord.real)
                    first=complex(math.cos(direction-sweep/2),math.sin(direction-sweep/2))
                    last=complex(math.cos(direction+sweep/2),math.sin(direction+sweep/2))
                    self.assertAlmostEqual(abs(first-(prev if prev is not None else complex(c,s))),0)
                    prev=last
                self.assertAlmostEqual(abs(prev-complex(c,s)),0)

    def test_rejects_degenerate(self):
        for end in ([0,0],[12,0],[-2,3],[0,3],[float("nan"),3]):
            with self.assertRaises(ValueError):
                solve([0,0],end,0)

    def test_horizontal_xyz(self):
        reference = solve((0, 0), (12, 4), 0)
        self.assertEqual(reference["elevation"], 0)
        raised = solve((0, 0, 17), (12, 4, 17.0000000001), 0)
        self.assertEqual(raised["elevation"], 17)
        self.assertEqual(raised["vertices"], reference["vertices"])
        with self.assertRaisesRegex(ValueError, "equal WCS elevations"):
            solve((0, 0, 17), (12, 4, 18), 0)

    def test_point_dimensions(self):
        for a, b in [((0,), (12, 4)), ((0, 0), (12, 4, 0)), ((0, 0, 1, 2), (12, 4, 1, 2))]:
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                solve(a, b, 0)

    def test_cli_xyz_and_tolerance(self):
        cli = Path(__file__).resolve().parents[1] / "src" / "curve.py"
        args = [sys.executable, str(cli), "0", "0", "5", "12", "-4", "5.01"]
        good = subprocess.run([*args, "--tolerance", "0.02"], capture_output=True, text=True)
        self.assertEqual(good.returncode, 0, good.stderr)
        result = json.loads(good.stdout)
        self.assertEqual(result["elevation"], 5)
        self.assertLess(result["vertices"][0][2], 0)
        bad = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)
        self.assertIn("equal WCS elevations", bad.stderr)

