import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from xrefs import inspect
import ezdxf


class Workflow(unittest.TestCase):
    def test_package(self):
        p = ROOT / "examples"
        rows = {r["block"]: r for r in inspect(p / "host.dxf", p)}
        self.assertEqual(
            [rows[k]["status"] for k in ("GRID", "SURFACE", "BASE")],
            ["relative-match", "missing", "ambiguous"],
        )
        self.assertEqual(rows["BASE"]["mode"], "overlay")

    def test_suggest_only(self):
        from shutil import copytree

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "kit"
            copytree(ROOT / "examples", p)
            (p / "refs/base.dxf").unlink()
            self.assertEqual(
                next(
                    r["status"]
                    for r in inspect(p / "host.dxf", p)
                    if r["block"] == "BASE"
                ),
                "repath-candidate",
            )

    def test_case_collision(self):
        from shutil import copytree, copyfile

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "kit"
            copytree(ROOT / "examples", root)
            alt = root / "refs/GRID.DXF"
            if alt.exists():
                self.skipTest("case-insensitive filesystem")
            copyfile(root / "refs/grid.dxf", alt)
            self.assertEqual(
                next(
                    r["status"]
                    for r in inspect(root / "host.dxf", root)
                    if r["block"] == "GRID"
                ),
                "ambiguous",
            )
