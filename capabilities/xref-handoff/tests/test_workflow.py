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

    def test_host_cannot_be_its_own_reference_or_repath_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "base.dxf"
            doc = ezdxf.new()
            doc.add_xref_def("base.dxf", "SELF")
            doc.add_xref_def(r"X:\archive\base.dxf", "OLD")
            doc.saveas(source)
            rows = {row["block"]: row for row in inspect(source, root)}
            self.assertEqual(rows["SELF"]["status"], "self-reference")
            self.assertEqual(rows["OLD"]["status"], "missing")
            self.assertTrue(
                all(row["package_candidates"] == "" for row in rows.values())
            )
            (root / "ref").mkdir()
            ezdxf.new().saveas(root / "ref/base.dxf")
            row = next(row for row in inspect(source, root) if row["block"] == "OLD")
            self.assertEqual(
                (row["status"], row["package_candidates"]),
                ("repath-candidate", "ref/base.dxf"),
            )

    def test_nested_child_is_a_separate_host(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "refs").mkdir()
            host = ezdxf.new()
            host.add_xref_def("refs/base.dxf", "BASE")
            host.saveas(root / "issue.dxf")
            child = ezdxf.new()
            child.add_xref_def("curb.dwg", "CURB")
            child.saveas(root / "refs/base.dxf")
            host_rows = list(inspect(root / "issue.dxf", root))
            child_rows = list(inspect(root / "refs/base.dxf", root))
            self.assertEqual(
                [(r["block"], r["status"]) for r in host_rows],
                [("BASE", "relative-match")],
            )
            self.assertEqual(
                [(r["block"], r["status"]) for r in child_rows], [("CURB", "missing")]
            )

    def test_declared_native_host_cannot_be_selected_as_a_dwg_replacement(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "base.dxf"
            native = root / "base.dwg"
            native.touch()
            doc = ezdxf.new()
            doc.add_xref_def("base.dwg", "SELF")
            doc.add_xref_def("old/base.dwg", "OLD")
            doc.saveas(source)
            rows = {row["block"]: row for row in inspect(source, root, native)}
            self.assertEqual(rows["SELF"]["status"], "self-reference")
            self.assertEqual(rows["OLD"]["status"], "missing")
            (root / "refs").mkdir()
            (root / "refs/base.dwg").touch()
            rerun = {row["block"]: row for row in inspect(source, root, native)}
            self.assertEqual(rerun["OLD"]["package_candidates"], "refs/base.dwg")
            self.assertEqual(rerun["OLD"]["status"], "repath-candidate")
