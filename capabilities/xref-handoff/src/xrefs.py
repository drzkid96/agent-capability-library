"""Inspect external drawing references against the files actually being handed over."""

import argparse, csv, sys
from pathlib import Path, PureWindowsPath
import ezdxf


def inspect(source, root):
    root = Path(root).resolve()
    source = Path(source).resolve()
    if not source.is_relative_to(root):
        raise ValueError("place the DXF snapshot inside the handoff root")
    files = [
        p for p in root.rglob("*") if p.is_file() and p.resolve().is_relative_to(root)
    ]
    names = {}
    for p in files:
        names.setdefault(p.name.casefold(), []).append(p)
    lookup = {}
    for p in files:
        lookup.setdefault(p.relative_to(root).as_posix().casefold(), []).append(p)
    doc = ezdxf.readfile(source)
    for block in doc.blocks:
        obj = block.block
        if not (obj.dxf.flags & 12):
            continue
        raw = obj.dxf.get("xref_path", "")
        path = PureWindowsPath(raw)
        candidates = names.get(path.name.casefold(), []) if raw else []
        exact = []
        if raw and not path.anchor:
            normalized = (source.parent / Path(*path.parts)).resolve()
            if normalized.is_relative_to(root):
                exact = lookup.get(
                    normalized.relative_to(root).as_posix().casefold(), []
                )
        if len(exact) > 1:
            status = "ambiguous"
        elif len(exact) == 1:
            status = "relative-match"
        elif not candidates:
            status = "missing"
        elif len(candidates) > 1:
            status = "ambiguous"
        else:
            status = "repath-candidate"
        yield {
            "block": block.name,
            "mode": "overlay" if obj.dxf.flags & 8 else "attachment",
            "stored_path": raw,
            "status": status,
            "package_candidates": " | ".join(
                sorted(p.relative_to(root).as_posix() for p in candidates)
            ),
        }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot", type=Path)
    p.add_argument("package_root", type=Path)
    a = p.parse_args()
    rows = list(inspect(a.snapshot, a.package_root))
    w = csv.DictWriter(
        sys.stdout,
        fieldnames=["block", "mode", "stored_path", "status", "package_candidates"],
    )
    w.writeheader()
    w.writerows(rows)
    sys.exit(2 if any(r["status"] != "relative-match" for r in rows) else 0)
