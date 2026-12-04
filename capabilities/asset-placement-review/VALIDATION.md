# Validation record

**Release 0.3.0 · validated.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

The projection and earlier schema tests cover the known fit, failed holdout, duplicate checkpoint, generated panorama URL and coordinate order, imagery-to-field status separation and optional pyproj projection. The synthetic record and both CLI examples ran successfully. No real site was reviewed, no Claude-in-Chrome session was exercised, and no survey accuracy is asserted.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)


The end-to-end inventory example produced one GIS candidate, one field visit and one retirement review. Driver checks covered stale imagery, rejected camera positions, missing observations and the join back to work-order IDs. No external imagery was used to produce these observations.

The twelve tests also cover future imagery, blank evidence references, ticket metadata, an imagery check with no coverage or observed feature, and retention of a prior field visit's evidence ID and date in the crew CSV. The candidate GeoJSON includes the observation and basis. Its coordinate source and tie to the actual asset remain the reviewer's judgment.
