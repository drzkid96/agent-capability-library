# Validation

Release 0.2.0. The standalone fixture and regression suite ran with CPython 3.12.16 on Linux x86-64 and ezdxf 1.4.5.

The supplied six-column approval file changed Layout1 handle 30 to VERIFY CLEARANCE. Model handle 2F kept CHECK DIMENSION. A second export confirmed both strings.

Two plain-text edits on another layout survived reopening. Mixing a plain request with formatted MTEXT rejected the whole schedule and created no output. The inventory distinguished formatted text and linked fields and omitted a title-block attribute. Tests also check stale revisions, definition scope, existing output paths and literal percent signs across an edit boundary.

All 5 tests passed. Run `python -m unittest discover -s tests -v` from this package directory.

Save/reopen verification checks the replacement strings. The accepted drawing's appearance, wrapping and native objects outside the interchange workflow require a separate backcheck.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
