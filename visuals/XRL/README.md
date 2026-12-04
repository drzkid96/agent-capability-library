# XRL

<a href="banner.png"><img src="banner.png" width="100%" alt="Reload xrefs — Update referenced drawings during drafting"></a>

Reload the saved xref set, a numbered selection, or all xrefs in the current drawing. XRLCONFIG sets the mode. With SaveAll on it first tries to save modified open drawings whose basenames match the targets, excluding the active drawing.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of XRL showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/XRL.lsp#L450) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: XRL
XRL  Saved  |  SaveAll: ON
[OK] BASE-MAP
[OK] SURVEY
2 of 2 xref(s) reloaded.
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrl) · [Load the EASYWORKFLOW suite](../../autolisp/suites/EASYWORKFLOW.lsp)
