# DYNROTBLOCK

<a href="banner.png"><img src="banner.png" width="100%" alt="Block with a rotation grip — Build or revise a block definition"></a>

Create and insert a block, open it in BEDIT, issue BPARAMETER Rotation and BACTIONTOOL Rotate for the selected geometry, then save and close the definition. Test the resulting grip in the target AutoCAD version.

## Before and after

<a href="comparison.png"><img src="comparison.png" width="100%" alt="DYNROTBLOCK: original drawing above, command result below"></a>

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of DYNROTBLOCK showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/commands/DYNROTBLOCK.lsp#L113) · [All visual guides](../)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: DYNROTBLOCK
Block name:
Specify base point (rotation center):
Specify rotation distance / grip point:
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dynrotblock) · [Load the EASYEDIT suite](../../autolisp/suites/EASYEDIT.lsp)
