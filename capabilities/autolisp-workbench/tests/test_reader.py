import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lspcheck import check, forms, ReaderError


class ReaderTests(unittest.TestCase):
    def test_strings_and_comments(self):
        self.assertEqual(len(forms('("a\\\"()"; ignored )\n ;| ( |; 42)')), 1)

    def test_bad_syntax(self):
        for text in ["(", ")", "'", '"text', ";| no end", "(a .)", "(. x)", "(a . b c)"]:
            with self.subTest(text=text), self.assertRaises(ReaderError):
                forms(text)

    def test_quoted_data(self):
        self.assertEqual(len(forms("'(1 . (a b))")), 1)

    def test_cross_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp)/"a.lsp", Path(tmp)/"b.lsp"
            a.write_text("(defun w:f (x / y) x)")
            b.write_text("(w:f) '(w:f) (setq T 1) (tan 1) (numberp 1)")
            self.assertEqual(sorted(r["code"] for r in check([a,b])), ["arity","binding","dialect"])

    def test_shadow_and_location(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"a.lsp"
            p.write_text("\n(defun f (a / t a) a)")
            self.assertEqual([(r["code"],r["line"]) for r in check([p])], [("binding",2)]*2)

    def test_builtin_arity_and_invalid_setq(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"bad.lsp"
            p.write_text("(entget) (trans '(1 2) 0) (setq 42 1) (setq okay 1)")
            self.assertEqual(sorted(r["code"] for r in check([p])),["arity","arity","binding"])

    def test_scoped_missing_direct_calls(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "action.lsp"
            p.write_text("(defun c:RUN () (arm:missing) (external:hook) '(arm:data))")
            self.assertEqual(check([p]), [])
            issues = check([p], ["ARM:"])
            self.assertEqual([(i["code"], i["message"]) for i in issues],
                             [("undefined-local", "no definition in these sources for arm:missing")])

    def test_top_level_progn_definitions(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "wrapped.lsp"
            p.write_text("(progn (progn (defun arm:length (x) x))) (arm:length)")
            self.assertEqual([i["code"] for i in check([p], ["arm:"])], ["arity"])

