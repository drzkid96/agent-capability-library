# Validation

Release 0.1.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. One relative match, one missing attachment, one overlay with two possible files. The example exits 2 because it needs action.

3 regression tests cover missing paths, ambiguous basenames and attachment/overlay type. Run `python -m unittest discover -s tests -v` from this directory. The package tests the documented file-level workflow. Production drawing plotting, rendering, and native AutoCAD entry points have separate acceptance steps.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
