---
name: ai-sketch-dxf
description: Use when a user has an AI-generated dimensioned sketch or wants a file-based handoff into CAD. Compile a bounded JSON sketch into a DXF with declared units, layers and traceable object IDs.
---

# Turn an AI sketch into editable CAD geometry

1. Establish the deliverable with the person who will use the result. For example, convert a dimensioned meeting sketch into review linework. Collect agent-authored json with measured xy points, units and working bounds and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/sketch.py examples/sketch.json concept.dxf
```

3. Check the expected result. One edge polyline, one post circle and one tie line are written on separate layers, in metres. The output reports all three source IDs.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Compile each to a new drawing and compare by layer and stable object ID.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
