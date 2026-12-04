"""Report floating paper-space viewports by layout before plotting."""

import argparse, csv, math, sys
import ezdxf


def report(doc, expected=None):
    if expected is not None and (not math.isfinite(expected) or expected <= 0):
        raise ValueError("expected paper/model factor must be positive")
    for layout in doc.layouts:
        if layout.name.casefold() == "model":
            continue
        floating = [v for v in layout.query("VIEWPORT") if v.dxf.get("id", 0) != 1]
        if not floating:
            yield dict(layout=layout.name, count=0, issue="no floating viewport")
        for v in floating:
            model_height = v.dxf.get("view_height", 0)
            scale = v.dxf.height / model_height if model_height > 0 else None
            flags = v.dxf.get("flags", 0)
            locked = bool(flags & 16384)
            issues = []
            direction = v.dxf.get_default("view_direction_vector")
            if direction is not None and (
                abs(direction.x) > 1e-9 or abs(direction.y) > 1e-9 or direction.z <= 0
            ):
                issues.append("non-plan view: check projected length")
            plot = layout.dxf_layout.dxf
            if not math.isclose(
                plot.get_default("scale_numerator"),
                plot.get_default("scale_denominator"),
            ):
                issues.append("check layout plot scale")
            if not locked:
                issues.append("unlocked")
            if scale is None:
                issues.append("invalid view height")
            elif expected is not None and not math.isclose(
                scale, expected, rel_tol=1e-6
            ):
                issues.append("check scale")
            if flags & 131072 or v.dxf.get("status", 0) == 0:
                issues.append("off")
            if flags & 1:
                issues.append("perspective: verify plotted scale")
            yield dict(
                layout=layout.name,
                count=len(floating),
                handle=v.dxf.handle,
                viewport_id=v.dxf.get("id"),
                paper_per_model=scale,
                locked=locked,
                twist_degrees=v.dxf.get("view_twist_angle", 0),
                frozen_layers=" | ".join(v.frozen_layers),
                issue="; ".join(issues),
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("drawing")
    p.add_argument("--expected-factor", type=float)
    a = p.parse_args()
    rows = list(report(ezdxf.readfile(a.drawing), a.expected_factor))
    w = csv.DictWriter(
        sys.stdout,
        fieldnames=[
            "layout",
            "count",
            "handle",
            "viewport_id",
            "paper_per_model",
            "locked",
            "twist_degrees",
            "frozen_layers",
            "issue",
        ],
    )
    w.writeheader()
    w.writerows(rows)
