---
name: plan-curve-kernel
description: Construct an equal-radius planar reverse curve from two points and an entry heading. Use for signed bulges, UCS-to-WCS handling and tangent validation.
---

# Plan reverse-curve kernel

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Use WCS XY pairs, or supply two XYZ points at the same elevation. Pass heading in radians to solve() or degrees to the CLI. Record units and tolerance.
2. Run the 12-by-4 fixture. Verify the midpoint, opposite signed bulges and radius before generating another case.
3. Reject coincident, collinear, backward or unequal-elevation inputs. Keep the signed offsets. For a DXF handoff copy the three XY/bulge vertices and their separate elevation to one LWPOLYLINE.
4. For CAD, APPLOAD src/PLANARC.lsp in a clean drawing. Compare a rotated UCS result with the WCS kernel, including elevation, tangency and a negative-offset case.
5. Report the mathematical tests and native drawing checks separately.


### Example assignment

Lay out a smooth offset between parallel travel paths. Pick the transition endpoints and establish the entry tangent in the current plan UCS. Return the editable two-arc polyline to the concept drawing.
