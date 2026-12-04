---
name: symbol-library-check
description: Use when a reusable CAD symbol is about to be shared or plots with unexpected properties. Find nested color, layer and lineweight overrides and inspect the symbol insertion base.
---

# Check a block before adding it to a library

1. Establish the deliverable with the person who will use the result. For example, publish a symbol for other drafters. Collect definition name and a dxf snapshot and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/symbols.py examples/symbol.dxf SAMPLE
```

3. Check the expected result. The definition base is (2, 3, 0). A nested LINE has a fixed internal layer and an explicit color. The command exits 2 with both findings.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Find the child block and handle that introduced the fixed color.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
