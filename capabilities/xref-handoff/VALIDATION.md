# Validation

Release 0.2.0. The standalone fixture and regression suite ran with CPython 3.12.16 on Linux x86-64 and ezdxf 1.4.5.

The fixture reports GRID as a relative match, SURFACE as missing and the BASE overlay as ambiguous between two packaged files. The command exits 2.

A two-level package reported the base as present when checking the top host. Running the checker on the base exposed its missing curb drawing. A stale path with the host's own basename produces no self-candidate. An explicit path to the host is flagged, including a declared native companion supplied through `--host-dwg`. Tests also exercise relative paths, name collisions, attachment/overlay flags and unique repath suggestions.

All 6 tests passed. Run `python -m unittest discover -s tests -v` from this package directory.

The command verifies file paths. A two-file reference cycle can return direct relative matches from both hosts. Native xref loading, DWG readability and complete transmittal dependencies require a separate check.

All source, fixtures and diagrams in this capability were created for this public release. Third-party dependencies retain their licenses.
