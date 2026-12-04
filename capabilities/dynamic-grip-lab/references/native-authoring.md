# Bind and exercise a real rotation grip

Use full desktop AutoCAD with Block Editor. GRIPREAD requires Windows ActiveX. The Python compiler creates a LISP seed defining one original line, one block definition, and one reference. Native authoring completes the parameter/action graph. The illustrated animation shows the expected geometry. Native acceptance remains open until someone performs this procedure.

1. In a blank World XY drawing, APPLOAD the generated seed and run GLSEED once. Its banner names the block, arm length and test angles from your spec. Use BEDIT on that name and check its LINE runs from (0,0) to (length,0). The shipped example uses SAMPLE_ARM and length 8. The seed uses a unit-scale reference with insertion and block origin at zero.
2. In Block Authoring Palettes → Parameters, choose **Rotation** (BPARAMETER). Use (0,0) for the base, the positive X-axis for the initial direction, and place its label clear of the line. Set the parameter to show one grip. Leave a usable distance between the base and the grip.
3. In Actions, choose **Rotate** (BACTIONTOOL). Select the rotation parameter and any requested associated parameter point. For the action selection, choose the LINE only. Pick away from the base glyph if AutoCAD selects the wrong object. Inspect for an unassociated-action warning. BSAVE, then BCLOSE.
4. Drag the inserted reference after BCLOSE. To use BTESTBLOCK, run it from inside Block Editor before closing. Set at least two angles from your spec. The shipped example lists 0°, 30°, 90° and −45°. Confirm which endpoint moves and that the original base and length stay fixed. APPLOAD src/GRIPREAD.lsp, run GRIPREAD on the reference, and record its effective name and parameter values.
5. Write down the original insertion point in WCS. EXPLODE a copy of the reference in the same location and run GLWITNESS on its LINE. Use the original insertion for `base` and the two printed endpoints for `start` and `end`. Run the Python checker with your spec, witness and matching angle. Repeat with a second state. Keep the INSERT on World XY at unit scale with rotation zero so the internal grip angle maps directly to WCS.
6. Save the drawing as DWG, close, reopen, and repeat the grip motion and property read on the surviving native reference. A full acceptance record contains the CAD product/build, the two measured states and the post-reopen result.

### What a second family needs

| Family | Seed and action membership | Native acceptance |
| --- | --- | --- |
| Linear stretch | Identify the fixed endpoint, stretch frame, and the vertices crossing it. Include unaffected geometry outside the frame. | Check two lengths. Fixed vertices stay put and selected vertices move by the commanded delta. |
| Flip | Define the mirror line and the objects that belong to the action. | Flip twice. Geometry returns to its start and labels face the intended direction. |
| Visibility | List the objects visible in each state and give the states stable names. | Switch every state, save and reopen. Check visible entity membership in each state. |
| Lookup | Specify legal input combinations, property names, units and custom behavior. | Check one exact row and one intermediate value. Record how the native UI represents each. |

The shipped compiler and endpoint checker implement the rotation exercise. The other rows describe acceptance criteria for future families. Generating a static variant for every state does not create the native grip. Reading IsDynamicBlock or listing a property alone cannot prove its action affects the intended geometry.

