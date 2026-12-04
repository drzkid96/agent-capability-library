![Plan reverse-curve kernel technical header](media/header.png)

# Plan reverse-curve kernel

### Where it fits in a real job

| Trigger | Input, action and handoff |
| --- | --- |
| Lay out a smooth offset between parallel travel paths | Pick the transition endpoints and establish the entry tangent in the current plan UCS. Return the editable two-arc polyline to the concept drawing. |
| Update a skewed plan after a redline changes the offset | Run the same two picks under the rotated UCS. Confirm opposite bulges and equal radii before replacing old concept linework. |
| Backcheck a curve delivered as short straight segments | Compare the required radius and midpoint with the kernel. Give the reviewer the geometry result and a handle to the replacement polyline. |


Two picks and an entry direction define a symmetric pair of circular arcs. The native command writes the pair as **one LWPOLYLINE**. It avoids a PEDIT conversion dialog and a separate join operation.

```sh
python src/curve.py 0 0 12 4 --heading-degrees 0
```

Expected midpoint **(6, 2)** and radius **10**. The first bulge is **+0.162278** and the second is **−0.162278**. Python returns three ordered `[x, y, bulge]` vertices and one WCS `elevation` for DXF group 38. Two XY points use elevation zero. Two XYZ points must agree in elevation within the tolerance, which defaults to 1e−9 drawing units. For a right-hand offset at elevation 5, run `python src/curve.py 0 0 5 12 -4 5 --heading-degrees 0`. The `solve` API takes radians. The CLI takes degrees and accepts `--tolerance`.

In CAD, APPLOAD [PLANARC.lsp](src/PLANARC.lsp) and type **PLANARC**. The current horizontal UCS X direction sets the starting tangent. The endpoint must lie forward, with a nonzero perpendicular offset and equal WCS elevation. PLANARC creates the editable entity in the drawing. To write a DXF from the Python result, pass `vertices` to `add_lwpolyline(..., format="xyb", dxfattribs={"elevation": result["elevation"]})` in ezdxf.

For forward run *u* and signed left offset *v*, the common radius is *(u² + v²) / (4 |v|)*. The first arc sweeps *2 atan2(v,u)*. DXF stores the tangent of one quarter of that sweep in the starting vertex’s bulge. The second arc negates it. The common point is the midpoint of the endpoint chord. The implementation converts the picked points and axis into WCS before constructing a horizontal polyline at the starting elevation.

In a blank drawing, set a rotated horizontal UCS with [CPLAN](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cplan), try offsets on both sides, and return with [CWORLD](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cworld). Inspect the three vertices and their 42 codes. The Python kernel is unit-agnostic and has no external dependencies.

The EASYCREATE command RCURVE also starts from two picks and the UCS X direction. Its source constructs two ARC entities with center Z set to zero, invokes PEDIT Join, and checks whether one LWPOLYLINE remains. Inspect its join message and resulting entities when testing the catalog command in desktop AutoCAD. The independent PLANARC routine here writes one bulged LWPOLYLINE directly at the picked elevation. [RCURVE command source](https://streetdesignstudio.github.io/downloads/autolisp/commands/RCURVE.lsp)

![Plan reverse-curve kernel illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/plan-curve-kernel/)
