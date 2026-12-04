# Validation record

**Release 0.1.0 · validated.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Seven tests cover the known fit, failed holdout, duplicate checkpoint, generated panorama URL and coordinate order, imagery-to-field status separation and optional pyproj projection. The synthetic record and both CLI examples ran successfully. No real site was reviewed, no Claude-in-Chrome session was exercised, and no survey accuracy is asserted.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)

