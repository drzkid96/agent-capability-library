# Inspect a nested block

<a href="../../capabilities/symbol-library-check/media/header.png"><img src="../../capabilities/symbol-library-check/media/header.png" width="100%" alt="Inspect a nested block — Block libraries"></a>

Trace the nested LINE to its fixed layer and color before adding the symbol to a library.

<a href="../../capabilities/symbol-library-check/media/walkthrough.gif"><img src="../../capabilities/symbol-library-check/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Inspect a nested block showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/symbol-library-check/media/walkthrough.gif) · [Open static banner](../../capabilities/symbol-library-check/media/header.png) · [Open source](../../capabilities/symbol-library-check/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/symbols.py examples/symbol.dxf SAMPLE
```

```text
{
  "definition": "SAMPLE",
  "base_point": [
    2.0,
    3.0,
    0.0
  ],
  "drawing_unit_code": 6,
  "block_unit_code": 0,
  "visited_definitions": 2,
  "findings": [
    {
      "block": "INNER",
      "handle": "33",
      "reason": "fixed internal layer: FIXED"
    },
    {
      "block": "INNER",
      "handle": "33",
      "reason": "fixed entity color"
    }
  ]
}
```

Exit status 2.
