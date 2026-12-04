# Measure bulged linework

<a href="../../capabilities/polyline-quantity-check/media/header.png"><img src="../../capabilities/polyline-quantity-check/media/header.png" width="100%" alt="Measure bulged linework — Quantities"></a>

Include closing segments and arc lengths. Unsupported entities stay visible in the quantity review.

<a href="../../capabilities/polyline-quantity-check/media/walkthrough.gif"><img src="../../capabilities/polyline-quantity-check/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Measure bulged linework showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/polyline-quantity-check/media/walkthrough.gif) · [Open static banner](../../capabilities/polyline-quantity-check/media/header.png) · [Open source](../../capabilities/polyline-quantity-check/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/lengths.py examples/quantity.dxf --layer MEASURE --totals
```

```text
layer,drawing_unit_code,measured_length,measured_entities,unmeasured_entities,flagged_measured_entities
MEASURE,6,8.141592653589793,2,1,0
```

Exit status 0.
