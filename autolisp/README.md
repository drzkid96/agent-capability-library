# AutoLISP source files

[Watch the commands and suite examples](../visuals/)

In full AutoCAD for Windows, use APPLOAD to load the file for the command you want, then type its command name. For example, load [XRL.lsp](commands/XRL.lsp) and type `XRL`. Use `XRLCONFIG` to set the reload mode. To load the whole workflow suite at once, use [EASYWORKFLOW.lsp](suites/EASYWORKFLOW.lsp).

- [Browse 129 individual command files](commands/) or [find a command by what it does](../SDS-COMMANDS.md).
- [Browse eight combined suite files](suites/). The original [SDS catalog](https://streetdesignstudio.github.io/cad/autolisp/) includes illustrated instructions and settings.
- Development helpers are separate. Start with [LSPVERIFY.lsp](../capabilities/autolisp-workbench/src/LSPVERIFY.lsp), [PLANARC.lsp](../capabilities/plan-curve-kernel/src/PLANARC.lsp) or [GRIPREAD.lsp](../capabilities/dynamic-grip-lab/src/GRIPREAD.lsp).

## Release corrections and source

This distribution starts from the public Easy AutoLISP Toolkit at commit `4c92c8d51de9ae9fdd75b7ce9bb07be357a6e316`. The eight suites came from its `lisp/` directory and the 129 individual files from `commands/`. The [original license](UNLICENSE.txt) applies to these files. The companion packages carry their own licenses.

The portable verifier found a missing argument list on zero-argument lambda calls in **BLKXP, CB, LCAPS, LISPY, NOPLOTLAYFRZ and RB**. In the release copies those calls now pass `nil` for the empty list. The same correction appears in EASYEDIT, EASYLAYER and EASYWORKFLOW. For example, this affects the file modification time lookup in [LISPY](commands/LISPY.lsp#L109). [Autodesk function reference](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-LT-AutoLISP-Reference/files/GUID-E08CC2A6-787A-422F-8BD3-18812996794C.htm)

The other 128 source files match the upstream bytes. Compare the [upstream fingerprints](UPSTREAM.sha256) with the [distribution fingerprints](SOURCE.sha256). From this directory, run `sha256sum -c SOURCE.sha256` to verify the downloaded files.

The command index links to the actual definitions. Each distributed file was checked individually with the [portable verifier](../capabilities/autolisp-workbench/src/lspcheck.py). Checking graphics, command prompts and save/reload behavior in a specific AutoCAD release still requires that host.
