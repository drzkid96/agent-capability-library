"""Report floating paper-space viewports by layout before plotting."""

import argparse, csv, math, sys
import ezdxf
from ezdxf.lldxf.const import STD_SCALES


def layout_plot_scale(settings):
    if settings.get_default("plot_layout_flags") & 16:
        preset = settings.get_default("standard_scale_type")
        if preset == 0:
            return "fit to paper", "check layout plot scale"
        if preset not in STD_SCALES:
            return f"standard preset {preset}", "check layout plot scale"
        numerator, denominator = STD_SCALES[preset]
        mode = "standard"
    else:
        numerator = settings.get_default("scale_numerator")
        denominator = settings.get_default("scale_denominator")
        mode = "custom"
    unit_scale = (
        0 < numerator < math.inf
        and 0 < denominator < math.inf
        and math.isclose(numerator, denominator)
    )
    return f"{mode} {numerator:g}:{denominator:g}", (
        "" if unit_scale else "check layout plot scale"
    )


def report(doc, expected=None):
    if expected is not None and (not math.isfinite(expected) or expected <= 0):
        raise ValueError("expected paper/model factor must be positive")
    for layout in doc.layouts:
        if layout.name.casefold() == "model":
            continue
        plot_scale, plot_issue = layout_plot_scale(layout.dxf_layout.dxf)
        floating = [v for v in layout.query("VIEWPORT") if v.dxf.get("id", 0) != 1]
        if not floating:
            issues = ["no floating viewport"]
            if plot_issue:
                issues.append(plot_issue)
            yield dict(
                layout=layout.name,
                count=0,
                issue="; ".join(issues),
                layout_plot_scale=plot_scale,
            )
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
            if plot_issue:
                issues.append(plot_issue)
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
            center = v.dxf.get_default("view_center_point")
            target = v.dxf.get_default("view_target_point")
            paper = v.dxf.center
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
                view_center_x=center.x,
                view_center_y=center.y,
                target_x=target.x,
                target_y=target.y,
                target_z=target.z,
                paper_center_x=paper.x,
                paper_center_y=paper.y,
                layout_plot_scale=plot_scale,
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
            "view_center_x",
            "view_center_y",
            "target_x",
            "target_y",
            "target_z",
            "paper_center_x",
            "paper_center_y",
            "layout_plot_scale",
        ],
    )
    w.writeheader()
    w.writerows(rows)
