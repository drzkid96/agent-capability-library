# From imagery to a field ticket

<a href="../../capabilities/asset-placement-review/media/header.png"><img src="../../capabilities/asset-placement-review/media/header.png" width="100%" alt="From imagery to a field ticket — Existing conditions"></a>

A hidden pushbutton goes to the field crew. Only a separately positioned, visible asset gets a GIS candidate.

<a href="../../capabilities/asset-placement-review/media/walkthrough.gif"><img src="../../capabilities/asset-placement-review/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of From imagery to a field ticket showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/asset-placement-review/media/walkthrough.gif) · [Open static banner](../../capabilities/asset-placement-review/media/header.png) · [Open source](../../capabilities/asset-placement-review/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/inventory.py prepare examples/tickets.csv review
```

Exit status 0.

```sh
python src/inventory.py finish review handoff --observations examples/completed.csv
```

```text
1 GIS candidate(s), 1 field visit(s)
```

Exit status 0.
