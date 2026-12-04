![Check a drawing transmittal for missing xrefs diagram](media/header.png)

# Check a drawing transmittal for missing xrefs

List missing or ambiguous drawing references against the actual delivery folder. Send back the missing reference list before anyone starts drafting.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Receive a drawing from a consultant | DXF snapshot plus the extracted handoff folder | Send back the missing reference list before anyone starts drafting. |
| Move a package to a new shared drive | Stored xref paths and the proposed folder tree | Review unique repath candidates. Two files named base.dxf need an owner decision. |
| Prepare a CAD issue | A snapshot for each host and nested source beside its DWG | Resolve attachments and overlays before eTransmit. Run again on the extracted issue folder. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/xrefs.py examples/host.dxf examples
```

One relative match, one missing attachment, one overlay with two possible files. The example exits 2 because it needs action.

Reads external-reference block flags and stored paths. Resolves paths relative to the host snapshot and restricts candidates to the supplied folder. A unique basename is only a repath suggestion. Each host is inspected separately. Fonts, raster attachments and plot styles belong to a wider eTransmit review. The tool neither opens a referenced DWG nor edits its stored path.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-xrl) · [Technical reference](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/XREF-in-AutoCAD-is-Unresolved.html) · [License](LICENSE)
