# Sketch to editable DXF

<a href="../../capabilities/ai-sketch-dxf/media/header.png"><img src="../../capabilities/ai-sketch-dxf/media/header.png" width="100%" alt="Sketch to editable DXF — Concept drafting"></a>

LINE, CIRCLE and LWPOLYLINE preserve three input IDs.

<a href="../../capabilities/ai-sketch-dxf/media/walkthrough.gif"><img src="../../capabilities/ai-sketch-dxf/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Sketch to editable DXF showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/ai-sketch-dxf/media/walkthrough.gif) · [Open static banner](../../capabilities/ai-sketch-dxf/media/header.png) · [Open source](../../capabilities/ai-sketch-dxf/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/sketch.py examples/sketch.json concept.dxf
```

```text
{
  "objects": 3,
  "unit": "m",
  "source_ids": [
    "EDGE-1",
    "POST-1",
    "TIE-1"
  ]
}
```

Exit status 0.
