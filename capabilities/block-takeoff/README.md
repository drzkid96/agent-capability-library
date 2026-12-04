![One ordinary post insertion and one four-post rectangular array](media/header.png)

# Reconcile a block quantity schedule

Two INSERT handles can represent five posts. Count the direct placements in a named model or paper layout, group them by block, insertion layer and optional attribute, and give the checker the handles behind each quantity.

### Run the example

From this package directory, use Python 3.10+ and install the pinned dependency.

```sh
python -m pip install -r requirements.txt
python src/takeoff.py examples/takeoff.dxf --tag TYPE
python src/takeoff.py examples/takeoff.dxf --layout Layout1 --tag TYPE
```

| Layout | Block | TYPE | Quantity | Handles |
| --- | --- | --- | ---: | --- |
| Model | POST | P1 | 5 | `33` and `36` |

Handle `33` is one placement. Handle `36` is one MINSERT with 2 rows × 2 columns. The second command returns a header only because `Layout1` contains no direct INSERTs.

### Read the quantities

- **Scope.** The default is `Model`. Run each desired layout separately. A paper-space legend can add an example symbol, and assemblies can contain additional block instances. The report counts the outer assembly and flags nested INSERTs. It skips xrefs.
- **Tag and layer.** `--tag TYPE` looks for a case-insensitive attribute tag on each reference, then a constant attribute definition if no attached tag exists. A missing value or conflicting values leave the attribute column blank and the handle in a review row. Separate those units before assigning a bid item. Layers are the insertion layers, including off or frozen ones.
- **Arrays and dynamic blocks.** A rectangular MINSERT contributes rows × columns even when the spacing is zero. Inspect flagged overlapping placements. Resolve anonymous definitions, associative arrays and dynamic visibility states in native CAD.

In Windows AutoCAD, the separate BDQSEL command selects references by effective block name and dynamic visibility state. That can isolate one configuration for a native backcheck. [BDQSEL command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bdqsel)

![Worked quantity example](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Python source](src/takeoff.py) · [Validation](VALIDATION.md) · [DXF INSERT reference](https://help.autodesk.com/cloudhelp/2025/ENU/AutoCAD-Core/files/GUID-2C2991B4-779F-4FEE-9E55-8B0D6B62DEF8.htm) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/block-takeoff/)
