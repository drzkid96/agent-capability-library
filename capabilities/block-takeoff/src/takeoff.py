"""Count placed components in one layout and retain traceable reference handles."""

import argparse, csv, sys
from collections import defaultdict
import ezdxf


def schedule(doc, layout_name="Model", tag=None):
    groups = defaultdict(lambda: [0, []])
    nested = {}
    for ref in doc.layouts.get(layout_name).query("INSERT"):
        name = ref.dxf.name
        definition = doc.blocks.get(name)
        if definition is not None and definition.block.dxf.flags & 12:
            continue
        note = "placed reference"
        if definition is None:
            note = "missing definition"
        elif name.startswith("*"):
            note = "anonymous reference: resolve native effective name"
        if definition is not None:
            name = definition.name
            if name not in nested:
                nested[name] = any(
                    entity.dxftype() == "INSERT" for entity in definition
                )
            if nested[name]:
                note += "; nested INSERTs excluded"
        value = ""
        if tag:
            candidates = [
                a for a in ref.attribs if a.dxf.tag.casefold() == tag.casefold()
            ]
            if not candidates and definition is not None:
                candidates = [
                    a
                    for a in definition.attdefs()
                    if a.is_const and a.dxf.tag.casefold() == tag.casefold()
                ]
            values = sorted({a.dxf.text for a in candidates})
            if len(values) > 1:
                note += "; conflicting tag values: " + " | ".join(
                    repr(v) for v in values
                )
            elif values and values[0]:
                value = values[0]
            else:
                note += "; missing tag"
        rows = max(1, ref.dxf.get("row_count", 1))
        cols = max(1, ref.dxf.get("column_count", 1))
        count = rows * cols
        if (rows > 1 and ref.dxf.get("row_spacing", 0) == 0) or (
            cols > 1 and ref.dxf.get("column_spacing", 0) == 0
        ):
            note += "; zero-spacing array: inspect overlapping instances"
        layer = (
            doc.layers.get(ref.dxf.layer).dxf.name
            if ref.dxf.layer in doc.layers
            else ref.dxf.layer
        )
        item = groups[(name, layer, value, note)]
        item[0] += count
        item[1].append(ref.dxf.handle)
    for (name, layer, value, note), (qty, handles) in sorted(groups.items()):
        yield dict(
            layout=layout_name,
            block=name,
            layer=layer,
            attribute=value,
            count=qty,
            handles=" ".join(handles),
            review=note,
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot")
    p.add_argument("--layout", default="Model")
    p.add_argument("--tag")
    a = p.parse_args()
    writer = csv.DictWriter(
        sys.stdout,
        fieldnames=[
            "layout",
            "block",
            "layer",
            "attribute",
            "count",
            "handles",
            "review",
        ],
    )
    writer.writeheader()
    writer.writerows(schedule(ezdxf.readfile(a.snapshot), a.layout, a.tag))
