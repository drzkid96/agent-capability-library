# Validation record

**Release 0.1.1 · validated.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Five Python tests cover changed geometry, duplicated entities, unsupported classes, changed drawing defaults and the native packet. The canonical fixture was encoded and read back with GNU LibreDWG 0.15 from a fresh source build. All six requested signatures matched, with zero missing or added measured records, zero unmeasured classes and zero decoded audit errors/fixes. A separate libdxfrw decoder recovered all five model-space objects and all three XY/bulge vertices at each revision. The encoder reported handle warnings; full object-graph fidelity is unverified. A SPLINE fixture returned review-required. The ODA adapter, AutoCAD open/save, visual plotting, proxy classes, xref resolution and dynamic actions were not tested.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)


The AI sketch example was compiled to DXF, converted to R2018 DWG, decoded, and compared. Units, all three source IDs and all other measured fields matched; both audit counts were zero. The encoder issued object-handle warnings.
