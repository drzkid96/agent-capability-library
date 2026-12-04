"""Validate a small JSON geometry proposal and write a new editable DXF."""

import argparse, json, math, os, re, tempfile
from pathlib import Path
import ezdxf

UNITS = {"mm": 4, "m": 6, "ft": 2, "in": 1, "us-ft": 21}
FIELDS = {
    "line": {"points"},
    "polyline": {"points", "closed"},
    "circle": {"center", "radius"},
}


def xy(value):
    if (
        not isinstance(value, list)
        or len(value) != 2
        or not all(type(v) in (int, float) and math.isfinite(v) for v in value)
    ):
        raise ValueError("point must contain two finite XY numbers")
    return tuple(value)


def compile_job(job, out):
    extra = set(job) - {"unit", "bounds", "objects", "metadata"}
    if extra:
        raise ValueError("unsupported sketch field(s): " + ", ".join(sorted(extra)))
    unit = job["unit"]
    bounds = job["bounds"]
    if unit not in UNITS or len(bounds) != 2:
        raise ValueError("declare unit and bounding rectangle")
    low, high = map(xy, bounds)
    if any(a >= b for a, b in zip(low, high)):
        raise ValueError("invalid job bounds")

    def inside(pt):
        return all(a <= p <= b for a, p, b in zip(low, pt, high))

    rows = job["objects"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= 5000:
        raise ValueError("provide 1 to 5000 objects")
    doc = ezdxf.new("R2018" if unit == "us-ft" else "R2010")
    doc.units = UNITS[unit]
    doc.header["$MEASUREMENT"] = 0 if unit in {"in", "ft", "us-ft"} else 1
    doc.appids.new("SKETCH_ID")
    doc.header["$DIMSTYLE"] = "Standard"
    ids = set()
    for r in rows:
        ident = r["id"]
        layer = r["layer"]
        kind = r["type"]
        if kind not in FIELDS:
            raise ValueError(f"{ident}: unsupported primitive {kind}")
        extra = set(r) - {"type", "layer", "id", "metadata"} - FIELDS[kind]
        if extra:
            raise ValueError(f"{ident}: unsupported {kind} field(s): " + ", ".join(sorted(extra)))
        if (
            not all(
                isinstance(s, str) and re.fullmatch("[A-Za-z0-9_-]{1,63}", s)
                for s in (ident, layer)
            )
            or ident in ids
        ):
            raise ValueError("use unique object IDs and simple layer names")
        ids.add(ident)
        if layer not in doc.layers:
            doc.layers.new(layer)
        attrs = {"layer": layer}
        m = doc.modelspace()
        if kind == "line":
            a, b = map(xy, r["points"])
            if a == b or not (inside(a) and inside(b)):
                raise ValueError(f"{ident}: invalid line")
            e = m.add_line(a, b, dxfattribs=attrs)
        elif kind == "polyline":
            pts = [xy(p) for p in r["points"]]
            closed = r.get("closed", False)
            if closed and len(pts) > 1 and pts[0] == pts[-1]:
                pts.pop()
            if (
                type(closed) != bool
                or len(pts) < (3 if closed else 2)
                or (closed and len(set(pts)) < 3)
                or any(a == b for a, b in zip(pts, pts[1:]))
                or not all(map(inside, pts))
            ):
                raise ValueError(f"{ident}: invalid polyline")
            e = m.add_lwpolyline(pts, close=closed, dxfattribs=attrs)
        elif kind == "circle":
            center = xy(r["center"])
            radius = r["radius"]
            if (
                type(radius) not in (int, float)
                or not math.isfinite(radius)
                or radius <= 0
                or not all(
                    inside([center[0] + s * radius, center[1] + s * radius])
                    for s in (-1, 1)
                )
            ):
                raise ValueError(f"{ident}: invalid circle extent")
            e = m.add_circle(center, radius, dxfattribs=attrs)
        e.set_xdata("SKETCH_ID", [(1000, ident)])
    out = Path(out)
    if out.exists() or out.suffix.lower() != ".dxf":
        raise ValueError("use a new DXF output filename")
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        draft = Path(tmp) / "draft.dxf"
        doc.saveas(draft)
        checked = ezdxf.readfile(draft)
        if checked.units != UNITS[unit] or [
            e.get_xdata("SKETCH_ID")[0].value for e in checked.modelspace()
        ] != [r["id"] for r in rows]:
            raise ValueError("output identity or units differ")
        os.link(draft, out)
    return {"objects": len(rows), "unit": unit, "source_ids": [r["id"] for r in rows]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("job", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    try:
        print(
            json.dumps(compile_job(json.loads(a.job.read_text()), a.output), indent=2)
        )
    except (OSError, ValueError, KeyError, TypeError) as exc:
        p.exit(1, str(exc) + "\n")
