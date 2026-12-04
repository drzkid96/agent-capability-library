---
name: ai-sketch-dxf
description: Use when a user has an AI-generated dimensioned sketch or wants a file-based handoff into CAD. Compile a bounded JSON sketch into a DXF with declared units, layers and traceable object IDs.
---

# Turn an AI sketch into editable CAD geometry

1. Obtain a dimensioned sketch or other measured XY source and agree on the origin, axes and working bounds. Create the JSON from `examples/sketch.json`. Use `ft` for international feet and `us-ft` for US survey feet. Record the coordinate frame and source with the job.
2. Model lines, circles and straight-segment polylines on named layers. Give each object a stable ID. Use the example command from the package directory.

```sh
python src/sketch.py examples/sketch.json concept.dxf
```

3. Check for the edge polyline, post circle and tie line on separate layers in metres. The command writes an editable DXF and prints the three source IDs as JSON.
4. Identify curves, blocks or unknown dimensions in the source before compiling. An unsupported field such as `bulges` fails the build. For a closed polygon ring the first coordinate may also appear at the end.
5. Give the drafter the source JSON, its coordinate-frame record and the new DXF. Open the overlay and compare a known dimension and control point against the source. To compare alternatives, use the same frame and stable IDs in both jobs.
