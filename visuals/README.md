# Street Design Studio CAD visual atlas

Open a guide for its full-width banner, animated command flow, and source. Each suite features a command you can run after loading the suite.

[Individual commands](#individual-commands) · [Eight suites](#eight-suites) · [Companion workflows](#companion-workflows) · [Visual sources](build/README.md)

[![CPLAN — establish a working UCS](CPLAN/banner.png)](CPLAN/)

## Companion workflows

| Workflow | What the example shows |
| --- | --- |
| [Sketch to editable DXF](ai-sketch-dxf/) | LINE, CIRCLE and LWPOLYLINE preserve three input IDs. |
| [From imagery to a field ticket](asset-placement-review/) | A hidden pushbutton goes to the field crew. Only a separately positioned, visible asset gets a GIS candidate. |
| [Verify an AutoLISP build](autolisp-workbench/) | Check the source, assemble the manifest and match the revision banner at APPLOAD. |
| [Reconcile a block schedule](block-takeoff/) | The P1 fixture counts five direct placements from two handles. Nested components need separate review. |
| [Check a binary DWG](dxf-dwg-roundtrip/) | The five-entity fixture matches at R2000. At R2018 the named block loses its allow-explode flag. Keep the packet for review. |
| [Measure a rotation grip](dynamic-grip-lab/) | Build an eight-unit seed and compare a synthetic 90-degree witness. Native action binding is a separate CAD step. |
| [Turn PDF comments into a queue](pdf-redline-queue/) | Read electronic annotations and retain the sheet and review position for each one. |
| [Construct a reverse curve](plan-curve-kernel/) | The three vertices encode two tangent arcs of opposite curvature. The native PLANARC command writes one polyline. |
| [Measure bulged linework](polyline-quantity-check/) | Include closing segments and arc lengths. Unsupported entities stay visible in the quantity review. |
| [Inspect a nested block](symbol-library-check/) | Trace the nested LINE to its fixed layer and color before adding the symbol to a library. |
| [Replay an approved text edit](text-redline-replay/) | Apply the approved change to one layout handle and reopen the written DXF to read it back. |
| [Backcheck sheet viewports](viewport-plot-check/) | Compare the stored paper-to-model scale factor with the expected value and inspect the lock state. |
| [Find the missing drawing](xref-handoff/) | Scan the extracted delivery. Distinguish the resolved grid, missing surface and ambiguous base overlay. |

## Eight suites

| Suite | Featured command | Included command files |
| --- | --- | ---: |
| [EASYANNO](EASYANNO/) | [DTAPER](DTAPER/) | 7 |
| [EASYCREATE](EASYCREATE/) | [RCURVE](RCURVE/) | 5 |
| [EASYEDIT](EASYEDIT/) | [DYNROTBLOCK](DYNROTBLOCK/) | 34 |
| [EASYLAYER](EASYLAYER/) | [FLAYRENAME](FLAYRENAME/) | 8 |
| [EASYSELECT](EASYSELECT/) | [BQSEL](BQSEL/) | 35 |
| [EASYTEXT](EASYTEXT/) | [RTAX](RTAX/) | 16 |
| [EASYTRANSFORM](EASYTRANSFORM/) | [RROT](RROT/) | 5 |
| [EASYWORKFLOW](EASYWORKFLOW/) | [CPLAN](CPLAN/) | 19 |

## Individual commands

### Find text, blocks and arrays

[ANNOBSEL](ANNOBSEL/) · [ANNOSEL](ANNOSEL/) · [ANNOSELA](ANNOSELA/) · [ARRAYQSELECT](ARRAYQSELECT/) · [BDQSEL](BDQSEL/) · [BQSEL](BQSEL/) · [BQSELA](BQSELA/) · [DQSEL](DQSEL/) · [DQSELA](DQSELA/) · [FINDSEL](FINDSEL/) · [FQS](FQS/) · [TQSEL](TQSEL/) · [TQSELA](TQSELA/)

### Select linework, hatch or assigned properties

[ARCQSEL](ARCQSEL/) · [ARCQSELA](ARCQSELA/) · [ENTDUMP](ENTDUMP/) · [GEOQSEL](GEOQSEL/) · [GEOQSELA](GEOQSELA/) · [HPQSEL](HPQSEL/) · [HQSEL](HQSEL/) · [HQSELA](HQSELA/) · [HSOLQSEL](HSOLQSEL/) · [LENGTHQUICKSELECT](LENGTHQUICKSELECT/) · [LINQSEL](LINQSEL/) · [LINQSELA](LINQSELA/) · [LQSEL](LQSEL/) · [LQSELA](LQSELA/) · [PLQSEL](PLQSEL/) · [PLQSELA](PLQSELA/) · [SELECTBYCOLOR](SELECTBYCOLOR/) · [SELECTBYLINETYPE](SELECTBYLINETYPE/) · [SELECTSIMILARBYCOLOR](SELECTSIMILARBYCOLOR/) · [TYLSEL](TYLSEL/) · [WQSEL](WQSEL/)

### Place, format and revise annotation

[ATT2M](ATT2M/) · [CAPP](CAPP/) · [CREP](CREP/) · [MTEXT2MLEADER](MTEXT2MLEADER/) · [MTFIT](MTFIT/) · [PSFR](PSFR/) · [QUICKMASK](QUICKMASK/) · [RTA](RTA/) · [RTAX](RTAX/) · [T2M](T2M/) · [TEXTFLIP](TEXTFLIP/) · [TXT2DIM](TXT2DIM/) · [TXTLIST](TXTLIST/) · [TXTMRG](TXTMRG/) · [TXTMRGROT](TXTMRGROT/) · [UNWRAPTEXT](UNWRAPTEXT/)

### Split, join or simplify linework

[BAC](BAC/) · [BRKALL](BRKALL/) · [BRKATANGLES](BRKATANGLES/) · [BRKSPINE](BRKSPINE/) · [CHORD](CHORD/) · [CURVEBREAK](CURVEBREAK/) · [CURVETOSTRAIGHT](CURVETOSTRAIGHT/) · [JOINRIGHTANGLES](JOINRIGHTANGLES/) · [MPJ](MPJ/) · [MPJC](MPJC/) · [MPM](MPM/) · [NEWLENGTH](NEWLENGTH/) · [PLDIVIDE](PLDIVIDE/) · [PLNSPLIT](PLNSPLIT/) · [PLSPLIT](PLSPLIT/) · [SHARPCORNERS](SHARPCORNERS/) · [SUPERBREAK](SUPERBREAK/)

### Build or revise a block definition

[BLKMRG](BLKMRG/) · [BLKXP](BLKXP/) · [BLKZERO](BLKZERO/) · [BLOCKCAPS](BLOCKCAPS/) · [BN0](BN0/) · [CB](CB/) · [COLBBB](COLBBB/) · [DYNROTBLOCK](DYNROTBLOCK/) · [EZBLKZERO](EZBLKZERO/) · [RB](RB/)

### Construct plan geometry

[BOXBOUND](BOXBOUND/) · [COPYINPLACE](COPYINPLACE/) · [DWY](DWY/) · [GDL](GDL/) · [GORE](GORE/) · [MIDPOINTCONNECT](MIDPOINTCONNECT/) · [PLDASH](PLDASH/) · [PLOUTLINE](PLOUTLINE/) · [RCURVE](RCURVE/) · [RNDCAP](RNDCAP/) · [TWINOFFSET](TWINOFFSET/)

### Orient a working view and prepare layouts

[BOXVIEW](BOXVIEW/) · [CPLAN](CPLAN/) · [CWORLD](CWORLD/) · [DSTTREE](DSTTREE/) · [EXPLAYALL](EXPLAYALL/) · [PSCTB](PSCTB/) · [VP2NV](VP2NV/) · [VP2PL](VP2PL/) · [VPL](VPL/) · [VPLA](VPLA/) · [VPU](VPU/) · [VPUA](VPUA/)

### Align underlays, selections and draw order

[D2B](D2B/) · [D2F](D2F/) · [IMGD2B](IMGD2B/) · [IMGSC](IMGSC/) · [IMGSR](IMGSR/) · [MRROT](MRROT/) · [RROT](RROT/) · [RSCALE](RSCALE/)

### Annotate a dimension or measure quantities

[DCOMBO](DCOMBO/) · [DTAPER](DTAPER/) · [QTYBASE](QTYBASE/) · [RADLEN](RADLEN/) · [RADPICK](RADPICK/) · [RADTAG](RADTAG/) · [RADTICK](RADTICK/) · [XRADPICK](XRADPICK/)

### Transfer objects or revise layer settings

[FLAYFREEZE](FLAYFREEZE/) · [FLAYRENAME](FLAYRENAME/) · [FLAYTHAW](FLAYTHAW/) · [LAYCB](LAYCB/) · [LCAPS](LCAPS/) · [NOPLOTLAYFRZ](NOPLOTLAYFRZ/) · [VPLAYFRZ](VPLAYFRZ/) · [VPLAYTHAWALL](VPLAYTHAWALL/) · [VPLAYTHW](VPLAYTHW/)

### Reload an edited AutoLISP file

[LISPY](LISPY/)

### Update referenced drawings during drafting

[XRESETLAYERS](XRESETLAYERS/) · [XRL](XRL/) · [XRLA](XRLA/)
