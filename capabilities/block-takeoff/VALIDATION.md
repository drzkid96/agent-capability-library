# Validation

Release 0.1.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. Two model-space references yield five P1 units: one ordinary insertion and one 2 × 2 array.

3 regression tests cover placed quantity, MINSERT multiplicity and scope across layouts. Run `python -m unittest discover -s tests -v` from this directory. The package tests the documented file-level workflow. Production drawing plotting, rendering, and native AutoCAD entry points have separate acceptance steps.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
