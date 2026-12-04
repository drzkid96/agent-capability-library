---
name: dxf-dwg-roundtrip
description: Convert DXF to binary DWG, check its version, decode it and review measured fidelity. Use for offline setup, round-trip tests or creating a DWG and readback evidence package.
---

# DXF to DWG round trip

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Inspect the source DXF and the input contract in references/toolchain.md. Record required target DWG version and any classes where fidelity matters.
2. Set up the converter and ezdxf. Reproduce examples/make_fixture.py before processing a user drawing. Run src/roundtrip.py with a new archive path.
3. Read the status, encoder messages, missing/added samples, unsupported classes, outside_comparison and decoder audit results. A clean audit can accompany a changed layer plot setting or a block insertion unit. Preserve originals on every route.
4. Extract the archive and check the DWG in the intended CAD product for layout plotting, annotation, xrefs, proxy objects and native grips whenever applicable. A same-library round trip cannot establish those properties.
5. Report the target revision, backend, comparison scope, warning text and native checks.


### Example assignment

Hand an AI-generated plan to a Windows CAD drafter. Bring the DXF and the required DWG revision. Return the native DWG plus decoded DXF and comparison report.
