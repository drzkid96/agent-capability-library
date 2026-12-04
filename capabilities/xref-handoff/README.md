![Stored xref paths and matching files in a handoff folder](media/header.png)

# Find missing xrefs in a CAD handoff

Give the document controller a list of files to request and the drafter a list of paths to repair. The script compares external-reference block definitions in one DXF snapshot with the files inside an extracted delivery folder.

### Run the example

From this package directory, use Python 3.10+ and install the pinned dependency.

```sh
python -m pip install -r requirements.txt
python src/xrefs.py examples/host.dxf examples
```

| Block | Mode | Stored path | Result |
| --- | --- | --- | --- |
| GRID | Attachment | `refs/grid.dxf` | Relative path matches the packaged file |
| SURFACE | Attachment | `terrain.dwg` | Missing from the package |
| BASE | Overlay | `old/base.dxf` | Two possible replacements, `alt/base.dxf` and `refs/base.dxf` |

The example exits **2**, with all three rows on standard output. Exit 0 means every reported direct reference had a relative match, or the host contained no xref definitions.

### Use it on an issue set

1. Extract the delivery into a new folder. Keep each DXF snapshot alongside its matching source drawing. Point the command at the snapshot and the extracted root. If the package includes the native host, identify it with `--host-dwg path/to/source.dwg` so the script excludes it from replacement candidates.
2. Read the CSV by block and stored path. Relative paths are resolved from the host directory, case-insensitively. A `repath-candidate` is a unique packaged basename for a broken or absolute path. Confirm its revision before changing the CAD path. Resolve `ambiguous` rows with the sender. A direct reference to the host snapshot is flagged `self-reference`.
3. Repeat for every nested source. A top-level host can resolve `refs/base.dxf` and exit 0 while that base is missing `curb.dwg`. Check the dependency tree for cycles in CAD. Opening and plotting the extracted package also checks drawing content, fonts, raster files and plot styles.

After correcting paths in the live drawing, the separate Windows AutoCAD command XRL reloads a saved selection, a picked set, or all xrefs. Its SaveAll option can save open, modified source drawings first. [XRL command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrl)

![Worked xref example](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Python source](src/xrefs.py) · [Validation](VALIDATION.md) · [Autodesk xref troubleshooting](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/XREF-in-AutoCAD-is-Unresolved.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/xref-handoff/)
