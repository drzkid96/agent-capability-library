---
name: dynamic-grip-lab
description: Build a synthetic rotation-block seed and distinguish native dynamic behavior from static previews. Use for AI-generated block authoring, property inspection and geometric acceptance.
---

# Native rotation-grip lab

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Read the requested parameter, affected entities and fixed geometry. For this lab use a single planar rotation arm. Set name, length and distinct test angles in the example spec.
2. Generate a new load file with src/grip_lab.py build. APPLOAD the generated file and run GLSEED. Use the name, length and angles from your spec during the native binding procedure in references/native-authoring.md.
3. APPLOAD src/GRIPREAD.lsp. Exercise at least two internal grip states on a unit-scale, zero-rotation reference. Record EffectiveName and properties with GRIPREAD. Measure a copy with GLWITNESS, keeping the original insertion as the independent base.
4. Save, close, reopen and repeat on a surviving native reference. Preserve the original reference during destructive witness measurements.
5. Only claim native grip behavior when CAD evidence exists. Label simulated witnesses as synthetic.


### Example assignment

Turn a proposed rotatable symbol into a CAD library candidate. Specify the fixed anchor, moving arm and actual angle states. The agent generates the seed and the block author binds the native action.
