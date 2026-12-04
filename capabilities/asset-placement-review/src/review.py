"""Build Maps and Street View links locally, or check an observation record."""

import argparse
from datetime import date
import json
import math
from pathlib import Path
import re
from urllib.parse import urlencode


def links(lat, lon, heading):
    if (
        not all(math.isfinite(v) for v in (lat, lon, heading))
        or abs(lat) > 90
        or abs(lon) > 180
    ):
        raise ValueError("invalid geographic coordinates or heading")
    position = f"{lat:.7f},{lon:.7f}"
    root = "https://www.google.com/maps/"
    return {
        "map": root + "search/?" + urlencode(dict(api=1, query=position)),
        "street_view": root
        + "@?"
        + urlencode(
            dict(api=1, map_action="pano", viewpoint=position, heading=heading % 360)
        ),
    }


def validate(row):
    states = {"visible", "occluded", "ambiguous", "no-coverage", "field-confirmed"}
    state = row.get("status")
    if state not in states:
        raise ValueError("unknown observation status")
    required = ["asset_id", "basis"]
    if state != "no-coverage":
        required.extend(["observed_feature", "side_or_approach"])
    for key in required:
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError("missing " + key)
    reviewed_on = date.fromisoformat(row["reviewed_on"])
    if reviewed_on > date.today():
        raise ValueError("review date is in the future")
    medium = row.get("method")
    if medium not in {"imagery", "site-visit"} or (
        state == "field-confirmed" and medium != "site-visit"
    ):
        raise ValueError("field confirmation requires a site visit")
    if state == "no-coverage" and medium != "imagery":
        raise ValueError("no-coverage requires an imagery review")
    if medium == "site-visit" and not str(row.get("field_evidence_id") or "").strip():
        raise ValueError("site visit requires a field_evidence_id")
    if medium == "imagery" and state != "no-coverage":
        period = row.get("image_month", "")
        if period != "unknown" and not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", period):
            raise ValueError("image_month must be YYYY-MM or unknown")
        if period != "unknown" and period > reviewed_on.isoformat()[:7]:
            raise ValueError("image month follows review date")
        if not str(row.get("view_reference") or "").strip():
            raise ValueError("record the viewed panorama or local evidence ID")
    return state


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    link = sub.add_parser("links")
    for key in ("latitude", "longitude", "heading"):
        link.add_argument(key, type=float)
    val = sub.add_parser("check")
    val.add_argument("record", type=Path)
    a = p.parse_args()
    try:
        result = (
            links(a.latitude, a.longitude, a.heading)
            if a.action == "links"
            else validate(json.loads(a.record.read_text()))
        )
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        p.exit(1, f"invalid input: {exc}\n")
