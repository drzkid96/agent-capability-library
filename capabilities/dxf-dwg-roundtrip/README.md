![DXF to DWG round trip technical header](media/header.png)

# DXF to DWG round trip

### Where it fits in a real job

| Trigger | Input, action and handoff |
| --- | --- |
| Hand an AI-generated plan to a Windows CAD drafter | Bring the DXF and the required DWG revision. Return the native DWG plus decoded DXF and comparison report. |
| Deliver a file to an older drawing environment | Select the target revision explicitly and inspect unsupported objects before sending. Open the issued DWG on the receiving CAD version. |
| Investigate why the new drawing “looks fine” but quantities changed | Compare geometry and block records, retain the review packet, and send the first changed entity or unmeasured class to the originator. |


A file called drawing.dwg is a poor acceptance test. This tool asks a writer for a particular DWG revision, checks the six-byte signature, decodes the binary, and compares the two drawing inventories. You receive **drawing.dwg**, **readback.dxf** and **report.json** in one ZIP.

### Try the shipped fixture

Install Python 3.10+ and `python -m pip install -r requirements.txt`. Put GNU LibreDWG’s `dxf2dwg` and `dwg2dxf` on PATH. The [offline setup](references/toolchain.md) includes a pinned source build, a Windows binary source and an offline wheelhouse procedure.

```sh
python examples/make_fixture.py fixture.dxf
python src/roundtrip.py fixture.dxf packet.zip --version r2018
python -m zipfile -e packet.zip extracted
```

The [sample packet](examples/sample-r2000.zip) contains a real R2000 drawing ready for inspection. [Six-version test results](examples/version-matrix.json) include a second decoder’s observations.

| Outcome | CLI | Files |
| --- | --- | --- |
| Measured fields agree and the decoded audit needs no fixes | 0 | New ZIP with DWG, decoded DXF and report |
| Conversion, header, parse or dependency failure | 1 | No deliverable |
| Changed records, unsupported features, or decoder audit findings | 2 | Printed report. Add `--keep-for-review` to retain the suspect DWG, DXF and report. |

The comparison includes model space, paper-space membership, block definitions and base points, measured entity multiplicity, layer records, units and selected visual attributes. Supported families include LINE, ARC, CIRCLE, POINT, LWPOLYLINE, TEXT, MTEXT and INSERT. Read [the field contract](references/toolchain.md) for coverage. A matching count alone cannot detect a moved endpoint or a lost bulge. Encoder warnings appear in the report even when measured fields agree. A CAD-open test is a separate acceptance step.

For an installed ODA File Converter use `--backend oda`. That adapter uses isolated input/output folders for each pass. ODA and native AutoCAD acceptance remain untested here.

![DXF to DWG round trip illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)
