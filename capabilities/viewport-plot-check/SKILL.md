---
name: viewport-plot-check
description: Use when sheets are being plotted or a reviewer reported a viewport scale mismatch. Export viewport counts, lock flags, scales and frozen layers for each sheet layout.
---

# Check viewport scales before plotting

1. Establish the deliverable with the person who will use the result. For example, backcheck a sheet after panning or zooming. Collect sheet-layout dxf and intended paper/model factor and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/viewports.py examples/sheets.dxf --expected-factor 0.2
```

3. Check the expected result. Layout1 has two floating viewports. The second has scale 0.25 and is unlocked. The first is locked at 0.20.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Filter by layout and count the actual floating viewports. An empty layout gets a zero row.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
