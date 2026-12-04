# Validation

Release 0.1.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. A 5-unit LINE plus a semicircular bulged segment with radius 1 totals 8.14159265 drawing units. A text label is counted as unmeasured.

2 regression tests cover true arc lengths, closing segments and unmeasured quantities. Run `python -m unittest discover -s tests -v` from this directory. The package tests the documented file-level workflow. Production drawing plotting, rendering, and native AutoCAD entry points have separate acceptance steps.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
