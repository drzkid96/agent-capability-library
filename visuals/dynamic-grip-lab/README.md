# Measure a rotation grip

<a href="../../capabilities/dynamic-grip-lab/media/header.png"><img src="../../capabilities/dynamic-grip-lab/media/header.png" width="100%" alt="Measure a rotation grip — Block authoring"></a>

Build an eight-unit seed and compare a synthetic 90-degree witness. Native action binding is a separate CAD step.

<a href="../../capabilities/dynamic-grip-lab/media/walkthrough.gif"><img src="../../capabilities/dynamic-grip-lab/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Measure a rotation grip showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/dynamic-grip-lab/media/walkthrough.gif) · [Open static banner](../../capabilities/dynamic-grip-lab/media/header.png) · [Open source](../../capabilities/dynamic-grip-lab/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/grip_lab.py build examples/arm.json arm.lsp
```

Exit status 0.

```sh
python src/grip_lab.py check examples/arm.json examples/witness.json 90
```

```text
{
  "state_degrees": 90.0,
  "max_endpoint_error": 4.898587196589413e-16,
  "match": true
}
```

Exit status 0.

## Illustrated AutoCAD handoff

The prompts below come from the distributed AutoLISP. This host sequence is illustrated separately from the executed shell example.

```text
Command: GRIPREAD
Select a block reference:
Static reference.
```
