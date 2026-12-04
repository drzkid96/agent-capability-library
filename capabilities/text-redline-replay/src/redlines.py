"""Apply approved, handle-specific plain text edits to a new DXF after preflight."""

import argparse, csv, hashlib, os, sys, tempfile
from pathlib import Path
import ezdxf


def signature(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def native_edit_reason(entity, *texts):
    if entity.has_extension_dict and "ACAD_FIELD" in entity.get_extension_dict():
        return "linked field requires native editing"
    markers = ("%<", ">%", "%%", "\\", "{", "}", "\r", "\n")
    if any(marker in text for text in texts for marker in markers):
        return "formatted text, escape codes or field requires native editing"
    return ""


def apply(source, schedule, out):
    source, schedule, out = map(Path, (source, schedule, out))
    if out.exists() or out.suffix.lower() != ".dxf":
        raise ValueError("use a new DXF output filename")
    digest = signature(source)
    doc = ezdxf.readfile(source)
    layout_owners = {layout.block_record_handle for layout in doc.layouts}
    with schedule.open(encoding="utf-8-sig", newline="") as stream:
        items = list(csv.DictReader(stream))
    if not items:
        raise ValueError("empty edit list")
    seen = set()
    for r in items:
        key = r["handle"].strip().upper()
        if key in seen or r["source_sha256"] != digest:
            raise ValueError("duplicate handle or stale source revision")
        seen.add(key)
        entity = doc.entitydb.get(key)
        if entity is None or entity.dxftype() not in {"TEXT", "MTEXT"}:
            raise ValueError(f"{key}: expected TEXT or MTEXT")
        if entity.dxf.owner not in layout_owners:
            raise ValueError(
                f"{key}: block definition is outside exported layout scope"
            )
        layout = entity.get_layout()
        if not layout or layout.name != r["layout"] or entity.dxf.layer != r["layer"]:
            raise ValueError(f"{key}: scope mismatch")
        current = entity.dxf.text if entity.dxftype() == "TEXT" else entity.text
        if current != r["before"] or not r["after"]:
            raise ValueError(f"{key}: old text mismatch or empty replacement")
        reason = native_edit_reason(entity, current, r["after"])
        if reason:
            raise ValueError(f"{key}: {reason}")
    for r in items:
        obj = doc.entitydb[r["handle"].strip().upper()]
        if obj.dxftype() == "MTEXT":
            obj.text = r["after"]
        else:
            obj.dxf.text = r["after"]
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        draft = Path(tmp) / "draft.dxf"
        doc.saveas(draft)
        read = ezdxf.readfile(draft)
        for r in items:
            obj = read.entitydb[r["handle"].strip().upper()]
            value = obj.text if obj.dxftype() == "MTEXT" else obj.dxf.text
            if value != r["after"]:
                raise ValueError("readback mismatch")
        os.link(draft, out)
    return len(items)


def export(source):
    doc = ezdxf.readfile(source)
    digest = signature(source)
    for layout in doc.layouts:
        for e in layout.query("TEXT MTEXT"):
            before = e.text if e.dxftype() == "MTEXT" else e.dxf.text
            yield dict(
                source_sha256=digest,
                layout=layout.name,
                layer=e.dxf.layer,
                handle=e.dxf.handle,
                before=before,
                after="",
                edit_status=native_edit_reason(e, before) or "plain text",
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="mode", required=True)
    q = sub.add_parser("list")
    q.add_argument("source", type=Path)
    q = sub.add_parser("apply")
    q.add_argument("source", type=Path)
    q.add_argument("csv", type=Path)
    q.add_argument("output", type=Path)
    a = p.parse_args()
    if a.mode == "list":
        w = csv.DictWriter(
            sys.stdout,
            fieldnames=[
                "source_sha256",
                "layout",
                "layer",
                "handle",
                "before",
                "after",
                "edit_status",
            ],
        )
        w.writeheader()
        w.writerows(export(a.source))
    else:
        try:
            count = apply(a.source, a.csv, a.output)
            print(f"{count} verified {'edit' if count == 1 else 'edits'}")
        except (ValueError, OSError, KeyError) as exc:
            p.exit(1, str(exc) + "\n")
