# Validation record

**Release 0.1.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Eight Python tests exercise strings, escapes, comments, quotes, dotted pairs, truncated input, locations, protected bindings, direct call arity, rejected path traversal, output collision and deterministic assembly. The sample build produced a revision that matched the literal embedded in the load file. Static scanning of the shipped .lsp sources passed. AutoCAD APPLOAD, native LSPVERIFY, graphical masks, TEXT anchor readback and Windows COM were not exercised here.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)

