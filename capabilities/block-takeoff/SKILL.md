---
name: block-takeoff
description: Use when a quantity table or legend must reconcile against named placements. Group placed INSERTs by definition, layer and optional attribute, with handles for backcheck.
---

# Reconcile a block quantity schedule

1. Establish the deliverable with the person who will use the result. For example, check a plan quantity before issuing an estimate. Collect one named model or paper layout plus an optional asset tag and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/takeoff.py examples/takeoff.dxf --tag TYPE
```

3. Check the expected result. Two model-space references yield five P1 units: one ordinary insertion and one 2 × 2 array.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Group the counted references by layer/tag before summing a bid item.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
