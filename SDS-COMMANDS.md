# Find an AutoLISP command

Click a command to open its actual `.lsp` at the command definition. The SDS guide beside it has loading instructions, settings and illustrations. The same [129 command files and eight suite files](autolisp/README.md) are included in the portable kit.

## When a base drawing changes

| What happened | What to run |
| --- | --- |
| The designer saved a revised base. Refresh just the base and its companion files in the open sheet. | Use XRL with a saved or selected set. |
| Several open drawings have edits and all available xrefs in the current sheet need refreshing. | Use XRLA. Its SaveAll option can save other writable open drawings before reloading references it can find. |
| The reference geometry is current, but its layers still show host overrides. | Use XRESETLAYERS to reload source layer settings. The command temporarily changes VISRETAIN. |
| A recipient opened a delivery and cannot find the referenced DWG. | Run the separate [Python transmittal checker](capabilities/xref-handoff/src/xrefs.py) on a host DXF snapshot and the extracted directory. It reports stored paths and file-name candidates. The sender or recipient chooses and applies any repath. |

## Jump to a task

- [Update referenced drawings during drafting](#update-referenced-drawings-during-drafting)
- [Orient a working view and prepare layouts](#orient-a-working-view-and-prepare-layouts)
- [Reload an edited AutoLISP file](#reload-an-edited-autolisp-file)
- [Align underlays, selections and draw order](#align-underlays-selections-and-draw-order)
- [Place, format and revise annotation](#place-format-and-revise-annotation)
- [Find text, blocks and arrays](#find-text-blocks-and-arrays)
- [Select linework, hatch or assigned properties](#select-linework-hatch-or-assigned-properties)
- [Transfer objects or revise layer settings](#transfer-objects-or-revise-layer-settings)
- [Split, join or simplify linework](#split-join-or-simplify-linework)
- [Construct plan geometry](#construct-plan-geometry)
- [Build or revise a block definition](#build-or-revise-a-block-definition)
- [Annotate a dimension or measure quantities](#annotate-a-dimension-or-measure-quantities)

## Update referenced drawings during drafting

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [XRL.lsp](autolisp/commands/XRL.lsp#L450) | Reload the saved xref set, a numbered selection, or all xrefs in the current drawing. XRLCONFIG sets the mode. With SaveAll on it first tries to save modified open drawings whose basenames match the targets, excluding the active drawing. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrl) · [xrl:reload-and-report](autolisp/commands/XRL.lsp#L259) · [Watch](visuals/XRL/) |
| [XRLA.lsp](autolisp/commands/XRLA.lsp#L211) | Run the all-xref reload immediately. With SaveAll on it first attempts to save modified writable open drawings, including the active drawing. It reads each stored path and uses findfile to skip missing or unresolvable references. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrla) · [xra:reload-and-report](autolisp/commands/XRLA.lsp#L144) · [Watch](visuals/XRLA/) |
| [XRESETLAYERS.lsp](autolisp/commands/XRESETLAYERS.lsp#L44) | Restore source layer settings on inserted drawing xrefs. Save matching open sources with changes, set VISRETAIN to 0, reload, restore the previous VISRETAIN and regenerate. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xresetlayers) · [xrs:save-open](autolisp/commands/XRESETLAYERS.lsp#L31) · [Watch](visuals/XRESETLAYERS/) |

## Orient a working view and prepare layouts

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [CPLAN.lsp](autolisp/commands/CPLAN.lsp#L25) | Pick an origin and positive X direction. Establish a horizontal UCS, switch to its plan view, then reapply the saved view center and height. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cplan) · [Watch](visuals/CPLAN/) |
| [CWORLD.lsp](autolisp/commands/CWORLD.lsp#L24) | Return to World UCS and its plan view, then zoom back to the saved center and height. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cworld) · [Watch](visuals/CWORLD/) |
| [BOXVIEW.lsp](autolisp/commands/BOXVIEW.lsp#L308) | Pick a rectangular polyline to save a named view aligned to its bottom edge, with a matching UCS. Return to the working view and pick another rectangle. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-boxview) · [bv:process-one](autolisp/commands/BOXVIEW.lsp#L240) · [Watch](visuals/BOXVIEW/) |
| [VP2NV.lsp](autolisp/commands/VP2NV.lsp#L27) | Walk paper layouts and save a named view and UCS for each usable floating viewport. Names follow layout and viewport order. Matching names can be replaced. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vp2nv) · [vp2nv:sorted](autolisp/commands/VP2NV.lsp#L19) · [Watch](visuals/VP2NV/) |
| [VPL.lsp](autolisp/commands/VPL.lsp#L52) | Pick one floating viewport to set its DisplayLocked property to true. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpl) · [Watch](visuals/VPL/) |
| [VPU.lsp](autolisp/commands/VPU.lsp#L51) | Pick one floating viewport to clear its DisplayLocked property. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpu) · [Watch](visuals/VPU/) |
| [VPLA.lsp](autolisp/commands/VPLA.lsp#L47) | Lock floating viewports across the drawing and report the results. The helper skips the layout viewport with ID 1. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpla) · [ew:vp-lock](autolisp/commands/VPLA.lsp#L15) · [Watch](visuals/VPLA/) |
| [VPUA.lsp](autolisp/commands/VPUA.lsp#L47) | Unlock floating viewports across the drawing and report the results. The helper skips the layout viewport with ID 1. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpua) · [ew:vp-lock](autolisp/commands/VPUA.lsp#L15) · [Watch](visuals/VPUA/) |
| [VP2PL.lsp](autolisp/commands/VP2PL.lsp#L47) | Trace a rectangular or polyline-clipped viewport boundary as a closed polyline. Optionally duplicate it and use CHSPACE to send the copy through the viewport. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vp2pl) · [Watch](visuals/VP2PL/) |
| [PSCTB.lsp](autolisp/commands/PSCTB.lsp#L17) | Assign a CTB or STB stylesheet to the layouts in the current drawing, including Model. Report assignments and refusals. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psctb) · [Watch](visuals/PSCTB/) |
| [EXPLAYALL.lsp](autolisp/commands/EXPLAYALL.lsp#L35) | Run EXPORTLAYOUT per paper-space layout and write individual DWGs in a Layouts folder beside the current drawing. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-explayall) · [Watch](visuals/EXPLAYALL/) |
| [DSTTREE.lsp](autolisp/commands/DSTTREE.lsp#L282) | Read the selected DST sheet set and write a text tree of sheet numbers, titles and drawing references. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dsttree) · [Watch](visuals/DSTTREE/) |

## Reload an edited AutoLISP file

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [LISPY.lsp](autolisp/commands/LISPY.lsp#L243) | Scan the configured folder and optional subfolders for recently modified .lsp files. Load matching files newest first and report successes and failures. LISPYCFG controls the time window, filters and optional QSAVE. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lispy) · [lispy:run](autolisp/commands/LISPY.lsp#L175) · [Watch](visuals/LISPY/) |

## Align underlays, selections and draw order

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [RSCALE.lsp](autolisp/commands/RSCALE.lsp#L18) | Scale a selection about a picked base point using a second point for the reference length and a new length. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rscale) · [Watch](visuals/RSCALE/) |
| [RROT.lsp](autolisp/commands/RROT.lsp#L18) | Rotate a selection about a picked base point using a reference direction and a new angle. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rrot) · [Watch](visuals/RROT/) |
| [MRROT.lsp](autolisp/commands/MRROT.lsp#L17) | Move a selection between two picked points, then rotate it by reference about the destination. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mrrot) · [Watch](visuals/MRROT/) |
| [IMGSC.lsp](autolisp/commands/IMGSC.lsp#L135) | Scale an image, underlay or selected object from two reference picks and their known real distance. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-imgsc) · [Watch](visuals/IMGSC/) |
| [IMGSR.lsp](autolisp/commands/IMGSR.lsp#L166) | Scale using the known-distance picks, then pick south and north to rotate the object north-up. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-imgsr) · [Watch](visuals/IMGSR/) |
| [D2B.lsp](autolisp/commands/D2B.lsp#L100) | Send qualifying objects to the back with DRAWORDER. Use a selection or All with the object-type and xref filters in D2BCFG. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-d2b) · [Watch](visuals/D2B/) |
| [D2F.lsp](autolisp/commands/D2F.lsp#L99) | Bring qualifying objects to the front with DRAWORDER. Use a selection or All with the D2BCFG filters. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-d2f) · [Watch](visuals/D2F/) |
| [IMGD2B.lsp](autolisp/commands/IMGD2B.lsp#L81) | Send raster images, supported underlays and OLE objects to the back. Include matching xrefs if the draw-order configuration enables them. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-imgd2b) · [Watch](visuals/IMGD2B/) |

## Place, format and revise annotation

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [RTA.lsp](autolisp/commands/RTA.lsp#L220) | Pick two points for a target direction and apply it to the selected TEXT, MTEXT and supported multileaders. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rta) · [Watch](visuals/RTA/) |
| [RTAX.lsp](autolisp/commands/RTAX.lsp#L106) | Pick one TEXT or MTEXT object, then a LINE or a segment of a lightweight polyline. Rotate the text to that direction. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rtax) · [Watch](visuals/RTAX/) |
| [TEXTFLIP.lsp](autolisp/commands/TEXTFLIP.lsp#L39) | Toggle the upside-down flag on selected single-line TEXT. A second run toggles it back. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-textflip) · [Watch](visuals/TEXTFLIP/) |
| [QUICKMASK.lsp](autolisp/commands/QUICKMASK.lsp#L211) | Apply a background mask to selected MTEXT and supported text-content multileaders. The multileader path uses ActiveX and checks the fill property after writing. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-quickmask) · [qm:mask-mleader](autolisp/commands/QUICKMASK.lsp#L115) · [Watch](visuals/QUICKMASK/) |
| [MTFIT.lsp](autolisp/commands/MTFIT.lsp#L202) | Recalculate the width of selected MTEXT boxes from their contents. For masked text the helper also applies the configured mask offset. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mtfit) · [mtf:process](autolisp/commands/MTFIT.lsp#L181) · [Watch](visuals/MTFIT/) |
| [T2M.lsp](autolisp/commands/T2M.lsp#L67) | Replace selected TEXT with MTEXT at its alignment anchor and apply a background mask. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-t2m) · [Watch](visuals/T2M/) |
| [TXTMRG.lsp](autolisp/commands/TXTMRG.lsp#L677) | Combine supported text and multileader content as lines of one new MTEXT object. Pick its insertion point or request rotation. Successful placement consumes the source objects. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-txtmrg) · [Watch](visuals/TXTMRG/) |
| [TXTMRGROT.lsp](autolisp/commands/TXTMRGROT.lsp#L675) | Merge the source text into one new MTEXT object with the rotation prompts enabled from the start. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-txtmrgrot) · [Watch](visuals/TXTMRGROT/) |
| [UNWRAPTEXT.lsp](autolisp/commands/UNWRAPTEXT.lsp#L248) | Remove line breaks in selected MTEXT and refit its box to the resulting single line. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-unwraptext) · [Watch](visuals/UNWRAPTEXT/) |
| [ATT2M.lsp](autolisp/commands/ATT2M.lsp#L248) | Copy block attribute values into new MTEXT. Place one result interactively or use the attribute positions for multiple values. The source block remains. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-att2m) · [Watch](visuals/ATT2M/) |
| [MTEXT2MLEADER.lsp](autolisp/commands/MTEXT2MLEADER.lsp#L648) | Combine text from up to three source objects in a new multileader. Place the callout before the command removes the picked text. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mtext2mleader) · [Watch](visuals/MTEXT2MLEADER/) |
| [TXT2DIM.lsp](autolisp/commands/TXT2DIM.lsp#L17) | Write text from one or more selected TEXT or MTEXT objects into the override of a picked dimension and remove the sources. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-txt2dim) · [Watch](visuals/TXT2DIM/) |
| [CAPP.lsp](autolisp/commands/CAPP.lsp#L176) | Append readable content from a source object to a target and remove the source after the write. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-capp) · [Watch](visuals/CAPP/) |
| [CREP.lsp](autolisp/commands/CREP.lsp#L176) | Copy a source object's text into a picked target object. Use it when one existing annotation already has the wording another should carry. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-crep) · [Watch](visuals/CREP/) |
| [TXTLIST.lsp](autolisp/commands/TXTLIST.lsp#L111) | Print the text and layer of selected TEXT, MTEXT and multileaders in the CAD console. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-txtlist) · [Watch](visuals/TXTLIST/) |
| [PSFR.lsp](autolisp/commands/PSFR.lsp#L153) | Search and replace TEXT and MTEXT on paper layouts across open drawings, then rescan. A wildcard match replaces the whole string. A literal search replaces matching substrings. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-psfr) · [psfr:process-doc-layouts](autolisp/commands/PSFR.lsp#L92) · [Watch](visuals/PSFR/) |

## Find text, blocks and arrays

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [BQSEL.lsp](autolisp/commands/BQSEL.lsp#L208) | Match inserted blocks by effective name using a preselected example or names picked from a frequency list. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bqsel) · [Watch](visuals/BQSEL/) |
| [BQSELA.lsp](autolisp/commands/BQSELA.lsp#L65) | Select named block inserts on eligible visible layers drawing-wide, excluding xrefs. No name-picking prompt. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bqsela) · [Watch](visuals/BQSELA/) |
| [BDQSEL.lsp](autolisp/commands/BDQSEL.lsp#L220) | Match inserted blocks by effective name and visibility state using preselected instances or a numbered name/state list. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bdqsel) · [Watch](visuals/BDQSEL/) |
| [ARRAYQSELECT.lsp](autolisp/commands/ARRAYQSELECT.lsp#L106) | Select eligible associative-array references on visible layers. The selection identifies the array references. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-arrayqselect) · [Watch](visuals/ARRAYQSELECT/) |
| [TQSEL.lsp](autolisp/commands/TQSEL.lsp#L44) | Select TEXT and MTEXT from a preselection or a drawing search, with a model-only or all-spaces choice. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-tqsel) · [Watch](visuals/TQSEL/) |
| [TQSELA.lsp](autolisp/commands/TQSELA.lsp#L16) | Select TEXT and MTEXT in all spaces without a scope prompt. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-tqsela) · [Watch](visuals/TQSELA/) |
| [ANNOSEL.lsp](autolisp/commands/ANNOSEL.lsp#L45) | Select TEXT, MTEXT, multileaders and dimensions from the preselection or drawing. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-annosel) · [Watch](visuals/ANNOSEL/) |
| [ANNOSELA.lsp](autolisp/commands/ANNOSELA.lsp#L17) | Select those four annotation types drawing-wide, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-annosela) · [Watch](visuals/ANNOSELA/) |
| [ANNOBSEL.lsp](autolisp/commands/ANNOBSEL.lsp#L110) | Include annotation entities and block references with attributes or text in the definition. Exclude xrefs. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-annobsel) · [Watch](visuals/ANNOBSEL/) |
| [DQSEL.lsp](autolisp/commands/DQSEL.lsp#L84) | Select dimensions, optionally filtering linear and aligned dimensions by a measurement value, range or limit. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dqsel) · [Watch](visuals/DQSEL/) |
| [DQSELA.lsp](autolisp/commands/DQSELA.lsp#L44) | Select eligible dimensions drawing-wide without the measurement prompt. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dqsela) · [Watch](visuals/DQSELA/) |
| [FINDSEL.lsp](autolisp/commands/FINDSEL.lsp#L171) | Select annotation, attribute definitions and attributed inserts whose text matches the supplied wildcard pattern. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-findsel) · [Watch](visuals/FINDSEL/) |
| [FQS.lsp](autolisp/commands/FQS.lsp#L243) | Find annotation and text-bearing blocks by wildcard and zoom to the matches. A plain search term uses contains matching. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-fqs) · [Watch](visuals/FQS/) |

## Select linework, hatch or assigned properties

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [GEOQSEL.lsp](autolisp/commands/GEOQSEL.lsp#L56) | Select LINE, ARC, LWPOLYLINE and POLYLINE from the preselection, or search the drawing if there is no preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-geoqsel) · [Watch](visuals/GEOQSEL/) |
| [GEOQSELA.lsp](autolisp/commands/GEOQSELA.lsp#L26) | Select those four geometry types across the drawing, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-geoqsela) · [Watch](visuals/GEOQSELA/) |
| [LINQSEL.lsp](autolisp/commands/LINQSEL.lsp#L56) | Keep LINE entities from a preselection, or search the drawing for LINE. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-linqsel) · [Watch](visuals/LINQSEL/) |
| [LINQSELA.lsp](autolisp/commands/LINQSELA.lsp#L26) | Select LINE entities drawing-wide, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-linqsela) · [Watch](visuals/LINQSELA/) |
| [ARCQSEL.lsp](autolisp/commands/ARCQSEL.lsp#L55) | Keep ARC entities from a preselection, or search the drawing for ARC. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-arcqsel) · [Watch](visuals/ARCQSEL/) |
| [ARCQSELA.lsp](autolisp/commands/ARCQSELA.lsp#L26) | Select ARC entities drawing-wide, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-arcqsela) · [Watch](visuals/ARCQSELA/) |
| [PLQSEL.lsp](autolisp/commands/PLQSEL.lsp#L55) | Keep LWPOLYLINE and POLYLINE from a preselection, or search the drawing. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-plqsel) · [Watch](visuals/PLQSEL/) |
| [PLQSELA.lsp](autolisp/commands/PLQSELA.lsp#L26) | Select both polyline types drawing-wide, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-plqsela) · [Watch](visuals/PLQSELA/) |
| [LENGTHQUICKSELECT.lsp](autolisp/commands/LENGTHQUICKSELECT.lsp#L75) | Select lines or polylines by measured length. Use the single-value tolerance of 5%, a range or a one-sided limit. The layer filter skips frozen, locked and xref layers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lengthquickselect) · [Watch](visuals/LENGTHQUICKSELECT/) |
| [WQSEL.lsp](autolisp/commands/WQSEL.lsp#L37) | Select polylines with positive constant width, optionally restricting the selection to one width or a range. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-wqsel) · [Watch](visuals/WQSEL/) |
| [HQSEL.lsp](autolisp/commands/HQSEL.lsp#L44) | Keep HATCH entities from the preselection, or search the drawing for hatches. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-hqsel) · [Watch](visuals/HQSEL/) |
| [HQSELA.lsp](autolisp/commands/HQSELA.lsp#L15) | Select HATCH entities drawing-wide, ignoring preselection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-hqsela) · [Watch](visuals/HQSELA/) |
| [HPQSEL.lsp](autolisp/commands/HPQSEL.lsp#L113) | List hatch patterns found in the drawing and select hatches using the chosen patterns on eligible layers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-hpqsel) · [Watch](visuals/HPQSEL/) |
| [HSOLQSEL.lsp](autolisp/commands/HSOLQSEL.lsp#L51) | Select solid-fill hatches on eligible visible layers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-hsolqsel) · [Watch](visuals/HSOLQSEL/) |
| [SELECTBYCOLOR.lsp](autolisp/commands/SELECTBYCOLOR.lsp#L45) | Select objects on visible layers by indexed color 1–254. NONBYLAYER finds explicit group 62 overrides, including ByBlock. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-selectbycolor) · [Watch](visuals/SELECTBYCOLOR/) |
| [SELECTSIMILARBYCOLOR.lsp](autolisp/commands/SELECTSIMILARBYCOLOR.lsp#L32) | Pick an object with an explicit DXF group 62 value, including ByBlock, to select visible-layer matches. A ByLayer pick ends the command. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-selectsimilarbycolor) · [Watch](visuals/SELECTSIMILARBYCOLOR/) |
| [SELECTBYLINETYPE.lsp](autolisp/commands/SELECTBYLINETYPE.lsp#L174) | List and select by resolved linetype, optionally excluding chosen entries. The routine reads the layer linetype for ByLayer and maps ByBlock to CONTINUOUS. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-selectbylinetype) · [lt:collect](autolisp/commands/SELECTBYLINETYPE.lsp#L129) · [Watch](visuals/SELECTBYLINETYPE/) |
| [TYLSEL.lsp](autolisp/commands/TYLSEL.lsp#L132) | Select objects by type and layer together. Pick a seed object or choose the type and matching layers from lists. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-tylsel) · [Watch](visuals/TYLSEL/) |
| [LQSEL.lsp](autolisp/commands/LQSEL.lsp#L167) | Select objects on the layers represented by a preselection or chosen from a layer list. Optionally zoom to the result. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lqsel) · [Watch](visuals/LQSEL/) |
| [LQSELA.lsp](autolisp/commands/LQSELA.lsp#L60) | Select objects across eligible visible, selectable layers without choosing individual layers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lqsela) · [Watch](visuals/LQSELA/) |
| [ENTDUMP.lsp](autolisp/commands/ENTDUMP.lsp#L400) | Pick entities and print their stored DXF data and supported geometry or annotation properties in the CAD console. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-entdump) · [Watch](visuals/ENTDUMP/) |

## Transfer objects or revise layer settings

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [LAYCB.lsp](autolisp/commands/LAYCB.lsp#L141) | Copy objects on chosen layers to the clipboard using COPYBASE at the drawing origin. Paste into a second drawing with the same base point. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-laycb) · [es:laycb-run](autolisp/commands/LAYCB.lsp#L123) · [Watch](visuals/LAYCB/) |
| [FLAYRENAME.lsp](autolisp/commands/FLAYRENAME.lsp#L251) | Preview and confirm find/replace or removal in selected layer names before renaming them. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-flayrename) · [Watch](visuals/FLAYRENAME/) |
| [LCAPS.lsp](autolisp/commands/LCAPS.lsp#L43) | Uppercase eligible drawing layer names, excluding xref-dependent layers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-lcaps) · [Watch](visuals/LCAPS/) |
| [FLAYFREEZE.lsp](autolisp/commands/FLAYFREEZE.lsp#L275) | Freeze layers selected by objects, patterns or the layer picker. Skip the current layer. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-flayfreeze) · [Watch](visuals/FLAYFREEZE/) |
| [FLAYTHAW.lsp](autolisp/commands/FLAYTHAW.lsp#L265) | Thaw the chosen layers using the layer command. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-flaythaw) · [Watch](visuals/FLAYTHAW/) |
| [VPLAYFRZ.lsp](autolisp/commands/VPLAYFRZ.lsp#L270) | Pass the chosen layers to VPLAYER Freeze with the All viewports option. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vplayfrz) · [Watch](visuals/VPLAYFRZ/) |
| [VPLAYTHW.lsp](autolisp/commands/VPLAYTHW.lsp#L232) | Pass the chosen layers to VPLAYER Thaw with the All viewports option. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vplaythw) · [Watch](visuals/VPLAYTHW/) |
| [VPLAYTHAWALL.lsp](autolisp/commands/VPLAYTHAWALL.lsp#L34) | Run VPLAYER Thaw for every layer with the All viewports option. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vplaythawall) · [Watch](visuals/VPLAYTHAWALL/) |
| [NOPLOTLAYFRZ.lsp](autolisp/commands/NOPLOTLAYFRZ.lsp#L181) | Use configured layer-name patterns to mark layers nonplottable and freeze the freeze group. The no-plot-only group keeps its freeze state. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-noplotlayfrz) · [Watch](visuals/NOPLOTLAYFRZ/) |

## Split, join or simplify linework

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [BRKALL.lsp](autolisp/commands/BRKALL.lsp#L85) | Find intersections among selected supported curves and break them at the intersection points. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-brkall) · [Watch](visuals/BRKALL/) |
| [BRKSPINE.lsp](autolisp/commands/BRKSPINE.lsp#L96) | Use intersections in the selection to break linework while preserving the longest object as an unbroken spine. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-brkspine) · [Watch](visuals/BRKSPINE/) |
| [BAC.lsp](autolisp/commands/BAC.lsp#L451) | Split lightweight polylines at vertices meeting the tight-corner threshold of 91 degrees or less. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bac) · [Watch](visuals/BAC/) |
| [BRKATANGLES.lsp](autolisp/commands/BRKATANGLES.lsp#L486) | Split selected lightweight polylines at corners using an adjustable angle threshold, initially 150 degrees. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-brkatangles) · [Watch](visuals/BRKATANGLES/) |
| [CURVEBREAK.lsp](autolisp/commands/CURVEBREAK.lsp#L284) | Split lightweight polylines where straight and curved runs meet. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-curvebreak) · [Watch](visuals/CURVEBREAK/) |
| [SUPERBREAK.lsp](autolisp/commands/SUPERBREAK.lsp#L542) | Run the corner-threshold split, then break supported objects at intersections in the selection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-superbreak) · [Watch](visuals/SUPERBREAK/) |
| [PLSPLIT.lsp](autolisp/commands/PLSPLIT.lsp#L260) | Replace selected lightweight polylines with individual polyline segments at each vertex, carrying the segment bulges. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-plsplit) · [Watch](visuals/PLSPLIT/) |
| [PLNSPLIT.lsp](autolisp/commands/PLNSPLIT.lsp#L327) | Split at vertices whose two adjacent distances exceed the configured threshold, initially 40 drawing units. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-plnsplit) · [Watch](visuals/PLNSPLIT/) |
| [PLDIVIDE.lsp](autolisp/commands/PLDIVIDE.lsp#L106) | Replace a straight two-vertex polyline with the requested number of equal pieces. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-pldivide) · [Watch](visuals/PLDIVIDE/) |
| [MPJ.lsp](autolisp/commands/MPJ.lsp#L192) | Group connected endpoints and join each chain of eligible lines, arcs and polylines using PEDIT. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mpj) · [Watch](visuals/MPJ/) |
| [MPJC.lsp](autolisp/commands/MPJC.lsp#L354) | Join eligible polyline chains through sufficiently flat junctions using the 150-degree threshold. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mpjc) · [Watch](visuals/MPJC/) |
| [MPM.lsp](autolisp/commands/MPM.lsp#L25) | Convert selected lines and arcs individually into polylines with PEDIT. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-mpm) · [Watch](visuals/MPM/) |
| [JOINRIGHTANGLES.lsp](autolisp/commands/JOINRIGHTANGLES.lsp#L373) | Join eligible open polylines at near-right-angle endpoint connections within the configured angular tolerance. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-joinrightangles) · [Watch](visuals/JOINRIGHTANGLES/) |
| [SHARPCORNERS.lsp](autolisp/commands/SHARPCORNERS.lsp#L275) | Replace qualifying curved corners between straight runs with sharp intersections according to the configured radius limits. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-sharpcorners) · [Watch](visuals/SHARPCORNERS/) |
| [CURVETOSTRAIGHT.lsp](autolisp/commands/CURVETOSTRAIGHT.lsp#L121) | Pick a polyline near a curved segment to straighten that segment. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-curvetostraight) · [Watch](visuals/CURVETOSTRAIGHT/) |
| [NEWLENGTH.lsp](autolisp/commands/NEWLENGTH.lsp#L90) | Change straight two-vertex polyline lengths while keeping each midpoint fixed. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-newlength) · [Watch](visuals/NEWLENGTH/) |
| [CHORD.lsp](autolisp/commands/CHORD.lsp#L17) | Replace each eligible open polyline with a straight polyline joining its original endpoints. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-chord) · [Watch](visuals/CHORD/) |

## Construct plan geometry

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [MIDPOINTCONNECT.lsp](autolisp/commands/MIDPOINTCONNECT.lsp#L66) | Draw a polyline through the midpoints of selected open two-vertex polylines, ordered by current UCS X. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-midpointconnect) · [Watch](visuals/MIDPOINTCONNECT/) |
| [RNDCAP.lsp](autolisp/commands/RNDCAP.lsp#L147) | Join the selected open ends of two line or polyline objects with a semicircular cap in a replacement polyline. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rndcap) · [Watch](visuals/RNDCAP/) |
| [TWINOFFSET.lsp](autolisp/commands/TWINOFFSET.lsp#L135) | Draw parallel lines at configured offsets from a two-point baseline or preselected lines. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-twinoffset) · [Watch](visuals/TWINOFFSET/) |
| [BOXBOUND.lsp](autolisp/commands/BOXBOUND.lsp#L222) | Draw a rectangular boundary from the selection extents and the requested outward offset. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-boxbound) · [Watch](visuals/BOXBOUND/) |
| [COPYINPLACE.lsp](autolisp/commands/COPYINPLACE.lsp#L17) | Copy a selection at the same coordinates, move the copies to the current layer and bring them to the front. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-copyinplace) · [Watch](visuals/COPYINPLACE/) |
| [PLOUTLINE.lsp](autolisp/commands/PLOUTLINE.lsp#L94) | Replace eligible wide polylines with boundary geometry based on their width. Open paths get square caps and closed paths yield inner and outer outlines. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-ploutline) · [Watch](visuals/PLOUTLINE/) |
| [GDL.lsp](autolisp/commands/GDL.lsp#L246) | Place perpendicular lines at configured offsets from picked baseline points, with optional point markers. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-gdl) · [Watch](visuals/GDL/) |
| [GORE.lsp](autolisp/commands/GORE.lsp#L261) | Place diagonal marks at configured spacing along a two-point baseline, optionally extending their ends to boundaries. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-gore) · [Watch](visuals/GORE/) |
| [PLDASH.lsp](autolisp/commands/PLDASH.lsp#L98) | Replace a selected polyline with separate dash geometry using the configured dash and gap lengths centered along the run. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-pldash) · [Watch](visuals/PLDASH/) |
| [DWY.lsp](autolisp/commands/DWY.lsp#L102) | Find eligible pairs of parallel edge lines by direction and spacing, then draw an X between opposing corners. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dwy) · [Watch](visuals/DWY/) |
| [RCURVE.lsp](autolisp/commands/RCURVE.lsp#L17) | Pick start and end points. Use the current UCS X direction for the entry tangent, calculate two equal-radius arcs and attempt a PEDIT join. Check the join message and resulting entity. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rcurve) · [Watch](visuals/RCURVE/) |

## Build or revise a block definition

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [BLKZERO.lsp](autolisp/commands/BLKZERO.lsp#L61) | Create a named or automatically named block at a picked base. Put its contents and inserted reference on layer 0 and set definition entities to ByBlock color and ByLayer lineweight. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blkzero) · [blkzero:force-byblock](autolisp/commands/BLKZERO.lsp#L40) · [Watch](visuals/BLKZERO/) |
| [EZBLKZERO.lsp](autolisp/commands/EZBLKZERO.lsp#L417) | Build a layer-0 block with an automatically chosen base using geometry such as circle centers, outline corners or a point near the center. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-ezblkzero) · [Watch](visuals/EZBLKZERO/) |
| [BN0.lsp](autolisp/commands/BN0.lsp#L53) | Create a block and place its reference on layer 0. Contents keep their original layers and colors. The helper sets definition entity lineweights to ByLayer. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-bn0) · [bn0:force-bylayer](autolisp/commands/BN0.lsp#L39) · [Watch](visuals/BN0/) |
| [DYNROTBLOCK.lsp](autolisp/commands/DYNROTBLOCK.lsp#L113) | Create and insert a block, open it in BEDIT, issue BPARAMETER Rotation and BACTIONTOOL Rotate for the selected geometry, then save and close the definition. Test the resulting grip in the target AutoCAD version. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dynrotblock) · [ee:cmd-dynrotblock](autolisp/commands/DYNROTBLOCK.lsp#L32) · [Watch](visuals/DYNROTBLOCK/) |
| [COLBBB.lsp](autolisp/commands/COLBBB.lsp#L16) | Set the color of entities in the picked block definition to ByBlock and regenerate the drawing. Other references to that definition can change appearance. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-colbbb) · [Watch](visuals/COLBBB/) |
| [CB.lsp](autolisp/commands/CB.lsp#L133) | Copy a selected block reference with a separately named definition, so the copy can be edited independently. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-cb) · [Watch](visuals/CB/) |
| [RB.lsp](autolisp/commands/RB.lsp#L133) | Give the selected reference a separately named definition in place. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-rb) · [Watch](visuals/RB/) |
| [BLKXP.lsp](autolisp/commands/BLKXP.lsp#L215) | Explode selected blocks recursively, remove outline curves and change supported hatches to solid fills. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blkxp) · [Watch](visuals/BLKXP/) |
| [BLKMRG.lsp](autolisp/commands/BLKMRG.lsp#L28) | Combine multiple block references into a new named block. Choose Copy to retain the originals or Replace to consume them. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blkmrg) · [Watch](visuals/BLKMRG/) |
| [BLOCKCAPS.lsp](autolisp/commands/BLOCKCAPS.lsp#L16) | Uppercase eligible block definition names. Skip xrefs, layouts and anonymous names. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blockcaps) · [Watch](visuals/BLOCKCAPS/) |

## Annotate a dimension or measure quantities

| AutoLISP source | What the command does | Guide and implementation |
| --- | --- | --- |
| [RADTAG.lsp](autolisp/commands/RADTAG.lsp#L409) | Label radii on selected arcs and curved polyline segments using the filters and placement settings in RADCFG. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-radtag) · [Watch](visuals/RADTAG/) |
| [RADPICK.lsp](autolisp/commands/RADPICK.lsp#L353) | Place one radius label on a picked arc or curved polyline segment, bypassing the batch radius filters. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-radpick) · [Watch](visuals/RADPICK/) |
| [XRADPICK.lsp](autolisp/commands/XRADPICK.lsp#L375) | Place a radius label from a top-level arc or a nested arc or polyline arc segment in a block or xref. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xradpick) · [Watch](visuals/XRADPICK/) |
| [RADLEN.lsp](autolisp/commands/RADLEN.lsp#L74) | Report arc segment lengths from a selection to help set a length cutoff for radius labeling. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-radlen) · [Watch](visuals/RADLEN/) |
| [RADTICK.lsp](autolisp/commands/RADTICK.lsp#L130) | Create perpendicular tick marks at the ends of arc segments in the selection. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-radtick) · [Watch](visuals/RADTICK/) |
| [DCOMBO.lsp](autolisp/commands/DCOMBO.lsp#L47) | Place aligned dimensions on the side picked. The taper option evaluates the measured ratio for a text override. If its DIM-ARROW block exists, the command also inserts endpoint arrows. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dcombo) · [Watch](visuals/DCOMBO/) |
| [DTAPER.lsp](autolisp/commands/DTAPER.lsp#L62) | Enter taper-dimension mode directly. The ratio threshold determines whether the command applies a taper text override. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-dtaper) · [Watch](visuals/DTAPER/) |
| [QTYBASE.lsp](autolisp/commands/QTYBASE.lsp#L1371) | Collect raw drawing quantities and export an Excel-readable workbook with layer/type totals, including measured geometry and block attributes or states where supported. | [SDS](https://streetdesignstudio.github.io/cad/autolisp/#cmd-qtybase) · [qtb:run](autolisp/commands/QTYBASE.lsp#L1082) · [Watch](visuals/QTYBASE/) |

[Package source, revision and license](autolisp/README.md) · [Companion Python tools and CAD probes](WORKFLOWS.md)
