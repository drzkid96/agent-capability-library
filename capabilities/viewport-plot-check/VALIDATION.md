# Validation

Release 0.2.0. The standalone fixture and regression suite ran with CPython 3.12.16 on Linux x86-64 and ezdxf 1.4.5.

The example reports two floating viewports in Layout1. Handle 2F is locked at 0.20. Handle 30 is unlocked at 0.25 and carries both findings.

A second layout carried a locked 0.50 detail with a 15° twist and frozen layer EX-UTIL. The cover layout reported zero. A pan from (2, 2) to (10002, 20002) changed the exported view center while preserving the factor. Other tests distinguish a shifted paper center, a changed target, a tilted view, an active custom plot scale, active standard 1:2 and Fit presets, and inactive custom-scale values.

All 6 tests passed. Run `python -m unittest discover -s tests -v` from this package directory.

The output exposes stored DXF viewport and layout fields. Intended framing, clipping, title-block scale labels, plot styles and the plotted PDF require visual review.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
