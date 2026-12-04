---
name: xref-handoff
description: Use when work package has moved or an xref will not resolve. List missing or ambiguous drawing references against the actual delivery folder.
---

# Check a drawing transmittal for missing xrefs

1. Establish the deliverable with the person who will use the result. For example, receive a drawing from a consultant. Collect dxf snapshot plus the extracted handoff folder and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/xrefs.py examples/host.dxf examples
```

3. Check the expected result. One relative match, one missing attachment, one overlay with two possible files. The example exits 2 because it needs action.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Review unique repath candidates. Two files named base.dxf need an owner decision.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
