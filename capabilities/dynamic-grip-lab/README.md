![Native rotation-grip lab technical header](media/header.png)

# Native rotation-grip lab

An AI can draw the arm at four angles. A CAD user needs one reference they can grab and rotate. This lab separates the seed geometry, the native parameter/action binding, and the measurement that proves the arm moved about the intended point.

```sh
python src/grip_lab.py build examples/arm.json arm.lsp
python src/grip_lab.py check examples/arm.json examples/witness.json 90
```

The second command checks a synthetic 90° observation against an 8-unit arm. It returns a match when the base and free endpoint are both within 0.000001 drawing units. It also accepts reversed LINE endpoint order. A 30° expectation for the same observed line fails.

APPLOAD the generated file, run **GLSEED**, then follow the [native Block Editor procedure](references/native-authoring.md). The generated definition begins as a static block. Binding the parameter and Rotate action in desktop AutoCAD is required to produce an interactive grip. [GRIPREAD.lsp](src/GRIPREAD.lsp) reports native dynamic property values. **GLWITNESS** prints the WCS endpoints of an exploded copy for an independent geometry check.

The Python compiler and checker have no external packages. The COM property probe requires Windows AutoCAD. The animation is a diagram of the expected motion.

![Native rotation-grip lab illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)

