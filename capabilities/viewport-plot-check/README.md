![Check viewport scales before plotting diagram](media/header.png)

# Check viewport scales before plotting

Export viewport counts, lock flags, scales and frozen layers for each sheet layout. Find unlocked views and the handle of the view whose scale changed.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Backcheck a sheet after panning or zooming | Sheet-layout DXF and intended paper/model factor | Find unlocked views and the handle of the view whose scale changed. |
| Estimate sheet revision effort | Multi-layout snapshot | Filter by layout and count the actual floating viewports. An empty layout gets a zero row. |
| Investigate linework missing in one view | Two views of the same model | Compare viewport-specific frozen layers, then open the flagged view in CAD. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/viewports.py examples/sheets.dxf --expected-factor 0.2
```

Layout1 has two floating viewports. The second has scale 0.25 and is unlocked. The first is locked at 0.20.

Uses paper-space VIEWPORT entities and omits the overall paper-space viewport with ID 1. Scale is viewport paper height divided by model view height, expressed in the drawing's own paper/model units. Supply the numerical factor appropriate to those units. Detail views can intentionally use other scales. Tilted views and unequal custom plot scale fields are flagged. Confirm standard scale presets separately. Viewport clipping, scale text in the title block, plot styles and plotted output need a separate check.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpla) · [Technical reference](https://ezdxf.readthedocs.io/en/stable/dxfentities/viewport.html) · [License](LICENSE)
