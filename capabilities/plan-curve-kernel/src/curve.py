"""Symmetric planar reverse curve, returned as three DXF (x, y, bulge) vertices."""
import argparse
import json
import math
from numbers import Real


def solve(start, end, heading, tol=1e-9):
    """Solve in WCS. Supply two XY points or two XYZ points at one elevation."""
    if len(start) not in (2, 3) or len(end) != len(start):
        raise ValueError("use two XY points or two XYZ points")
    if not all(isinstance(v, Real) and not isinstance(v, bool) and math.isfinite(v)
               for v in (*start, *end, heading, tol)) or tol <= 0:
        raise ValueError("finite inputs and a positive tolerance required")
    elevation = start[2] if len(start) == 3 else 0.0
    if len(end) == 3 and abs(end[2] - elevation) > tol:
        raise ValueError("endpoints must have equal WCS elevations within tolerance")
    dx, dy = end[0]-start[0], end[1]-start[1]
    along = dx*math.cos(heading) + dy*math.sin(heading)
    left = -dx*math.sin(heading) + dy*math.cos(heading)
    if along <= tol:
        raise ValueError("end must lie forward of the starting tangent")
    if abs(left) <= tol:
        raise ValueError("offset is zero within tolerance; use a straight segment")
    # Each half-chord is inclined by half its arc sweep to the end tangents.
    half_sweep = math.atan2(left, along)
    bulge = math.tan(half_sweep / 2)
    midpoint = [start[0] + dx/2, start[1] + dy/2]
    chord = math.hypot(along,left)
    radius = (chord / 4) * (chord / abs(left))
    if not math.isfinite(radius):
        raise ValueError("curve radius exceeds the finite drawing range")
    return {"radius":radius, "elevation":elevation, "arc_sweep_radians":2*half_sweep,
            "vertices":[[start[0],start[1],bulge],[*midpoint,-bulge],[end[0],end[1],0.0]]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("coordinates", nargs="+", type=float, metavar="N",
                   help="x1 y1 x2 y2 or x1 y1 z1 x2 y2 z2")
    p.add_argument("--heading-degrees", type=float, default=0)
    p.add_argument("--tolerance", type=float, default=1e-9, help="drawing units")
    a=p.parse_args()
    if len(a.coordinates) not in (4, 6):
        p.error("supply four XY or six XYZ coordinates")
    dim = len(a.coordinates) // 2
    try:
        result = solve(a.coordinates[:dim], a.coordinates[dim:], math.radians(a.heading_degrees), a.tolerance)
        print(json.dumps(result, indent=2, allow_nan=False))
    except ValueError as exc:
        p.error(str(exc))
