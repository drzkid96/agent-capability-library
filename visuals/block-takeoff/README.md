# Reconcile a block schedule

<a href="../../capabilities/block-takeoff/media/header.png"><img src="../../capabilities/block-takeoff/media/header.png" width="100%" alt="Reconcile a block schedule — Quantities"></a>

The P1 fixture counts five direct placements from two handles. Nested components need separate review.

<a href="../../capabilities/block-takeoff/media/walkthrough.gif"><img src="../../capabilities/block-takeoff/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Reconcile a block schedule showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/block-takeoff/media/walkthrough.gif) · [Open static banner](../../capabilities/block-takeoff/media/header.png) · [Open source](../../capabilities/block-takeoff/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/takeoff.py examples/takeoff.dxf --tag TYPE
```

```text
layout,block,layer,attribute,count,handles,review
Model,POST,0,P1,5,33 36,placed reference
```

Exit status 0.

```sh
python src/takeoff.py examples/takeoff.dxf --layout Layout1 --tag TYPE
```

```text
layout,block,layer,attribute,count,handles,review
```

Exit status 0.
