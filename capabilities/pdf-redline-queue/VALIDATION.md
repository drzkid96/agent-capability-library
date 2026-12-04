# Validation

Release 0.1.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. Two comments become two open backcheck items. On the cropped, rotated sheet the first annotation center is 60 pt from the displayed left and 50 pt from the top.

2 regression tests cover crop/rotation transforms and extracted review text. Run `python -m unittest discover -s tests -v` from this directory. The package tests the documented file-level workflow. Production drawing plotting, rendering, and native AutoCAD entry points have separate acceptance steps.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
