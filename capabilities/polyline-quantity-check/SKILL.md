---
name: polyline-quantity-check
description: Use when a drafter or estimator needs an auditable linear takeoff by layer. Measure line, arc and bulged-polyline lengths by layer and expose unmeasured objects.
---

# Backcheck linear quantities from CAD

1. Obtain the model-space DXF snapshot, the exact quantity layers and the intended length basis. Confirm whether the estimator needs 3-D slope length or horizontal plan length for LINE entities.
2. Run the example from the package directory.

```sh
python src/lengths.py examples/quantity.dxf --layer MEASURE --totals
```

3. Check the 5-unit LINE and radius-1 semicircular bulge. They total 8.14159265 drawing units. The text label counts as unmeasured.
4. Run the command for the actual drawing with `--layer NAME` for each requested layer. Keep both the totals and the detail CSV, which is produced by omitting `--totals`. Review unsupported objects and flagged measured handles, including coincident vertices. An undefined layer fails the command. An empty defined layer reports zero in totals.
5. Hand the two CSVs and snapshot revision to the estimator. Confirm the insertion-unit code against a known dimension and state any additional multipliers, exclusions or payment rules applied outside the tool.
