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

APPLOAD `hello-build.lsp` in a blank drawing and compare the 16-character console banner with the build command's output. Then type **AWHELLO**. For an in-CAD structural check, APPLOAD [LSPVERIFY.lsp](src/LSPVERIFY.lsp), type **LSPVERIFY**, and choose the file to inspect. It reads the file as text and reports the location of an unexpected close or an unclosed string, block comment or list.

| Tool | Use it for |
| --- | --- |
| [lspcheck.py](src/lspcheck.py) | Parentheses, strings, line/block comments, dotted pairs, malformed bindings, duplicate top-level functions, selected native call arities, cross-file direct calls and dialect warnings. Errors return 1. Warnings also return 1 under `--strict`. |
| [build.py](src/build.py) | An ordered, local JSON source list. Reads snapshots, rejects findings and writes one new loadable file. No watcher, CAD connection, MCP server or external Python packages. |
| [probes.lsp](src/probes.lsp) | AWINSPECT dumps selected DXF groups in record order. AWMASKSAMPLE creates a masked MTEXT witness. AWBOUNDS reads a selected object's WCS extents on Windows. |
| [text-angle.lsp](src/text-angle.lsp) | AWTEXTANGLE rotates ordinary TEXT and checks its stored alignment anchor. |
| [probe-document.lsp](src/probe-document.lsp) | AWDOCPROBE reads text by document name and handle using Windows ActiveX. |

### Check a project build

List the source files in load order beneath the manifest directory. For example, the rotation and reverse-curve tools can share a manifest after copying the generated arm seed, PLANARC.lsp and GRIPREAD.lsp into one source folder:

```json
{"sources":["arm.lsp","PLANARC.lsp","GRIPREAD.lsp"],"local_prefixes":["gl:"]}
```

The checker looks up direct calls to functions defined in the source set, including definitions inside a top-level `progn`. For names the project owns, `local_prefixes` makes a missing direct helper such as `gl:raed` a build error. The standalone equivalent is `python src/lspcheck.py --strict --local-prefix gl: arm.lsp PLANARC.lsp GRIPREAD.lsp`. Other names can come from the CAD host, a separately loaded library, or a typo. A passing source check leaves those names, quoted callbacks, load-time execution order, native command prompts and entity side effects for the CAD operator to exercise.

Start with the [failure notebook](references/cad-notebook.md) when code loads but the drawing looks wrong. The [catalog crosswalk and LISPY handoff](references/catalog.md) connect the examples to the existing SDS commands. The verifier expects UTF-8 or UTF-8 with BOM. Convert legacy sources to a working UTF-8 copy first.

![AutoLISP workbench illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/autolisp-workbench/)
