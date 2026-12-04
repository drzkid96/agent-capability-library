# Validation record

**Release 0.2.0 · validated.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Eleven Python tests exercise geometry, multiplicity, drawing defaults, line and text styles, layer plotting, block units and editability, transparency, MTEXT direction and spacing, sketch IDs, unsupported features and native packets. GNU LibreDWG 0.15 produced the requested six-byte signature at all six targets. Every decoded audit had zero errors and fixes.

| Target from the shipped R2000 fixture | Missing / added | Decoded SAMPLE_PIN allow-explode | Result |
| --- | --- | --- | --- |
| R2000, R2004 | 0 / 0 | 1 (source default) | Checked fields match |
| R2007, R2010, R2013, R2018 | 1 / 1 | 0 | Review required |

At each target a separate libdxfrw decoder recovered all five model-space entities and the three XY/bulge vertices. That second check covers these geometry observations only. The LibreDWG encoder emitted two missing-object-handle warnings per run. [Six-version matrix](examples/version-matrix.json)

Three isolated R2018-source fixtures exposed additional changes during R2018 readback with LibreDWG 0.15. A nonplot layer became plottable (0 → 1), a named block's insertion units changed from millimetres to unitless (4 → 0), and a LINE's raw transparency changed from 33554495 to 50331650. Each returned review-required with one missing and one added record, and a clean decoded audit. To reproduce the layer case, run the following Python in the package directory, then run `python src/roundtrip.py nonplot.dxf review.zip --version r2018 --keep-for-review` in the same directory.

```python
import ezdxf
d = ezdxf.new("R2018")
d.header["$DIMSTYLE"] = "Standard"
d.layers.add("NO-PLOT", plot=0)
d.modelspace().add_line((0, 0), (1, 0), dxfattribs={"layer": "NO-PLOT"})
d.saveas("nonplot.dxf")
```

A SPLINE fixture returned review-required. ODA, native AutoCAD open/save, rendering, plotted sheets, xref resolution and dynamic grip actions still require separate checks.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)


The AI sketch example was compiled to DXF, converted to R2018 DWG, decoded, and compared. Units, all three source IDs and all other measured fields matched; both audit counts were zero. The encoder issued object-handle warnings.
