![Reconcile a block quantity schedule diagram](media/header.png)

# Reconcile a block quantity schedule

Group placed INSERTs by definition, layer and optional attribute, with handles for backcheck. Reconcile the CSV count against the schedule and inspect the contributing handles.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Check a plan quantity before issuing an estimate | One named model or paper layout plus an optional asset tag | Reconcile the CSV count against the schedule and inspect the contributing handles. |
| Separate existing and proposed symbols | A drawing using layers or a status attribute | Group the counted references by layer/tag before summing a bid item. |
| Investigate a count mismatch | A suspect array or anonymous dynamic name | Identify the reference and verify the effective name or array contents in native CAD. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/takeoff.py examples/takeoff.dxf --tag TYPE
```

Two model-space references yield five P1 units: one ordinary insertion and one 2 × 2 array.

Counts direct INSERT placements in one layout. MINSERT row/column multiplicity is explicit. Block-definition members, nested instances, xrefs and associative-array contents require separate handling. Anonymous definitions remain visible for review. For production dynamic-state filters, use the SDS block-state selection command.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bdqsel) · [Technical reference](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-2C2991B4-779F-4FEE-9E55-8B0D6B62DEF8.htm) · [License](LICENSE)
