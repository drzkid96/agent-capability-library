"""Inspect the definition, base point and display inheritance of a reusable CAD symbol."""

import argparse, json, sys
import ezdxf
from ezdxf.tools.text import MTextContext, MTextParser, TokenType


def fixed_inline_color(entity):
    kind = entity.dxftype()
    if kind == "MTEXT":
        content = entity.text
    elif kind in {"ATTRIB", "ATTDEF"} and entity.has_embedded_mtext_entity:
        content = entity.virtual_mtext_entity().text
    else:
        return False
    if "\\C" not in content and "\\c" not in content:
        return False
    context = MTextContext()
    context.aci = 256  # Inherited color before an inline format changes it.
    return any(
        token.type in {TokenType.WORD, TokenType.STACK}
        and (token.ctx.rgb is not None or token.ctx.aci not in (0, 256))
        for token in MTextParser(content, context)
    )


def inspect(doc, root):
    findings = []
    visited = set()
    active = set()

    def record(name, handle, reason):
        findings.append({"block": name, "handle": handle, "reason": reason})

    def visit(name):
        key = name.casefold()
        if key in active:
            record(name, None, "cyclic block dependency")
            return
        if key in visited:
            return
        block = doc.blocks.get(name)
        if block is None:
            record(name, None, "missing child definition")
            return
        if block.block.dxf.flags & 12:
            record(name, None, "external reference needs its own file")
            return
        visited.add(key)
        active.add(key)
        members = []
        for member in block:
            members.append(member)
            if member.dxftype() == "INSERT":
                members.extend(member.attribs)
        for e in members:
            h = e.dxf.handle
            if e.dxf.layer != "0":
                record(name, h, "fixed internal layer: " + e.dxf.layer)
            if e.dxf.hasattr("true_color") or e.dxf.color not in (0, 256):
                record(name, h, "fixed entity color")
            if fixed_inline_color(e):
                record(name, h, "fixed inline text color")
            if e.dxf.linetype.upper() not in ("BYLAYER", "BYBLOCK"):
                record(name, h, "fixed entity linetype")
            if e.dxf.lineweight == -3:
                record(name, h, "uses drawing default lineweight")
            elif e.dxf.lineweight not in (-1, -2):
                record(name, h, "fixed entity lineweight")
            if e.dxftype() == "INSERT":
                visit(e.dxf.name)
        active.remove(key)

    b = doc.blocks.get(root)
    if b is None:
        raise ValueError("unknown block definition")
    visit(root)
    return {
        "definition": root,
        "base_point": list(b.block.dxf.base_point),
        "drawing_unit_code": doc.units,
        "block_unit_code": b.block_record.dxf.get("units", 0),
        "visited_definitions": len(visited),
        "findings": findings,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("drawing")
    p.add_argument("block")
    a = p.parse_args()
    try:
        result = inspect(ezdxf.readfile(a.drawing), a.block)
    except (OSError, ValueError, ezdxf.DXFError) as exc:
        p.exit(1, f"symbol check: {exc}\n")
    print(json.dumps(result, indent=2))
    sys.exit(2 if result["findings"] else 0)
