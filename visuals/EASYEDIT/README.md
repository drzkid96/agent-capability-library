# EASYEDIT

<a href="banner.png"><img src="banner.png" width="100%" alt="EASYEDIT — Build or revise a block definition"></a>

Load EASYEDIT.lsp. This example runs DYNROTBLOCK. Create and insert a block, open it in BEDIT, issue BPARAMETER Rotation and BACTIONTOOL Rotate for the selected geometry, then save and close the definition. Test the resulting grip in the target AutoCAD version.

<a href="demo.gif"><img src="demo.gif" width="100%" alt="Source-guided animated walkthrough of EASYEDIT showing drafting interaction and resulting change."></a>

[Open full-size GIF](demo.gif) · [Open static banner](banner.png) · [Open source](../../autolisp/suites/EASYEDIT.lsp) · [All visual guides](../)

## Commands in this suite

[BAC](../BAC/) · [BLKMRG](../BLKMRG/) · [BLKXP](../BLKXP/) · [BLKZERO](../BLKZERO/) · [BLOCKCAPS](../BLOCKCAPS/) · [BN0](../BN0/) · [BOXBOUND](../BOXBOUND/) · [BRKALL](../BRKALL/) · [BRKATANGLES](../BRKATANGLES/) · [BRKSPINE](../BRKSPINE/) · [CB](../CB/) · [CHORD](../CHORD/) · [COLBBB](../COLBBB/) · [COPYINPLACE](../COPYINPLACE/) · [CURVEBREAK](../CURVEBREAK/) · [CURVETOSTRAIGHT](../CURVETOSTRAIGHT/) · [DYNROTBLOCK](../DYNROTBLOCK/) · [EZBLKZERO](../EZBLKZERO/) · [JOINRIGHTANGLES](../JOINRIGHTANGLES/) · [MIDPOINTCONNECT](../MIDPOINTCONNECT/) · [MPJ](../MPJ/) · [MPJC](../MPJC/) · [MPM](../MPM/) · [NEWLENGTH](../NEWLENGTH/) · [PLDIVIDE](../PLDIVIDE/) · [PLNSPLIT](../PLNSPLIT/) · [PLOUTLINE](../PLOUTLINE/) · [PLSPLIT](../PLSPLIT/) · [RB](../RB/) · [RNDCAP](../RNDCAP/) · [SHARPCORNERS](../SHARPCORNERS/) · [SUPERBREAK](../SUPERBREAK/) · [TWINOFFSET](../TWINOFFSET/) · [VP2PL](../VP2PL/)

## Illustrated command path

This is a source-guided illustration with example geometry. Settings and preselection can change the prompts.

```text
Command: (load "EASYEDIT")
Command: DYNROTBLOCK
Block name:
Specify base point (rotation center):
Specify rotation distance / grip point:
```

[SDS command guide](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dynrotblock) · [Load the EASYEDIT suite](../../autolisp/suites/EASYEDIT.lsp)
