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
