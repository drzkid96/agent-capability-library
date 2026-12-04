![Turn an AI sketch into editable CAD geometry diagram](media/header.png)

# Turn an AI sketch into editable CAD geometry

Compile a bounded JSON sketch into a DXF with declared units, layers and traceable object IDs. Open the DXF as an overlay and check dimensions before merging it.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Convert a dimensioned meeting sketch into review linework | Agent-authored JSON with measured XY points, units and working bounds | Open the DXF as an overlay and check dimensions before merging it. |
| Compare two concept alternatives | Two reviewed JSON specs using the same coordinate frame | Compile each to a new drawing and compare by layer and stable object ID. |
| Exchange geometry with an AI that has no CAD connection | A validated JSON spec instead of a command transcript | Return editable primitives and an ID list that identifies exactly what the agent created. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory, giving the DXF a new filename. The command prints a JSON list of source IDs, object count and unit.

```sh
python src/sketch.py examples/sketch.json concept.dxf
```

One edge polyline, one post circle and one tie line are written on separate layers, in metres. The output reports all three source IDs.

Start from measured XY coordinates in one frame. Set `unit` to `mm`, `m`, `in`, `ft` for international feet or `us-ft` for US survey feet. The last writes an R2018 DXF with insertion-unit code 21. The other units use R2010. The numbers are written as supplied. For a State Plane overlay, supply coordinates already projected in the intended CRS and unit, and pass that CRS information with the DXF.

Each object needs a unique `id`, a `layer` and a `type`. A line uses two `points`, a circle uses `center` and `radius`, and a straight-segment polyline uses `points` and optional `closed`. A repeated closing point is accepted on a closed ring. An unsupported field such as `bulges` stops the job before output. Project or source notes may be kept in a `metadata` field of the JSON and travel with the input. The DXF carries the ID as `SKETCH_ID` extended entity data.

Readback verifies insertion units and IDs. Check a measured dimension and a known position in the receiving drawing before merging the overlay. In AutoCAD, ENTDUMP prints stored DXF data and supported geometry properties for a picked entity. [ENTDUMP command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-entdump)

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [DXF unit reference](https://ezdxf.readthedocs.io/en/stable/concepts/units.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/ai-sketch-dxf/)
