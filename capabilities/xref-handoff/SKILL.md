---
name: xref-handoff
description: Check direct drawing xrefs against an extracted CAD handoff. Use the CSV to request missing files, confirm repath candidates and identify ambiguous basenames.
---

# Check a CAD delivery for missing xrefs

1. Obtain the extracted delivery root and a DXF snapshot in the source drawing's directory. Get a snapshot for each nested source that needs inspection.
2. From this package directory, install the pinned dependency and run the fixture.

```sh
python -m pip install -r requirements.txt
python src/xrefs.py examples/host.dxf examples
```

3. Expect exit 2. GRID resolves at `refs/grid.dxf`, SURFACE is missing `terrain.dwg`, and the BASE overlay has two same-name candidates.
4. Run `python src/xrefs.py path/to/host.dxf path/to/package > host-xrefs.csv` with the actual host inside the package. If its matching DWG is present, add `--host-dwg path/to/host.dwg` before the redirection. Pair the CSV with the host filename and revision. Exit 0 covers direct relative-path matches, including an empty xref list.
5. Resolve `missing`, `self-reference` and `ambiguous` rows. Have the drawing owner confirm every `repath-candidate` before editing its stored path. Rerun for each nested host. Cycles, drawing readability, fonts, images and plotting need a check in the extracted native package.

The separate native XRL command reloads references in Windows AutoCAD. [XRL command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrl) · [Example and field guide](README.md)
