---
name: polyline-quantity-check
description: Use when a drafter or estimator needs an auditable linear takeoff by layer. Measure line, arc and bulged-polyline lengths by layer and expose unmeasured objects.
---

# Backcheck linear quantities from CAD

1. Establish the deliverable with the person who will use the result. For example, check a striping or curb-length estimate. Collect approved quantity layer and model-space dxf and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/lengths.py examples/quantity.dxf --layer MEASURE --totals
```

3. Check the expected result. A 5-unit LINE plus a semicircular bulged segment with radius 1 totals 8.14159265 drawing units. A text label is counted as unmeasured.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Compare true circular length with a chord-based estimate using the entity handle.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
