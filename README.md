# Agent Capability Library

[![Street Design Studio CAD visual atlas](visuals/CPLAN/banner.png)](visuals/)

**[Browse all 150 illustrated guides](visuals/)**

**[Get the AutoLISP files](autolisp/README.md)** · **[Find a command by job](SDS-COMMANDS.md)** · **[Download the portable CAD kit](downloads/cad-capabilities-v0.3.0.zip)**

| What you need | Where to start |
| --- | --- |
| An AutoCAD command to APPLOAD | [129 individual .lsp files](autolisp/commands/) or [eight complete suites](autolisp/suites/). The [SDS catalog](https://streetdesignstudio.github.io/cad/autolisp/) has the illustrated guides. |
| A checker for a .lsp you are writing | [LSPVERIFY.lsp](capabilities/autolisp-workbench/src/LSPVERIFY.lsp) checks structural errors inside AutoCAD. The [portable workbench](capabilities/autolisp-workbench/) adds static checks and a reproducible build without a live CAD connection. |
| A deliverable from a drawing, markup, or inventory | [Browse 13 companion workflows](WORKFLOWS.md). Each entry names the executable, the input it consumes, the output it produces, and the checks for the operator. |

To refresh a revised base in an open drawing, load [XRL.lsp](autolisp/commands/XRL.lsp). To investigate a missing base in a transmittal, use the [xref path report](capabilities/xref-handoff/). It checks the folder the recipient will receive.

## Contents and licenses

The [AutoLISP distribution](autolisp/README.md) includes the original public-domain dedication, the six corrected commands, and upstream and download checksums. Each [companion package](capabilities/) carries its own license, runnable example and validation record. Its agent instructions live in SKILL.md. The [machine-readable catalog](catalog.json) lists those 13 packages.

[Publishing instructions](skills/) · [Contributing](CONTRIBUTING.md)
