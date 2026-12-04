# Validation record

**Release 0.2.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Six Python tests exercise generation, input validation, endpoint order, a displaced anchor, and a wrong or equivalent angle. The custom 12.5-unit PIVOT_ARM seed prints its 37° and −58° acceptance states. Synthetic observations at both angles matched, and the −58° witness failed when checked against 37°. The compiled seed and GRIPREAD passed the portable static checker.

Native action binding, dragging, BTESTBLOCK and save/reopen remain unverified. The shipped witness is synthetic. The independent DYNROTBLOCK command was reviewed in source. Its Windows AutoCAD prompt stream and resulting grip still require native execution.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)
