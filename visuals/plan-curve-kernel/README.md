# Construct a reverse curve

<a href="../../capabilities/plan-curve-kernel/media/header.png"><img src="../../capabilities/plan-curve-kernel/media/header.png" width="100%" alt="Construct a reverse curve — Plan geometry"></a>

The three vertices encode two tangent arcs of opposite curvature. The native PLANARC command writes one polyline.

<a href="../../capabilities/plan-curve-kernel/media/walkthrough.gif"><img src="../../capabilities/plan-curve-kernel/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Construct a reverse curve showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/plan-curve-kernel/media/walkthrough.gif) · [Open static banner](../../capabilities/plan-curve-kernel/media/header.png) · [Open source](../../capabilities/plan-curve-kernel/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/curve.py 0 0 12 4 --heading-degrees 0
```

```text
{
  "radius": 10.000000000000002,
  "elevation": 0.0,
  "arc_sweep_radians": 0.6435011087932844,
  "vertices": [
    [
      0.0,
      0.0,
      0.16227766016837933
    ],
    [
      6.0,
      2.0,
      -0.16227766016837933
    ],
    [
      12.0,
      4.0,
      0.0
    ]
  ]
}
```

Exit status 0.

## Illustrated AutoCAD handoff

The prompts below come from the distributed AutoLISP. This host sequence is illustrated separately from the executed shell example.

```text
Command: PLANARC
Reverse curve start: 0,0
End, forward along current UCS X: 12,4
Created one two-arc polyline.
```
