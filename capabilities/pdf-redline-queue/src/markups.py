"""Export PDF review comments with sheet/page and crop-aware displayed position."""

import argparse, csv, sys
from pypdf import PdfReader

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


def issues(reader):
    labels = reader.page_labels
    for page_id, page in enumerate(reader.pages):
        refs = page.get("/Annots", [])
        if hasattr(refs, "get_object"):
            refs = refs.get_object()
        for n, ref in enumerate(refs, 1):
            ann = ref.get_object()
            typ = str(ann.get("/Subtype", ""))
            if typ not in TYPES:
                continue
            rect = ann.get("/Rect")
            x = y = ""
            if rect and len(rect) == 4:
                cx = (float(rect[0]) + float(rect[2])) / 2
                cy = (float(rect[1]) + float(rect[3])) / 2
                x, y = visible(cx, cy, page.cropbox, page.rotation % 360)
                x, y = (round(a * float(page.user_unit), 3) for a in (x, y))
            yield dict(
                page=page_id + 1,
                page_label=labels[page_id],
                review_id=f"p{page_id+1}-{n}",
                kind=typ[1:],
                comment=str(ann.get("/Contents", "") or ""),
                from_left_pt=x,
                from_top_pt=y,
                disposition="open",
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reviewed_pdf")
    a = p.parse_args()
    reader = PdfReader(a.reviewed_pdf)
    w = csv.DictWriter(
        sys.stdout,
        fieldnames=[
            "page",
            "page_label",
            "review_id",
            "kind",
            "comment",
            "from_left_pt",
            "from_top_pt",
            "disposition",
        ],
    )
    w.writeheader()
    w.writerows(issues(reader))
