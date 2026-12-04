# Choose a CAD workflow

[Watch the companion workflows](visuals/)

**Work inside AutoCAD** with the [129 AutoLISP command files](SDS-COMMANDS.md). **Work from files** with the companion programs below. Each row identifies what the software produces and where a person or CAD host takes over.

## Receive a drawing and prepare a sheet issue

| Job | What to run and what comes back | What to check before issue |
| --- | --- | --- |
| A recipient is missing a referenced drawing | [xref-handoff](capabilities/xref-handoff/README.md) reads one host DXF and the extracted delivery folder. Its CSV gives the saved path, attachment/overlay flag, matching files and ambiguities. | Repeat for nested hosts. The drafter selects the right file, repaths it if needed and opens the transmittal in CAD. |
| A consultant needs a particular binary DWG revision | [dxf-dwg-roundtrip](capabilities/dxf-dwg-roundtrip/README.md) sends a DXF to a converter, checks the DWG signature, decodes it and compares specified records. A retained packet contains the DWG, decoded DXF, tool messages and report. | Read the differences and scope. Check the issued drawing, plots, fonts, xrefs and custom objects in the receiving application. |
| A sheet has been panned, unlocked, or plotted at an unexpected scale | [viewport-plot-check](capabilities/viewport-plot-check/README.md) reads floating paper-space viewports from a DXF snapshot. Its CSV gives counts, handles, lock flags and paper-height/model-height ratios. | Compare the right view with its design scale or previous revision. A detail can legitimately use a different scale. Plot and inspect the sheet. |

## Return a marked-up plan to the drafting team

| Job | What to run and what comes back | What to check before issue |
| --- | --- | --- |
| A reviewer returned a PDF with electronic comments | [pdf-redline-queue](capabilities/pdf-redline-queue/README.md) reads supported annotation objects, page labels and sheet-local positions into a CSV. | Inspect each graphic. Handwritten or flattened marks can exist even on pages with zero annotation records. |
| Approved wording belongs on one sheet, with identical wording elsewhere | [text-redline-replay](capabilities/text-redline-replay/README.md) lists CAD text. A reviewer supplies the approved handle, owner, old text and new text for the exact DXF revision. The program writes a new DXF and reads the changed objects back. | Reviewers match PDF comments to entities and approve the edits. Use a native CAD edit for unsupported formatting, fields or drawing features. |

## Develop commands, geometry and symbols with an agent

| Job | What to run and what comes back | What to check before issue |
| --- | --- | --- |
| A revised LISP fails to load or behaves like last week's build | [autolisp-workbench](capabilities/autolisp-workbench/README.md) checks source and assembles an ordered manifest into one .lsp with a revision banner. [LISPY](autolisp/commands/LISPY.lsp) loads recently modified files in the operator's CAD session. | Match the banner to the build and run the actual failing command. Use the TEXT, MTEXT and ActiveX probes on a representative object. |
| A dimensioned sketch needs editable concept linework | [ai-sketch-dxf](capabilities/ai-sketch-dxf/README.md) takes explicit JSON coordinates, bounds and units and emits LINE, CIRCLE and straight-segment LWPOLYLINE entities with source IDs. | A person or agent transcribes the dimensions first. Check units, geometry and placement against the sketch before merging. |
| A symbol needs a rotation grip | The original [DYNROTBLOCK.lsp](autolisp/commands/DYNROTBLOCK.lsp) issues native Block Editor authoring commands. The [dynamic-grip-lab](capabilities/dynamic-grip-lab/README.md) generates a static one-arm seed and checks measured endpoints for a rotation exercise. | Bind the native action, drag the grip, measure the result, then save and reopen the DWG. The lab's synthetic witness exercises the checker. |
| A detail needs a reverse curve between parallel tangents | [RCURVE.lsp](autolisp/commands/RCURVE.lsp) creates two arcs and attempts to join them. The companion [plan-curve-kernel](capabilities/plan-curve-kernel/README.md) computes vertices and signed bulges. Its PLANARC command writes one polyline directly. | Check coordinate frame, endpoints, radius and tangent direction in the target CAD host. |

## Check quantities and shared symbols

| Job | What to run and what comes back | What to check before issue |
| --- | --- | --- |
| Reconcile a symbol schedule | [block-takeoff](capabilities/block-takeoff/README.md) counts direct INSERTs in one named layout. MINSERT rows × columns count as placements. The CSV retains each contributing reference handle. | Decide which layouts and block states belong in the schedule. Nested components and associative arrays need a separate count. |
| A linear takeoff looks short on curves | [polyline-quantity-check](capabilities/polyline-quantity-check/README.md) measures model-space LINE, ARC and LWPOLYLINE on specified layers, including bulged and closing segments. | Check the units and unmeasured entities. A geometric length still needs a pay-item rule before it becomes a bid quantity. |
| A library block inherits the wrong color or has a surprising base | [symbol-library-check](capabilities/symbol-library-check/README.md) walks the named definition and its children in a DXF snapshot. It reports the base point and flags fixed entity properties. | Decide which properties were intentional. Insert and plot a test reference on the intended host layer. |

## Resolve an existing-conditions inventory question

| Job | What to run and what comes back | What to check before issue |
| --- | --- | --- |
| A sign, pushbutton or cabinet needs to be found or confirmed before a basemap edit | [asset-placement-review](capabilities/asset-placement-review/README.md) turns work orders into a Maps and Street View review queue. A reviewer supplies observations. The script returns candidate GIS points, field visits and decisions keyed to the tickets. | The reviewer inspects imagery or visits the site. Record the actual asset position. A documented absence on a site visit goes to the inventory owner for retirement review. |

## Three examples that connect the steps

**Missing drawing before issue.** Extract the transmittal into a fresh folder. Place a DXF snapshot beside its matching host DWG and run the xref report against that folder. If two candidate files are named base.dwg, the sender identifies the right one. After repairing the path, reload the reference in CAD and recheck the extracted delivery.

**PDF comment to completed text edit.** A note appears on a layout and in model space. The markup queue identifies the sheet and the comment. The drafter locates the intended CAD text, records its handle and approves the replacement. Replay that row on the matching snapshot, reopen the result, and check the original markup against the sheet.

**Inventory gap to field visit.** An image shows a pole but a parked vehicle hides the pushbutton. Record the approach and obstruction, leave the asset position unconfirmed and give the ticket to the field crew. A confirmed, independently positioned asset can go to the GIS editor as a candidate feature.
