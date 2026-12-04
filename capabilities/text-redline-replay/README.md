![An approved edit targets one drawing note](media/header.png)

# Apply an approved redline to one exact DXF note

`CHECK DIMENSION` appears in model space and on a sheet. The reviewer approved a change to the sheet copy. Export the text handles, keep the approved rows, and save a new DXF with each changed string checked after reopening.

### Run the example

From this package directory, use Python 3.10+ and choose a new output filename.

```sh
python -m pip install -r requirements.txt
python src/redlines.py list examples/notes.dxf
python src/redlines.py apply examples/notes.dxf examples/approved.csv revised.dxf
python src/redlines.py list revised.dxf
```

The command reports `1 verified edit`. Handle `30` on `Layout1` now reads `VERIFY CLEARANCE`. Model-space handle `2F` still reads `CHECK DIMENSION`.

### Prepare a reviewer’s CSV

1. Export `list` for the exact DXF revision. The inventory covers standalone TEXT and MTEXT directly in model space and paper layouts. Inspect `edit_status` for linked fields, formatting and escape codes. Title-block attributes (ATTRIB), text inside block definitions, and dimensions are outside this inventory.
2. Keep only approved plain-text rows. Leave the SHA-256, handle, layout, layer and `before` values intact. Import handles as text in a spreadsheet. Enter the complete replacement in `after`. A blank replacement rejects the schedule.
3. Run `apply` with a new output path. A stale revision, duplicate handle, scope mismatch or unsupported edit rejects the whole schedule before delivery. An older six-column approval CSV still works.
4. Open the revised drawing or PDF to check fit, wrapping, clearances and sheet placement. The verification message confirms the saved strings by handle. Use an interchange DXF suitable for an ezdxf rewrite and a destination folder that supports hard links.

For an interactive find/replace across all open drawings, the separate PSFR command searches paper-space TEXT and MTEXT, applies literal or wildcard replacement and rescans for remaining matches in Windows AutoCAD. [PSFR command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psfr)

![Worked text-redline example](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Python source](src/redlines.py) · [Validation](VALIDATION.md) · [DXF text reference](https://help.autodesk.com/cloudhelp/2023/ENU/AutoCAD-DXF/files/GUID-62E5383D-8A14-47B4-BFC4-35824CAE8363.htm) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/text-redline-replay/)
