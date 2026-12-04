# XRESETLAYERS

<a href="banner.png"><img src="banner.png" width="100%" alt="Reload xrefs with their own layer settings — Update referenced drawings during drafting"></a>

Restore source layer settings on inserted drawing xrefs. Save matching open sources with changes, set VISRETAIN to 0, reload, restore the previous VISRETAIN and regenerate.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of XRESETLAYERS showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/XRESETLAYERS.lsp#L44) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: XRESETLAYERS
XRESETLAYERS: 2 xref(s) reloaded with their own layer settings (color, linetype, freeze, plot).
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xresetlayers) · [Load the EASYWORKFLOW suite](../../autolisp/suites/EASYWORKFLOW.lsp)
