---
name: block-takeoff
description: Count direct DXF INSERT placements and MINSERT units in one layout, grouped by block, layer and an optional attribute, with backcheck handles.
---

# Reconcile a block quantity schedule

1. Identify the intended layout, the quantity schedule and any attribute used to distinguish bid items. Determine whether legend symbols or nested assemblies should contribute to the project total.
2. From this package directory, reproduce the model and paper examples.

```sh
python -m pip install -r requirements.txt
python src/takeoff.py examples/takeoff.dxf --tag TYPE
python src/takeoff.py examples/takeoff.dxf --layout Layout1 --tag TYPE
```

3. Expect `POST/P1` quantity 5 in Model. Handle `33` is a single insert and `36` a 2 × 2 array. Layout1 returns the CSV header alone.
4. Run the project DXF with `--layout` and the desired `--tag`. Preserve the contributing handles and separate flagged counts with missing or conflicting tags from verified classes. Missing definitions, anonymous names, zero-spacing arrays and nested blocks also have review notes.
5. Compare the CSV quantities with the schedule. Check flagged arrays and assemblies in CAD and count any required nested components separately. The report skips xrefs and does not resolve dynamic states or associative-array contents.
6. Return the drawing revision, named layout, tag, grouped counts and unresolved handles. For a native selection by effective name and visibility state, use the separate Windows AutoCAD command BDQSEL. [BDQSEL command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bdqsel) · [Field guide](README.md)
