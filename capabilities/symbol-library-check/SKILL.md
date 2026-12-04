---
name: symbol-library-check
description: Use when a reusable CAD symbol is about to be shared or plots with unexpected properties. Find nested color, layer and lineweight overrides and inspect the symbol insertion base.
---

# Check a block before adding it to a library

1. Obtain a DXF snapshot and the symbol's block definition name. Ask which colors or lineweights the symbol author intends to preserve.
2. Run the example from the package directory.

```sh
python src/symbols.py examples/symbol.dxf SAMPLE
```

3. The example base is (2, 3, 0). A nested LINE in `INNER` has a fixed layer and color at handle `33`. The command prints JSON and exits 2 with the two findings.
4. Run the checker on the named definition. Review each handle in its containing block. Read the root base together with the drawing and block unit codes. Inline colors in MTEXT and multiline attributes can also explain a color change.
5. Send the JSON and snapshot revision to the block author. Insert the symbol on the intended host layer and inspect the placed attributes and plotted appearance in native CAD.
