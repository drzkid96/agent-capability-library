import math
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

