# Validation

Release 0.2.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. One edge polyline, one post circle and one tie line are written on separate layers, in metres. The output reports all three source IDs.

Four regression tests cover in-bounds geometry, input rejection, declared units and object IDs. A requested polyline bulge now fails before an output is written. An explicitly closed ring with a repeated endpoint reads back with three distinct vertices in an R2018 file tagged as US survey feet. Run `python -m unittest discover -s tests -v` from this directory. The receiving drafter verifies placement and appearance in the target drawing.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
