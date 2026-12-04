---
name: autolisp-workbench
description: Build, check or debug an AutoLISP revision, especially reader errors, stale reloads, ActiveX ownership, MTEXT masks and justified text rotations.
---

# AutoLISP workbench

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Identify the smallest failing command, input entity, host version and coordinate frame. For entity problems open references/cad-notebook.md and run only the applicable probe.
2. Keep helpers in manifest order. Run python src/lspcheck.py --strict on the exact files. For helper namespaces supplied entirely by this bundle, use --local-prefix and the matching manifest local_prefixes. Pass the manifest and a new .lsp output path to src/build.py.
3. Recheck the bundled file and record the revision. In CAD, load it into a clean drawing and compare the printed revision. Follow references/catalog.md if the operator uses LISPY.
4. Test success, cancellation, early exit and the specific failing condition. Read back entity data and session state. Check appearance, then save and reopen where persistence matters.
5. Return the source, revision, reproducible example, diagnostics and separate native observations. State exactly which host checks were performed.


### Example assignment

A redline routine works in one drawing but rotates justified notes in another. Bring one centered TEXT, one MTEXT, one rotated UCS and the bad command. Run AWINSPECT and AWTEXTANGLE; return a before/after anchor and direction to the developer.
