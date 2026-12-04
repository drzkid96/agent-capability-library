![Apply approved sheet-text redlines diagram](media/header.png)

# Apply approved sheet-text redlines

Replay a reviewed edit list against specific DXF text handles and verify each saved replacement. Apply just the requested paper-space redline.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| The same wording appears on a sheet and in model space | Exported inventory with the approved layout and handle | Apply just the requested paper-space redline. |
| A reviewer returns a spreadsheet of label corrections | Exact source snapshot plus edited before/after rows | Write a revised DXF and confirm each object after reopening it. |
| A new drawing revision arrives mid-backcheck | Original approved CSV and newer source file | Reject the old list before making any change. Export again from the current drawing. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/redlines.py list examples/notes.dxf
python src/redlines.py apply examples/notes.dxf examples/approved.csv revised.dxf
```

One paper-space note changes to VERIFY CLEARANCE. Identical text in model space retains its original value.

Pins the source SHA-256, entity handle, owning layout, layer and exact old string. Remove rows that have no approved change. Native fields, MTEXT formatting codes and legacy escaped symbols require a native text edit. Keep the source drawing. Use this workflow on interchange snapshots suitable for an ezdxf rewrite; complex native DWGs need an equivalent native edit and save/reopen acceptance.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psfr) · [Technical reference](https://help.autodesk.com/cloudhelp/2023/ENU/AutoCAD-DXF/files/GUID-62E5383D-8A14-47B4-BFC4-35824CAE8363.htm) · [License](LICENSE)
