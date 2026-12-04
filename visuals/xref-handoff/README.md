# Find the missing drawing

<a href="../../capabilities/xref-handoff/media/header.png"><img src="../../capabilities/xref-handoff/media/header.png" width="100%" alt="Find the missing drawing — Drawing exchange"></a>

Scan the extracted delivery. Distinguish the resolved grid, missing surface and ambiguous base overlay.

<a href="../../capabilities/xref-handoff/media/walkthrough.gif"><img src="../../capabilities/xref-handoff/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Find the missing drawing showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/xref-handoff/media/walkthrough.gif) · [Open static banner](../../capabilities/xref-handoff/media/header.png) · [Open source](../../capabilities/xref-handoff/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/xrefs.py examples/host.dxf examples
```

```text
block,mode,stored_path,status,package_candidates
GRID,attachment,refs/grid.dxf,relative-match,refs/grid.dxf
SURFACE,attachment,terrain.dwg,missing,
BASE,overlay,old/base.dxf,ambiguous,alt/base.dxf | refs/base.dxf
```

Exit status 2.
