# RTAX

<a href="banner.png"><img src="banner.png" width="100%" alt="Rotate text to match a line — Place, format and revise annotation"></a>

Pick one TEXT or MTEXT object, then a LINE or a segment of a lightweight polyline. Rotate the text to that direction.

## Before and after

<a href="comparison.png"><img src="comparison.png" width="100%" alt="RTAX: original drawing above, command result below"></a>

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of RTAX showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/RTAX.lsp#L106) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: RTAX
RTAX - select TEXT or MTEXT to rotate:
RTAX - select LINE or LWPOLYLINE (pick nearest target segment):
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rtax) · [Load the EASYTEXT suite](../../autolisp/suites/EASYTEXT.lsp)
