"""Measure model-space line and bulged-polyline lengths by layer for a quantity check."""

import argparse, csv, math, sys
import ezdxf
from ezdxf.math import arc_angle_span_deg


def arc_length(chord, bulge):
    if not math.isfinite(bulge):
        raise ValueError("nonfinite bulge")
    if chord == 0 or abs(bulge) < 1e-9:
        return chord
    # Circle arc length from DXF's signed tan(sweep/4).
    return chord * abs(math.atan(bulge)) * (abs(bulge) + 1 / abs(bulge))


def measure(doc, layers):
    for e in doc.modelspace():
        layer = e.dxf.layer
        if layers and layer.casefold() not in layers:
            continue
        kind = e.dxftype()
        length = None
        warnings = []
        if kind == "LINE":
            length = e.dxf.start.distance(e.dxf.end)
        elif kind == "ARC":
            delta = arc_angle_span_deg(e.dxf.start_angle, e.dxf.end_angle)
            length = e.dxf.radius * math.radians(delta)
        elif kind == "LWPOLYLINE":
            pts = list(e.get_points("xyb"))
            parts = list(zip(pts, pts[1:]))
            if e.closed and pts:
                parts.append((pts[-1], pts[0]))
            length = 0.0
            for a, b in parts:
                chord = math.dist(a[:2], b[:2])
                if chord == 0:
                    warnings.append("coincident vertices")
                length += arc_length(chord, a[2])
        else:
            warnings.append("unmeasured entity")
        yield {
            "handle": e.dxf.handle,
            "layer": layer,
            "type": kind,
            "length": length,
            "review": "; ".join(sorted(set(warnings))),
            "drawing_unit_code": doc.units,
        }


def report(doc, layers, totals, stream):
    selected = {name.casefold() for name in layers}
    rows = list(measure(doc, selected))
    names = {layer.dxf.name.casefold(): layer.dxf.name for layer in doc.layers}
    for row in rows:
        names.setdefault(row["layer"].casefold(), row["layer"])
    missing = [name for name in layers if name.casefold() not in names]
    if missing:
        raise ValueError("unknown quantity layer(s): " + ", ".join(missing))
    if not totals:
        writer = csv.DictWriter(
            stream, fieldnames=["handle", "layer", "type", "length", "review", "drawing_unit_code"]
        )
        writer.writeheader()
        writer.writerows(rows)
        return
    groups = {name: [] for name in selected}
    for row in rows:
        groups[row["layer"].casefold()].append(row)
    writer = csv.writer(stream)
    writer.writerow([
        "layer", "drawing_unit_code", "measured_length", "measured_entities",
        "unmeasured_entities", "flagged_measured_entities",
    ])
    for name in sorted(groups):
        members = groups[name]
        measured = [row for row in members if row["length"] is not None]
        writer.writerow([
            names[name], doc.units, sum((row["length"] for row in measured), 0.0), len(measured),
            len(members) - len(measured), sum(bool(row["review"]) for row in measured),
        ])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot")
    p.add_argument("--layer", action="append", required=True)
    p.add_argument("--totals", action="store_true")
    a = p.parse_args()
    try:
        report(ezdxf.readfile(a.snapshot), a.layer, a.totals, sys.stdout)
    except (OSError, ValueError, ezdxf.DXFError) as exc:
        p.exit(1, f"quantity check: {exc}\n")
