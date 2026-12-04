# CAD workflows

Choose the job you are doing. Each capability includes a sample input, a runnable command, a tested result and a handoff for the next person. **[Browse all 129 existing SDS LISP commands by task](SDS-COMMANDS.md).**

## Receive and issue drawings

| Start here when… | Capability | What you get |
| --- | --- | --- |
| Find missing attachments in an extracted transmittal. | [xref-handoff](capabilities/xref-handoff/README.md) | CSV of matched files, missing references and ambiguous candidates. |
| Deliver an interchange drawing in the recipient’s DWG version. | [dxf-dwg-roundtrip](capabilities/dxf-dwg-roundtrip/README.md) | Native DWG, decoded DXF, comparison report and encoder warnings. |
| Backcheck a changed plan sheet before plotting. | [viewport-plot-check](capabilities/viewport-plot-check/README.md) | Per-layout viewport counts, scale factors, lock flags and exceptions. |

## Process redlines

| Start here when… | Capability | What you get |
| --- | --- | --- |
| Convert review comments to a drafting work list. | [pdf-redline-queue](capabilities/pdf-redline-queue/README.md) | CSV with sheet labels, page positions and disposition fields. |
| Apply approved wording to specific sheet notes. | [text-redline-replay](capabilities/text-redline-replay/README.md) | A new DXF with only the approved plain-text replacements and a readback count. |

## Build or debug with AI

| Start here when… | Capability | What you get |
| --- | --- | --- |
| A LISP revision loads but a label moves, loses its mask or writes to the wrong drawing. | [autolisp-workbench](capabilities/autolisp-workbench/README.md) | A revisioned .lsp, diagnostics and an exact CAD reproduction. |
| Turn known dimensions or an approved sketch into editable concept geometry. | [ai-sketch-dxf](capabilities/ai-sketch-dxf/README.md) | Layered DXF in declared units and a list of stable object IDs. |
| Prove a proposed library grip moves the intended geometry. | [dynamic-grip-lab](capabilities/dynamic-grip-lab/README.md) | Generated rotation seed, native authoring steps and measured endpoint checks. |

## Design and measure linework

| Start here when… | Capability | What you get |
| --- | --- | --- |
| Set out a smooth offset between two parallel tangents. | [plan-curve-kernel](capabilities/plan-curve-kernel/README.md) | One editable reverse-curve polyline and an independent radius check. |
| Check the line item length, including arcs and polyline bulges. | [polyline-quantity-check](capabilities/polyline-quantity-check/README.md) | Per-object lengths or a by-layer total with unmeasured items counted. |

## Manage symbols and quantities

| Start here when… | Capability | What you get |
| --- | --- | --- |
| A shared symbol ignores the host layer color or has an odd insertion base. | [symbol-library-check](capabilities/symbol-library-check/README.md) | A definition/handle exception list for the block author. |
| Reconcile a component schedule to placed blocks and arrays. | [block-takeoff](capabilities/block-takeoff/README.md) | Counts grouped by block, layer and attribute with backcheck handles. |

## Prepare existing conditions

| Start here when… | Capability | What you get |
| --- | --- | --- |
| Resolve a missing sign, unreadable button, or possibly removed cabinet. | [asset-placement-review](capabilities/asset-placement-review/README.md) | Reviewed GIS candidate points, a field-visit list and a decision for every work-order item. |

## Four worked handoffs

**Consultant drawing → sheet issue.** Preserve the incoming DWG. Generate a DXF snapshot beside its host drawing and run the xref check on the handoff folder. Resolve ambiguous basenames with the sender. Inspect the floating viewports at the intended paper/model factor, plot the sheet, and compare the PDF visually with the approved plan. Run the transmittal check again after extracting the package as a recipient would.

**Reviewed PDF → drafter → backchecker.** Export the markup queue. A reviewer maps the intended edits to the current CAD objects and approves the text rows. The text-replay tool checks the exact drawing hash and handles, writes a new DXF and reads it back. The backchecker revisits the source PDF comments and closes each item. Sheet-local page coordinates alone cannot select a CAD entity.

**AI concept → editable CAD → DWG.** Give the agent known dimensions, units and a local working rectangle. Compile the proposed sketch JSON and review its three objects in DXF. Run the DWG round trip on that output. The worked R2018 example preserved all three SKETCH_ID values and measured records. The writer emitted object-handle warnings, which remain visible in the report. The receiving drafter checks appearance in native CAD before issue.

**Existing-conditions gap → inventory editor and field crew.** Give the reviewer an asset ID or a concrete search question and an approach. Open Maps and Street View from the work-order queue. Record what can be identified and how the asset position was obtained. Return a GIS candidate for a legible, positioned asset, a field trip for an obscured one, and a retirement recommendation only after a documented site visit.

The public kit contains independent examples and interchangeable file formats. Project delivery rules, quantities, maps, job records, client drawings and application-specific automation stay with their owners.
