![Native rotation-grip lab technical header](media/header.png)

# Native rotation-grip lab

### Where it fits in a real job

| Trigger | Input, action and handoff |
| --- | --- |
| Turn a proposed rotatable symbol into a CAD library candidate | Specify the fixed anchor, moving arm and actual angle states. The agent generates the seed and the block author binds the native action. |
| A grip appears, but the wrong geometry moves | Compare the untouched reference with an exploded copy at two test states. Return the actual endpoints, effective name and failed state to the author. |
| Approve a revised dynamic family before distribution | Exercise the native grip, check the fixed base and save/reopen the DWG. Include at least two measured states in the library acceptance record. |


An AI can draw the arm at four angles. A CAD user needs one reference they can grab and rotate. This lab separates the seed geometry, the native parameter/action binding, and the measurement that proves the arm moved about the intended point.

```sh
python src/grip_lab.py build examples/arm.json arm.lsp
python src/grip_lab.py check examples/arm.json examples/witness.json 90
```

The second command checks a synthetic 90° observation against an 8-unit arm. It returns a match when the base and free endpoint are both within 0.000001 drawing units. It also accepts reversed LINE endpoint order. A 30° expectation for the same observed line fails.

For a project symbol, copy the example and set `name`, `length` and distinct `angles_degrees`. APPLOAD the generated file and run **GLSEED**. It inserts one horizontal LINE inside a static block at the origin. The command prints the block name, arm length and requested test angles. Those angles are check cases. To make the grip, bind the rotation parameter and action in desktop AutoCAD. [Block Editor procedure](references/native-authoring.md)

APPLOAD **GRIPREAD.lsp** to get both measurement commands. **GRIPREAD** reports native dynamic properties. **GLWITNESS** prints WCS XY endpoints from an exploded copy. Supply the independently recorded, original insertion point as `base` in the witness. Use a unit-scale, zero-rotation reference when measuring its internal grip angle. Rotating a static INSERT can produce the same endpoints. [Measurement commands](src/GRIPREAD.lsp)

The EASYEDIT command **DYNROTBLOCK** (alias **DRB**) takes selected drawing geometry, a new name, base and grip point. It creates and inserts the named block, opens BEDIT, and issues BPARAMETER Rotation and BACTIONTOOL Rotate for the block contents before BSAVE and BCLOSE. Test that command on a separate selection and verify its actual grip in the target Windows AutoCAD build. [DYNROTBLOCK command source](https://streetdesignstudio.github.io/downloads/autolisp/commands/DYNROTBLOCK.lsp)

The Python compiler and checker have no external packages. The COM property probe requires Windows AutoCAD. The animation is a diagram of the expected motion.

![Native rotation-grip lab illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/dynamic-grip-lab/)
