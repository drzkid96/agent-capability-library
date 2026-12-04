---
name: text-redline-replay
description: Use when a reviewer has approved exact plain-text edits on specific drawing objects. Replay a reviewed edit list against specific DXF text handles and verify each saved replacement.
---

# Apply approved sheet-text redlines

1. Establish the deliverable with the person who will use the result. For example, the same wording appears on a sheet and in model space. Collect exported inventory with the approved layout and handle and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/redlines.py list examples/notes.dxf
python src/redlines.py apply examples/notes.dxf examples/approved.csv revised.dxf
```

3. Check the expected result. One paper-space note changes to VERIFY CLEARANCE. Identical text in model space retains its original value.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Write a revised DXF and confirm each object after reopening it.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
