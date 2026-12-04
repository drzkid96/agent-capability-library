import csv, json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from inventory import prepare, finish, decide, read_csv, TICKET, OBS


class Inventory(unittest.TestCase):
    def test_complete_job(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            queue = root / "review"
            out = root / "out"
            prepare(ROOT / "examples/tickets.csv", queue)
            self.assertIn("map_action=pano", (queue / "queue.html").read_text())
            self.assertEqual(
                finish(queue, out, ROOT / "examples/completed.csv"), (1, 1)
            )
            features = json.loads((out / "candidate-edits.geojson").read_text())[
                "features"
            ]
            self.assertEqual(features[0]["geometry"]["coordinates"], [0.0021, 0.0011])
            self.assertIn("review-retirement", (out / "decisions.csv").read_text())
            self.assertNotIn("A01", (out / "field-visits.csv").read_text())
            self.assertEqual(features[0]["properties"]["observed_feature"], "panel and support")
            self.assertIn("footing", features[0]["properties"]["basis"])

    def test_no_coverage_requires_no_sighting_and_preserves_reason(self):
        ticket = read_csv(ROOT / "examples/tickets.csv", TICKET)["A02"]
        row = read_csv(ROOT / "examples/completed.csv", OBS)["A02"]
        row.update(status="no-coverage", observed_feature="", side_or_approach="",
                   image_month="", view_reference="", basis="No panorama covers this approach.")
        self.assertEqual(decide(ticket, row), ("field-visit", row["basis"], None))

    def test_prior_site_evidence_reaches_crew(self):
        observations = read_csv(ROOT / "examples/completed.csv", OBS)
        observations["A02"].update(method="site-visit", status="ambiguous",
                                   field_evidence_id="FIELD-17", view_reference="", image_month="")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            prepare(ROOT / "examples/tickets.csv", root / "review")
            with (root / "observations.csv").open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=OBS)
                writer.writeheader()
                writer.writerows(observations.values())
            finish(root / "review", root / "out", root / "observations.csv")
            with (root / "out/field-visits.csv").open(newline="") as stream:
                field_row, = csv.DictReader(stream)
            self.assertEqual(field_row["field_evidence_id"], "FIELD-17")
            self.assertEqual(field_row["reviewed_on"], observations["A02"]["reviewed_on"])

    def test_camera_stale_and_unreviewed(self):
        ticket = read_csv(ROOT / "examples/tickets.csv", TICKET)["A01"]
        row = read_csv(ROOT / "examples/completed.csv", OBS)["A01"]
        with self.assertRaises(ValueError):
            decide(ticket, dict(row, position_source="panorama-camera"))
        self.assertEqual(
            decide(ticket, dict(row, image_month="1999-06"))[0], "field-visit"
        )
        self.assertEqual(decide(ticket, dict(row, status=""))[0], "field-visit")

    def test_ticket_fields_and_future_imagery(self):
        ticket = read_csv(ROOT / "examples/tickets.csv", TICKET)["A01"]
        row = read_csv(ROOT / "examples/completed.csv", OBS)["A01"]
        with self.assertRaisesRegex(ValueError, "image month"):
            decide(ticket, dict(row, image_month="2099-01"))
        with self.assertRaisesRegex(ValueError, "evidence"):
            decide(ticket, dict(row, view_reference="  "))
        with tempfile.TemporaryDirectory() as tmp:
            extra = Path(tmp) / "extra.csv"
            with extra.open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=OBS + ["asset_type"])
                writer.writeheader()
                writer.writerow(dict(row, asset_type="incorrect"))
            self.assertNotIn("asset_type", read_csv(extra, OBS)["A01"])
