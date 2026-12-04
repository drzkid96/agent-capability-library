"""Measure model-space line and bulged-polyline lengths by layer for a quantity check."""

import argparse, csv, math, sys
from collections import defaultdict
import ezdxf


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
            delta = (e.dxf.end_angle - e.dxf.start_angle) % 360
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
        }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot")
    p.add_argument("--layer", action="append", required=True)
    p.add_argument("--totals", action="store_true")
    a = p.parse_args()
    doc = ezdxf.readfile(a.snapshot)
    rows = list(measure(doc, {v.casefold() for v in a.layer}))
    if a.totals:
        groups = defaultdict(list)
        for r in rows:
            groups[r["layer"]].append(r)
        w = csv.writer(sys.stdout)
        w.writerow(
            [
                "layer",
                "drawing_unit_code",
                "measured_length",
                "measured_entities",
                "unmeasured_entities",
            ]
        )
        for layer, rs in sorted(groups.items()):
            lengths = [r["length"] for r in rs if r["length"] is not None]
            w.writerow(
                [layer, doc.units, sum(lengths), len(lengths), len(rs) - len(lengths)]
            )
    else:
        w = csv.DictWriter(
            sys.stdout, fieldnames=["handle", "layer", "type", "length", "review"]
        )
        w.writeheader()
        w.writerows(rows)
