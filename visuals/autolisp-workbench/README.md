# Verify an AutoLISP build

<a href="../../capabilities/autolisp-workbench/media/header.png"><img src="../../capabilities/autolisp-workbench/media/header.png" width="100%" alt="Verify an AutoLISP build — Development"></a>

Check the source, assemble the manifest and match the revision banner at APPLOAD.

<a href="../../capabilities/autolisp-workbench/media/walkthrough.gif"><img src="../../capabilities/autolisp-workbench/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Verify an AutoLISP build showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/autolisp-workbench/media/walkthrough.gif) · [Open static banner](../../capabilities/autolisp-workbench/media/header.png) · [Open source](../../capabilities/autolisp-workbench/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/lspcheck.py --strict examples/hello.lsp
```

```text
0 finding(s)
```

Exit status 0.

```sh
python src/build.py examples/build.json hello-build.lsp
```

```text
35de97426876d3dd
```

Exit status 0.

## Illustrated AutoCAD handoff

The prompts below come from the distributed AutoLISP. This host sequence is illustrated separately from the executed shell example.

```text
Command: (load "hello-build")
Build 35de97426876d3dd loaded.
Command: AWHELLO
Revision 1 loaded.
```
