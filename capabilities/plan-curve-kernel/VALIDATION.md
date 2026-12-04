# Validation record

**Release 0.2.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Six Python tests cover the known fixture, degeneracies, independent reconstruction of both arc radii and tangents over 12 heading/offset combinations, coordinate dimensions, equal-elevation XYZ inputs and CLI tolerance handling. A 37° entry followed by an 18-unit forward run and a 5-unit right offset produced opposing bulges of −0.13630833845 and +0.13630833845. After DXF → R2018 DWG → DXF, both recovered arcs had radius 17.45 drawing units. The test wrote the Python output to DXF with ezdxf.

The CAD source passed the portable static verifier. Desktop AutoCAD execution, rotated-UCS picking and persistence of a PLANARC-created entity still require a host test.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)
