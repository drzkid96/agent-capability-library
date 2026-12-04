# Validation

Release 0.2.0. Tested using CPython 3.12.16 on Linux x86-64 with the version in requirements.txt. The standalone command ran against an original synthetic fixture. A 5-unit LINE plus a semicircular bulged segment with radius 1 totals 8.14159265 drawing units. A text label is counted as unmeasured.

Four regression tests cover arc lengths, closing segments, unmeasured entities, differently capitalized layer references, empty and unknown layers, per-handle units and coincident-vertex warnings. Two lines of lengths 5 and 4 plus a radius-1 full-turn ARC total 15.283185307179586 drawing units on a single logical layer. Run `python -m unittest discover -s tests -v` from this directory. These checks cover file geometry. Estimating rules and plan or slope basis require project review.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
