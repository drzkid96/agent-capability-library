# Validation record

**Release 0.1.0 · experimental.** Debian 13 on x86-64, CPython 3.12.16. The source and fixtures in this package were authored for public distribution. The graphics use synthetic geometry and observations.

Five Python tests exercise generation, input validation, endpoint orientation, a displaced anchor and a wrong angle. The compiled sample seed and GRIPREAD passed static checks. No native action authoring, dragging, BTESTBLOCK or reopen test ran in this environment. The shipped witness is synthetic.

Run the included suite from this directory:

```sh
python -m unittest discover -s tests -v
```

[Reproduction steps and dependencies](README.md)

