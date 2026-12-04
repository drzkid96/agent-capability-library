"""Export PDF review comments with sheet/page and crop-aware displayed position."""

import argparse, csv, hashlib, sys
from html.parser import HTMLParser
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from pypdf.generic import NullObject

TYPES = {
    "/Text",
    "/FreeText",
    "/Highlight",
    "/Underline",
    "/StrikeOut",
    "/Squiggly",
    "/Ink",
    "/Square",
    "/Circle",
    "/Line",
    "/Polygon",
    "/PolyLine",
    "/Stamp",
    "/Caret",
}

COLUMNS = [
    "page", "page_label", "review_id", "kind", "comment",
    "from_left_pt", "from_top_pt", "disposition", "source_pdf", "source_sha256",
    "annotation_name", "reply_to", "source_state_model", "source_state",
]


class RichText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in {"p", "div", "br"}:
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)


def comment_text(ann):
    plain = ann.get("/Contents")
    if plain is not None:
        value = plain.get_object()
        text = str(value)
        if not isinstance(value, NullObject) and text.strip():
            return text
    if "/RC" not in ann:
        return ""
    rich = ann["/RC"]
    if hasattr(rich, "get_data"):
        rich = rich.get_data()
    if isinstance(rich, bytes):
        encoding = "utf-16" if rich.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
        rich = rich.decode(encoding, errors="replace")
    parser = RichText()
    parser.feed(str(rich))
    parser.close()
    return "".join(parser.parts).strip()


def export(reader, stream, source_name="", source_sha256=""):
    rows = list(issues(reader, source_name, source_sha256))
    writer = csv.DictWriter(stream, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)


def visible(x, y, box, rotation):
    u, v = x - float(box.left), y - float(box.bottom)
    w, h = float(box.width), float(box.height)
    if rotation == 0:
        return u, h - v
    if rotation == 90:
        return v, u
    if rotation == 180:
        return w - u, v
    if rotation == 270:
        return h - v, w - u
    raise ValueError("unsupported page rotation")


def issues(reader, source_name="", source_sha256=""):
    labels = reader.page_labels
    for page_id, page in enumerate(reader.pages):
        refs = page.get("/Annots", [])
        if hasattr(refs, "get_object"):
            refs = refs.get_object()
        ids = {
            (ref.idnum, ref.generation): f"p{page_id+1}-{n}"
            for n, ref in enumerate(refs, 1) if hasattr(ref, "idnum")
        }
        for n, ref in enumerate(refs, 1):
            ann = ref.get_object()
            typ = str(ann["/Subtype"]) if "/Subtype" in ann else ""
            if typ not in TYPES:
                continue
            rect = ann["/Rect"] if "/Rect" in ann else None
            x = y = ""
            if rect and len(rect) == 4:
                left, bottom, right, top = (float(value.get_object()) for value in rect)
                cx = (left + right) / 2
                cy = (bottom + top) / 2
                x, y = visible(cx, cy, page.cropbox, page.rotation % 360)
                x, y = (round(a * float(page.user_unit), 3) for a in (x, y))
            parent = ann.get("/IRT")
            parent_id = ids.get((parent.idnum, parent.generation), "") if hasattr(parent, "idnum") else ""
            yield dict(
                page=page_id + 1,
                page_label=labels[page_id],
                review_id=f"p{page_id+1}-{n}",
                kind=typ[1:],
                comment=comment_text(ann),
                from_left_pt=x,
                from_top_pt=y,
                disposition="open",
                source_pdf=source_name,
                source_sha256=source_sha256,
                annotation_name=str(ann["/NM"]) if "/NM" in ann else "",
                reply_to=parent_id,
                source_state_model=str(ann["/StateModel"]).lstrip("/") if "/StateModel" in ann else "",
                source_state=str(ann["/State"]).lstrip("/") if "/State" in ann else "",
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reviewed_pdf", type=Path)
    a = p.parse_args()
    try:
        with a.reviewed_pdf.open("rb") as source:
            digest = hashlib.sha256()
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
            source.seek(0)
            export(PdfReader(source), sys.stdout, a.reviewed_pdf.name, digest.hexdigest())
    except (OSError, PdfReadError, ValueError) as exc:
        p.exit(1, f"review queue: {exc}\n")
