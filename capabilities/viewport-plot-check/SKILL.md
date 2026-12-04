---
name: viewport-plot-check
description: Export DXF sheet viewport scales, positions, locks and frozen layers when checking framing, mixed-scale layouts or an issued plot.
---

# Backcheck DXF layout viewports

1. Obtain the sheet-layout DXF and the intended paper/model factor in the drawing's units. Obtain the earlier snapshot if the reviewer needs to check a pan. Note deliberate detail scales.
2. From this package directory, install the pinned dependency and run the fixture.

```sh
python -m pip install -r requirements.txt
python src/viewports.py examples/sheets.dxf --expected-factor 0.2
```

3. Expect two rows on Layout1. Handle `2F` is locked at 0.20. Handle `30` is unlocked at 0.25. The export exits 0 and flags the second row.
4. Substitute the project DXF and factor. Use one `count` per layout. An empty cover sheet has a zero row. The overall paper-space viewport (ID 1) is excluded.
5. Compare matching handles across revisions for changes in view center, target, sheet position, twist or factor. Interpret off-scale detail views against their own intended scales. Include viewport-specific frozen layers, the active layout plot scale and outstanding `issue` values with the sheet and revision.
6. Compare the actual plot with the sheet callouts and intended framing. For an approved sheet set, the separate Windows AutoCAD command VPLA can lock floating viewports across the drawing. [VPLA command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpla) · [Field guide](README.md)
