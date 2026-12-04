![Turn an AI sketch into editable CAD geometry diagram](media/header.png)

# Turn an AI sketch into editable CAD geometry

Compile a bounded JSON sketch into a DXF with declared units, layers and traceable object IDs. Open the DXF as an overlay and check dimensions before merging it.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Convert a dimensioned meeting sketch into review linework | Agent-authored JSON with measured XY points, units and working bounds | Open the DXF as an overlay and check dimensions before merging it. |
| Compare two concept alternatives | Two reviewed JSON specs using the same coordinate frame | Compile each to a new drawing and compare by layer and stable object ID. |
| Exchange geometry with an AI that has no CAD connection | A validated JSON spec instead of a command transcript | Return editable primitives and an ID list that identifies exactly what the agent created. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/sketch.py examples/sketch.json concept.dxf
```

One edge polyline, one post circle and one tie line are written on separate layers, in metres. The output reports all three source IDs.

Accepts straight LINEs, circles and straight-segment LWPOLYLINEs. Rejects unknown primitive types, duplicate IDs, invalid coordinates and geometry extending beyond the supplied rectangle. Readback checks units and identifiers. Geometry that needs surveyed control, arcs, templates, dynamic blocks or construction-level judgment needs the corresponding specialist workflow.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-entdump) · [Technical reference](https://ezdxf.readthedocs.io/en/stable/concepts/units.html) · [License](LICENSE)
