from pathlib import Path
import json
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from build import build
from lspcheck import check


class Builds(unittest.TestCase):
    def test_repeatable_loadable_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            a,b=[Path(tmp)/name for name in ("a.lsp","b.lsp")]
            revision=build(ROOT/"examples/build.json",a)
            self.assertEqual(revision,build(ROOT/"examples/build.json",b))
            self.assertEqual(check([a]),[])
            self.assertEqual(a.read_bytes(),b.read_bytes())
            self.assertIn(revision,a.read_text())
            with self.assertRaises(FileExistsError):
                build(ROOT/"examples/build.json",a)

    def test_rejects_escape_and_bad_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            f=p/"build.json"
            for name in ("../elsewhere.lsp","bad.lsp"):
                f.write_text(json.dumps({"sources":[name]}))
                (p/"bad.lsp").write_text("(defun broken")
                with self.assertRaises(ValueError):
                    build(f,p/"out.lsp")
                self.assertFalse((p/"out.lsp").exists())

