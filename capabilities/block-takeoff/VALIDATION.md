# Validation

Release 0.2.0. The standalone fixture and regression suite ran with CPython 3.12.16 on Linux x86-64 and ezdxf 1.4.5.

The sample returns five POST/P1 units from two Model handles, including one 2 × 2 MINSERT. Running the same file against Layout1 returns the CSV header alone.

Two assembly references each holding two nested posts reported two outer placements and a nested-content review flag. A separate paper legend counted only on its own layout. A direct INSERT bearing conflicting P1 and P2 tags stayed in its own unclassified quantity row. Other tests cover constant attributes, case-insensitive tag and definition lookup, and missing definitions.

All 5 tests passed. Run `python -m unittest discover -s tests -v` from this package directory.

Associative-array contents, native effective names, visibility states and any required expansion of nested components need a separate CAD check.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
