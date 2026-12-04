![AutoLISP workbench technical header](media/header.png)

# AutoLISP workbench

### Where it fits in a real job

| Trigger | Input, action and handoff |
| --- | --- |
| A redline routine works in one drawing but rotates justified notes in another | Bring one centered TEXT, one MTEXT, one rotated UCS and the bad command. Run AWINSPECT and AWTEXTANGLE; return a before/after anchor and direction to the developer. |
| A new LISP revision appears to do nothing | Build the ordered source list. Match its revision ID to the CAD load banner, run the failing command, and send the prompt transcript back to the agent. |
| A mask covers the wrong area or a second open drawing receives an edit | Create one AWMASKSAMPLE; inspect fill mode and scale at plot size. For multi-document work, identify the document and handle with AWDOCPROBE before approving a batch. |


An extra parenthesis is easy to find until it is inside a quoted label. A stale helper is harder: the drawing can run yesterday’s definition without a complaint. This kit checks source without executing it and prints a short revision ID when a build actually loads.

### First build

From this directory, with Python 3.10 or later:

```sh
python src/lspcheck.py --strict examples/hello.lsp
python src/build.py examples/build.json hello-build.lsp
python src/lspcheck.py --json hello-build.lsp
```

APPLOAD `hello-build.lsp` in a blank drawing. The console prints the same 16-character revision as the build command. Type **AWHELLO**. For an in-CAD structural check, APPLOAD [LSPVERIFY.lsp](src/LSPVERIFY.lsp), type **LSPVERIFY**, and choose the file to inspect. The command reads one file and reports its first unclosed string, block comment, unmatched opening or unexpected close. It never executes the selected file.

| Tool | Use it for |
| --- | --- |
| [lspcheck.py](src/lspcheck.py) | Parentheses, strings, line/block comments, dotted pairs, malformed bindings, duplicate top-level functions, selected native call arities, cross-file direct calls and dialect warnings. Errors return 1. Warnings also return 1 under `--strict`. |
| [build.py](src/build.py) | An ordered, local JSON source list. Reads snapshots, rejects findings and writes one new loadable file. No watcher, CAD connection, MCP server or external Python packages. |
| [probes.lsp](src/probes.lsp) | AWINSPECT dumps selected DXF groups in record order. AWMASKSAMPLE creates a masked MTEXT witness. AWBOUNDS reads a selected object's WCS extents on Windows. |
| [text-angle.lsp](src/text-angle.lsp) | AWTEXTANGLE rotates ordinary TEXT and checks its stored alignment anchor. |
| [probe-document.lsp](src/probe-document.lsp) | AWDOCPROBE reads text by document name and handle using Windows ActiveX. |

Start with the [failure notebook](references/cad-notebook.md) when code loads but the drawing looks wrong. The [catalog crosswalk and LISPY handoff](references/catalog.md) connect the examples to the existing SDS commands. The verifier expects UTF-8 or UTF-8 with BOM. Convert legacy sources to a working UTF-8 copy first. Indirect calls, dynamic bindings, native command prompt streams and CAD semantics require separate tests.

![AutoLISP workbench illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)
