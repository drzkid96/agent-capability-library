"""Turn asset inventory questions into a browser review queue, GIS edits and field visits."""

import argparse
import csv
from datetime import date
from html import escape
import json
import math
from pathlib import Path
import sys
import tempfile
from urllib.parse import urlencode
from review import links, validate

TICKET = [
    "id",
    "purpose",
    "asset_type",
    "search_area",
    "approach",
    "search_lat",
    "search_lon",
    "heading",
    "earliest_image_month",
]
OBS = [
    "id",
    "method",
    "status",
    "observed_feature",
    "side_or_approach",
    "basis",
    "reviewed_on",
    "image_month",
    "view_reference",
    "field_evidence_id",
    "asset_lon",
    "asset_lat",
    "position_source",
]
POS = {"digitized-on-map", "field-measured", "checked-existing-point"}
STATES = {
    "visible",
    "ambiguous",
    "occluded",
    "no-coverage",
    "field-confirmed",
    "field-absent",
    "not-seen",
}


def read_csv(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not set(columns) <= set(reader.fieldnames or []):
            raise ValueError(f"{path.name} needs columns {', '.join(columns)}")
        rows = list(reader)
    if (
        not rows
        or any(not (r["id"] or "").strip() for r in rows)
        or len({r["id"] for r in rows}) != len(rows)
    ):
        raise ValueError(f"{path.name} needs one distinct ID per row")
    if any(any(r.get(c) is None for c in columns) for r in rows):
        raise ValueError(f"{path.name} has an incomplete row")
    return {r["id"]: {c: r[c] for c in columns} for r in rows}


def write_csv(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def month(value):
    if len(value) != 7:
        raise ValueError("use YYYY-MM")
    return date.fromisoformat(value + "-01")


def position(row, x, y):
    if not row[x] and not row[y]:
        return None
    lon, lat = float(row[x]), float(row[y])
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("expected a valid WGS84 longitude and latitude")
    return [lon, lat]


def prepare(tickets, folder):
    rows = read_csv(tickets, TICKET)
    blocks = []
    for r in rows.values():
        if r["purpose"] not in {"add-if-found", "check-existing"} or not all(
            r[k].strip() for k in ["asset_type", "search_area", "approach"]
        ):
            raise ValueError(
                f"{r['id']}: specify purpose, asset, search area and approach"
            )
        if r["earliest_image_month"]:
            month(r["earliest_image_month"])
        coords = position(r, "search_lon", "search_lat")
        if coords:
            lon, lat = coords
            urls = links(lat, lon, float(r["heading"] or 0))
        else:
            urls = {
                "map": "https://www.google.com/maps/search/?"
                + urlencode(dict(api=1, query=r["search_area"]))
            }
        anchors = " · ".join(
            f'<a href="{escape(url,quote=True)}">{label}</a>'
            for label, url in urls.items()
        )
        cutoff = escape(r["earliest_image_month"] or "any documented date")
        blocks.append(
            f'<li><strong>{escape(r["id"])} · {escape(r["asset_type"])}</strong><p>{escape(r["search_area"])} — {escape(r["approach"])}</p><p>Earliest usable imagery: {cutoff}</p>{anchors}</li>'
        )
    folder.mkdir()
    write_csv(folder / "tickets.csv", TICKET, rows.values())
    write_csv(folder / "observations.csv", OBS, [{"id": k} for k in rows])
    html = (
        '<!doctype html><html lang="en"><meta charset="utf-8"><title>Inventory review queue</title><style>body{font:17px "Albert Sans",sans-serif;color:#16373d;max-width:48rem;margin:3rem auto;padding:0 1rem}li{margin-bottom:2rem}a{color:#09635d}p{margin:.4rem 0}</style><h1>Inventory review queue</h1><p>Open each search, check the approach in Street View and record the supporting view. Return to observations.csv for the decision.</p><ol>'
        + "".join(blocks)
        + "</ol></html>"
    )
    (folder / "queue.html").write_text(html, encoding="utf-8")


def decide(ticket, row):
    status = row["status"]
    if not status:
        return "field-visit", "Desk review not completed.", None
    if status not in STATES:
        raise ValueError("unknown observation status")
    normalized = dict(row, asset_id=row["id"])
    if status in {"not-seen", "field-absent"}:
        normalized["status"] = (
            "ambiguous" if status == "not-seen" else "field-confirmed"
        )
    validate(normalized)
    if status == "no-coverage":
        return "field-visit", row["basis"], None
    if ticket["earliest_image_month"] and row["method"] == "imagery":
        minimum = month(ticket["earliest_image_month"])
        if row["image_month"] in ("", "unknown") or month(row["image_month"]) < minimum:
            return "field-visit", "Imagery date does not meet the work order.", None
    if status == "field-absent":
        return (
            (
                "review-retirement"
                if ticket["purpose"] == "check-existing"
                else "close-search"
            ),
            row["basis"],
            None,
        )
    if status not in {"visible", "field-confirmed"}:
        return "field-visit", row["basis"], None
    coordinate = position(row, "asset_lon", "asset_lat")
    if not coordinate:
        return (
            "field-visit",
            "Feature identified. Collect a usable asset position.",
            None,
        )
    if row["position_source"] not in POS:
        raise ValueError(
            "state how the asset itself was positioned; camera coordinates are ineligible"
        )
    if (
        row["position_source"] == "checked-existing-point"
        and ticket["purpose"] != "check-existing"
    ):
        raise ValueError("existing point requires an existing inventory item")
    if row["position_source"] == "field-measured" and row["method"] != "site-visit":
        raise ValueError("field-measured position requires a site-visit observation")
    return (
        (
            "add-candidate"
            if ticket["purpose"] == "add-if-found"
            else "confirm-existing"
        ),
        row["basis"],
        coordinate,
    )


def finish(folder, destination, observations=None):
    tickets = read_csv(folder / "tickets.csv", TICKET)
    rows = read_csv(observations or folder / "observations.csv", OBS)
    if set(tickets) != set(rows):
        raise ValueError("review IDs differ from original tickets")
    all_rows, features = [], []
    for key, t in tickets.items():
        r = rows[key]
        try:
            action, reason, xy = decide(t, r)
        except (ValueError, KeyError) as exc:
            raise ValueError(f"{key}: {exc}") from exc
        item = {**t, **r, "action": action, "reason": reason}
        all_rows.append(item)
        if xy:
            features.append(
                {
                    "type": "Feature",
                    "id": key,
                    "geometry": {"type": "Point", "coordinates": xy},
                    "properties": {
                        k: item[k]
                        for k in [
                            "asset_type",
                            "action",
                            "search_area",
                            "approach",
                            "observed_feature",
                            "side_or_approach",
                            "basis",
                            "method",
                            "position_source",
                            "reviewed_on",
                            "image_month",
                            "view_reference",
                            "field_evidence_id",
                        ]
                    },
                }
            )
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        packet = Path(temp) / "packet"
        packet.mkdir()
        cols = TICKET + OBS[1:] + ["action", "reason"]
        write_csv(packet / "decisions.csv", cols, all_rows)
        write_csv(
            packet / "field-visits.csv",
            [
                "id",
                "asset_type",
                "search_area",
                "approach",
                "search_lat",
                "search_lon",
                "heading",
                "earliest_image_month",
                "method",
                "status",
                "side_or_approach",
                "observed_feature",
                "basis",
                "reason",
                "reviewed_on",
                "image_month",
                "view_reference",
                "field_evidence_id",
            ],
            [r for r in all_rows if r["action"] == "field-visit"],
        )
        (packet / "candidate-edits.geojson").write_text(
            json.dumps({"type": "FeatureCollection", "features": features}, indent=2)
            + "\n",
            encoding="utf-8",
        )
        if destination.exists():
            raise FileExistsError(destination)
        packet.rename(destination)
    return len(features), sum(r["action"] == "field-visit" for r in all_rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("prepare")
    new.add_argument("tickets", type=Path)
    new.add_argument("folder", type=Path)
    end = sub.add_parser("finish")
    end.add_argument("folder", type=Path)
    end.add_argument("destination", type=Path)
    end.add_argument("--observations", type=Path)
    a = parser.parse_args()
    try:
        if a.command == "prepare":
            prepare(a.tickets, a.folder)
        else:
            count, field = finish(a.folder, a.destination, a.observations)
            print(f"{count} GIS candidate(s), {field} field visit(s)")
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"inventory job: {exc}\n")


if __name__ == "__main__":
    main()
