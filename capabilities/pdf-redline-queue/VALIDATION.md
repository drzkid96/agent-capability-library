# Validation

Release 0.2.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. Two comments become two open backcheck items. On the cropped, rotated sheet the first annotation center is 60 pt from the displayed left and 50 pt from the top.

Four regression tests cover crop/rotation transforms, source revision hashes and extracted review text. A generated page with user-unit scaling, an indirect rectangle, a completed reply with a parent ID and a rich-text-only comment retains all four pieces of information. Run `python -m unittest discover -s tests -v` from this directory. These tests exercise stored annotations and displayed coordinates. The reviewer checks plotted appearance and the intended model-space location in the original sheet.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
