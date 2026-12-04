# Validation record

**Release 0.1.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Three Python tests cover the known fixture, endpoint and degeneracy rejection, and independent reconstruction of both arc radii and tangents over 12 heading/offset combinations. The CAD source passed the portable static verifier. Native entity creation and persistence require AutoCAD acceptance.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)

