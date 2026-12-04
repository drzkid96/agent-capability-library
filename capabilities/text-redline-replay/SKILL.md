---
name: text-redline-replay
description: Inventory top-level DXF TEXT and MTEXT, apply approved whole-string edits by drawing revision and handle, and verify saved replacements.
---

# Replay approved sheet-text redlines

1. Obtain the exact input DXF and the approved replacements for identifiable notes. Use an interchange snapshot that can be rewritten with ezdxf.
2. From this package directory, run the fixture with an unused output filename.

```sh
python -m pip install -r requirements.txt
python src/redlines.py list examples/notes.dxf
python src/redlines.py apply examples/notes.dxf examples/approved.csv revised.dxf
python src/redlines.py list revised.dxf
```

3. Expect `1 verified edit`. `Layout1` handle `30` changes to `VERIFY CLEARANCE`. `Model` handle `2F` keeps `CHECK DIMENSION`.
4. For project work, redirect `list` to a CSV. Import the handle as text. Keep only approved rows marked `plain text` and fill `after` with complete nonempty replacement strings. Preserve the revision hash, layout, layer, handle and exact old text. Re-export and reconcile approvals whenever the source revision changes.
5. Run `apply` with the source, approved CSV and a new DXF filename. One unsupported or stale row rejects the batch. Fields, escaped text and formatted MTEXT require a native edit. Direct layout TEXT and MTEXT are the only inventoried objects. Check a title-block attribute or block-definition note separately.
6. Return the approved handles, saved DXF and readback count. Check note fit on the plotted sheet. For an interactive multi-drawing operation, PSFR finds and replaces paper-space text across open drawings in Windows AutoCAD. [PSFR command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psfr) · [CSV workflow](README.md)
