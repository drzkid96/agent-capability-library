# RCURVE

<a href="banner.png"><img src="banner.png" width="100%" alt="Reverse curve between two points — Construct plan geometry"></a>

Pick start and end points. Use the current UCS X direction for the entry tangent, calculate two equal-radius arcs and attempt a PEDIT join. Check the join message and resulting entity.

## Before and after

<a href="comparison.png"><img src="comparison.png" width="100%" alt="RCURVE: original drawing above, command result below"></a>

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of RCURVE showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/RCURVE.lsp#L17) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: RCURVE
Reverse curve start point (tangent = current UCS X-axis):
Reverse curve start point (tangent = current UCS X-axis): 0,0
Reverse curve end point:
Reverse curve end point: 12,4
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rcurve) · [Load the EASYCREATE suite](../../autolisp/suites/EASYCREATE.lsp)
