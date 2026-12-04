![Check a block before adding it to a library diagram](media/header.png)

# Check a block before adding it to a library

Find nested color, layer and lineweight overrides and inspect the symbol insertion base. Review its insertion base and unexpected internal overrides before publishing.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Publish a symbol for other drafters | Definition name and a DXF snapshot | Review its insertion base and unexpected internal overrides before publishing. |
| A nested symbol plots in the wrong color | One problematic block definition | Find the child block and handle that introduced the fixed color. |
| A block behaves differently across several host layers | Named definition and expected layer inheritance | Check internal layer, true color, linetype and lineweight. Retain intentional brand or material colors. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect stdout to a `.json` file to give the report to the block author.

```sh
python src/symbols.py examples/symbol.dxf SAMPLE
```

The definition base is (2, 3, 0). A nested LINE has a fixed internal layer and an explicit color. The command exits 2 with both findings.

The JSON reports the root definition's stored insertion base, drawing insertion-unit code and block-record unit code. Code 0 means unspecified. A nonzero base point can be intentional. The tool follows child definitions, inspects attached attributes inside those definitions, and reports each affected entity's handle. Findings include fixed layer, entity color, linetype, lineweight, default drawing lineweight and inline color on formatted MTEXT or multiline attributes. Intended safety colors and other deliberate overrides remain the block author's decision.

The sample reports two findings on handle `33` inside `INNER`. Exit 2 means findings are ready for review. Exit 0 means these stored-property checks found none. Inspect a placed reference and a plotted sheet to evaluate instance overrides, layer settings, plot styles and appearance.

When authoring a new block in native CAD, BLKZERO creates it at a picked base, moves its contents and insertion to layer 0, and sets definition entities to ByBlock color and ByLayer lineweight. [BLKZERO command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-blkzero)

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [AutoCAD block-color reference](https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/Blocks-do-not-change-color-based-on-layer-that-the-block-is-placed-on-in-AutoCAD.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/symbol-library-check/)
