"""Keep public command links tied to the actual source snapshot."""

import hashlib
from pathlib import Path
import re
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / "autolisp"
INDEX = ROOT / "SDS-COMMANDS.md"
sys.path.insert(0, str(ROOT / "capabilities" / "autolisp-workbench" / "src"))
from lspcheck import check


class LispCatalog(unittest.TestCase):
    def test_every_command_has_one_entry_at_its_definition(self):
        rows = re.findall(
            r"^\| \[([\w-]+)\.lsp\]\(autolisp/commands/([\w-]+)\.lsp#L(\d+)\)",
            INDEX.read_text(encoding="utf-8"),
            re.MULTILINE,
        )
        sources = sorted(p.stem for p in (NATIVE / "commands").glob("*.lsp"))
        self.assertEqual(sorted(name for name, _, _ in rows), sources)
        for name, filename, line_number in rows:
            with self.subTest(command=name):
                self.assertEqual(filename, name)
                source = (NATIVE / "commands" / f"{name}.lsp").read_text(encoding="utf-8-sig")
                line = source.splitlines()[int(line_number) - 1]
                self.assertRegex(line, re.compile(rf"^\(defun\s+c:{re.escape(name)}[\s(]", re.I))

    def test_command_and_suite_files_match_the_snapshot_manifest(self):
        listed = {}
        for line in (NATIVE / "SOURCE.sha256").read_text().splitlines():
            digest, path = line.split("  ", 1)
            self.assertNotIn(path, listed)
            listed[path] = digest
        actual = {
            p.relative_to(NATIVE).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for directory in ("commands", "suites")
            for p in (NATIVE / directory).glob("*.lsp")
        }
        self.assertEqual(listed, actual)

    def test_suites_expose_the_indexed_commands(self):
        exported = set()
        for suite in (NATIVE / "suites").glob("*.lsp"):
            exported.update(re.findall(r"^\(defun\s+c:([\w-]+)[\s(]",
                                       suite.read_text(encoding="utf-8-sig").upper(), re.I | re.M))
        names = {p.stem.upper() for p in (NATIVE / "commands").glob("*.lsp")}
        self.assertFalse(names - exported, sorted(names - exported))

    def test_each_distributed_file_passes_the_portable_checker_on_its_own(self):
        for directory in ("commands", "suites"):
            for source in sorted((NATIVE / directory).glob("*.lsp")):
                with self.subTest(file=source.name):
                    self.assertEqual([], check([source]))

    def test_only_documented_files_differ_from_upstream(self):
        def fingerprints(name):
            rows = (NATIVE / name).read_text().splitlines()
            return {path: sha for sha, path in (row.split("  ", 1) for row in rows)}

        upstream = fingerprints("UPSTREAM.sha256")
        shipped = fingerprints("SOURCE.sha256")
        self.assertEqual(set(upstream), set(shipped))
        expected = {
            "commands/" + name + ".lsp"
            for name in ("BLKXP", "CB", "LCAPS", "LISPY", "NOPLOTLAYFRZ", "RB")
        }
        expected.update("suites/" + name + ".lsp" for name in ("EASYEDIT", "EASYLAYER", "EASYWORKFLOW"))
        self.assertEqual(expected, {name for name in upstream if upstream[name] != shipped[name]})


if __name__ == "__main__":
    unittest.main()
