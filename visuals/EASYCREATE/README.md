# EASYCREATE

<a href="banner.png"><img src="banner.png" width="100%" alt="EASYCREATE — Construct plan geometry"></a>

Load EASYCREATE.lsp. This example runs RCURVE. Pick start and end points. Use the current UCS X direction for the entry tangent, calculate two equal-radius arcs and attempt a PEDIT join. Check the join message and resulting entity.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of EASYCREATE showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/suites/EASYCREATE.lsp) · [All visual guides](../)

## Commands in this suite

[DWY](../DWY/) · [GDL](../GDL/) · [GORE](../GORE/) · [PLDASH](../PLDASH/) · [RCURVE](../RCURVE/)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: (load "EASYCREATE")
Command: RCURVE
Reverse curve start point (tangent = current UCS X-axis):
Reverse curve start point (tangent = current UCS X-axis): 0,0
Reverse curve end point:
Reverse curve end point: 12,4
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rcurve) · [Load the EASYCREATE suite](../../autolisp/suites/EASYCREATE.lsp)
