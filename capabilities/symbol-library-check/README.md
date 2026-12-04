![Check a block before adding it to a library diagram](media/header.png)

# Check a block before adding it to a library

Find nested color, layer and lineweight overrides and inspect the symbol insertion base. Review its insertion base and unexpected internal overrides before publishing.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Publish a symbol for other drafters | Definition name and a DXF snapshot | Review its insertion base and unexpected internal overrides before publishing. |
| A nested symbol plots in the wrong color | One problematic block definition | Find the child block and handle that introduced the fixed color. |
| A block behaves differently across several host layers | Named definition and expected layer inheritance | Check internal layer, true color, linetype and lineweight. Retain intentional brand or material colors. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/symbols.py examples/symbol.dxf SAMPLE
```

The definition base is (2, 3, 0). A nested LINE has a fixed internal layer and an explicit color. The command exits 2 with both findings.

Walks named child block definitions and records each visited definition once. Distinguishes layer 0, BYLAYER and BYBLOCK from fixed overrides. A result is a review target, especially for multicolor symbols. Base points can deliberately sit away from the origin. Attribute values on inserted references and plotted appearance need native inspection.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blkzero) · [Technical reference](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Blocks-do-not-change-color-based-on-layer-that-the-block-is-placed-on-in-AutoCAD.html) · [License](LICENSE)
