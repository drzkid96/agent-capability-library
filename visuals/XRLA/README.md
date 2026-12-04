# XRLA

<a href="banner.png"><img src="banner.png" width="100%" alt="Reload all xrefs, no prompt — Update referenced drawings during drafting"></a>

Run the all-xref reload immediately. With SaveAll on it first attempts to save modified writable open drawings, including the active drawing. It reads each stored path and uses findfile to skip missing or unresolvable references.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of XRLA showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/XRLA.lsp#L211) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: XRLA
[OK] BASE-MAP
[OK] SURVEY
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrla) · [Load the EASYWORKFLOW suite](../../autolisp/suites/EASYWORKFLOW.lsp)
