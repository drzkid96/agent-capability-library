import math, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from redlines import apply, export
import csv, ezdxf


class Workflow(unittest.TestCase):
    def test_scope_and_persistence(self):
        p = ROOT / "examples"
        source = p / "notes.dxf"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "edited.dxf"
            self.assertEqual(apply(source, p / "approved.csv", out), 1)
            note = [r for r in export(out) if r["before"] == "VERIFY CLEARANCE"]
            self.assertEqual([r["layout"] for r in note], ["Layout1"])
            self.assertEqual(
                sum(r["before"] == "CHECK DIMENSION" for r in export(out)), 1
            )
            with self.assertRaises(ValueError):
                apply(source, p / "approved.csv", out)

    def test_stale_source(self):
        p = ROOT / "examples"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            src = folder / "stale.dxf"
            doc = ezdxf.readfile(p / "notes.dxf")
            doc.modelspace().add_point((0, 0))
            doc.saveas(src)
            with self.assertRaisesRegex(ValueError, "stale"):
                apply(src, p / "approved.csv", folder / "out.dxf")
            self.assertFalse((folder / "out.dxf").exists())

    def test_definition_and_linked_field_protection(self):
        from redlines import signature

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            d = ezdxf.new()
            b = d.blocks.new("SHARED")
            inside = b.add_text("A")
            field = d.modelspace().add_text("A")
            field.new_extension_dict().add_dictionary("ACAD_FIELD")
            src = p / "notes.dxf"
            d.saveas(src)
            for ent, layout, reason in [
                (inside, "SHARED", "definition"),
                (field, "Model", "linked field"),
            ]:
                row = dict(
                    source_sha256=signature(src),
                    layout=layout,
                    layer="0",
                    handle=ent.dxf.handle,
                    before="A",
                    after="B",
                )
                with (p / "edit.csv").open("w", newline="") as stream:
                    w = csv.DictWriter(stream, fieldnames=row)
                    w.writeheader()
                    w.writerow(row)
                with self.assertRaisesRegex(ValueError, reason):
                    apply(src, p / "edit.csv", p / "result.dxf")
                self.assertFalse((p / "result.dxf").exists())

    def test_export_marks_fields_and_formatting_and_omits_block_attributes(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "sheet.dxf"
            doc = ezdxf.new()
            sheet = doc.layouts.new("C-202")
            plain = sheet.add_text("PLAIN")
            rich = sheet.add_mtext(r"LINE ONE\PLINE TWO")
            field = sheet.add_text("FIELD")
            field.new_extension_dict().add_dictionary("ACAD_FIELD")
            doc.blocks.new("TITLE").add_attdef("SHEET", (0, 0))
            title = sheet.add_blockref("TITLE", (0, 0))
            title.add_attrib("SHEET", "C-202")
            doc.saveas(source)
            rows = {r["handle"]: r for r in export(source)}
            self.assertEqual(
                set(rows), {plain.dxf.handle, rich.dxf.handle, field.dxf.handle}
            )
            self.assertEqual(rows[plain.dxf.handle]["edit_status"], "plain text")
            self.assertIn("formatted", rows[rich.dxf.handle]["edit_status"])
            self.assertIn("linked field", rows[field.dxf.handle]["edit_status"])
            self.assertTrue(all(r["layout"] == "C-202" for r in rows.values()))

    def test_percent_at_edit_boundary_and_mixed_list_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            doc = ezdxf.new()
            doc.modelspace().add_text("50%")
            doc.modelspace().add_mtext(r"ONE\PTWO")
            source = folder / "sheet.dxf"
            doc.saveas(source)
            plain, formatted = list(export(source))
            plain["after"] = "% COMPLETE"
            formatted["after"] = "TWO LINES"
            schedule = folder / "edits.csv"
            output = folder / "revised.dxf"
            for rows in ([plain, formatted], [plain]):
                with schedule.open("w", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=plain)
                    writer.writeheader()
                    writer.writerows(rows)
                if len(rows) == 2:
                    with self.assertRaisesRegex(ValueError, "formatted"):
                        apply(source, schedule, output)
                    self.assertFalse(output.exists())
                else:
                    self.assertEqual(apply(source, schedule, output), 1)
                    self.assertEqual(next(export(output))["before"], "% COMPLETE")
