# Validation record

**Release 0.2.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Eleven Python tests exercise strings, escapes, comments, quotes, dotted pairs, truncated input, locations, protected bindings, direct-call argument counts, top-level progn definitions, missing project-prefixed helpers, rejected path traversal, output collisions and repeatable assembly. The shipped hello example produced revision `35de97426876d3dd`, matching the literal embedded in the load file. The source verifier also checked a combined rotation-seed, PLANARC and GRIPREAD build.

Native APPLOAD and command execution, LSPVERIFY inside CAD, graphical masks, TEXT alignment and Windows COM remain unverified. The build revision identifies the bundled source; CAD execution and entity readback supply the runtime evidence.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)
