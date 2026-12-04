---
name: plan-curve-kernel
description: Construct an equal-radius planar reverse curve from two points and an entry heading. Use for signed bulges, UCS-to-WCS handling and tangent validation.
---

# Plan reverse-curve kernel

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Put both endpoints in one XY frame and express the entry heading in radians for solve(), or degrees for its CLI. Record units and a positive tolerance.
2. Run the 12-by-4 fixture. Verify the midpoint, opposite signed bulges and radius before generating another case.
3. Reject coincident, collinear, backward or nonplanar requests for this model. Feed the signed offsets through without taking their absolute value.
4. For CAD, APPLOAD src/PLANARC.lsp in a clean drawing. Compare a rotated UCS result with the WCS kernel, including elevation, tangency and a negative-offset case.
5. Report the mathematical tests and native drawing checks separately.


### Example assignment

Lay out a smooth offset between parallel travel paths. Pick the transition endpoints and establish the entry tangent in the current plan UCS. Return the editable two-arc polyline to the concept drawing.
