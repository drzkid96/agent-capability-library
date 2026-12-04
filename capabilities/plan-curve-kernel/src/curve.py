"""Symmetric planar reverse curve, returned as three DXF (x, y, bulge) vertices."""
import argparse
import json
import math


def solve(start, end, heading, tol=1e-9):
    """Heading in WCS radians. Points and tolerance share drawing units."""
    if not all(math.isfinite(v) for v in (*start, *end, heading, tol)) or tol <= 0:
        raise ValueError("finite inputs and a positive tolerance required")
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
    radius = math.hypot(along,left) * (math.hypot(along,left)/(4*abs(left)))
    return {"radius":radius, "arc_sweep_radians":2*half_sweep,
            "vertices":[[*start,bulge],[*midpoint,-bulge],[*end,0.0]]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("coordinates", nargs=4, type=float, metavar="XY")
    p.add_argument("--heading-degrees", type=float, default=0)
    a=p.parse_args()
    try:
        print(json.dumps(solve(a.coordinates[:2], a.coordinates[2:], math.radians(a.heading_degrees)), indent=2, allow_nan=False))
    except ValueError as exc:
        p.error(str(exc))
