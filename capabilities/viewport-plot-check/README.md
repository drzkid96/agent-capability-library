![Sheet viewports with different scales and lock settings](media/header.png)

# Backcheck viewport scale and position before plotting

A plan and a detail can share a sheet and still need different scales. Export the floating viewport handles, paper/model factors, lock settings and view positions so a checker can go straight to the affected view.

### Run the example

From this package directory, use Python 3.10+ and install the pinned dependency.

```sh
python -m pip install -r requirements.txt
python src/viewports.py examples/sheets.dxf --expected-factor 0.2
```

| Layout | Handle | Paper/model | Locked | Review |
| --- | --- | ---: | --- | --- |
| Layout1 | `2F` | 0.20 | Yes | Matches the requested factor |
| Layout1 | `30` | 0.25 | No | Unlocked and off the requested factor |

The CSV has one row per floating viewport. Its `count` repeats the layout total on each row. A sheet with no floating viewport gets a single zero row. A successful export exits 0 even when the `issue` column contains findings.

### Read a project sheet

- **Scale.** The factor is paper viewport height divided by model view height in the drawing's own units. For paper in inches and a model in feet, 1 inch = 20 feet uses `--expected-factor 0.05`. The argument applies to every viewport. Compare flagged detail views with their own callouts.
- **Panning and framing.** Export both revisions and join on layout and handle where the viewport survives. Compare the stored view center, target, paper center and twist. An intended pan can change the view center and leave the scale and lock fields identical. The CSV records position. Approval still comes from the intended framing.
- **Plot settings and visibility.** Inspect viewport-frozen layers and the `issue` column for an off, tilted, perspective or unlocked view. The report reads the selected layout plot scale (standard or custom) and flags Fit and scales other than 1:1. Check clipping, title-block scale text, plot styles and the resulting PDF in CAD.

Once the checker has accepted the framing and scales, the separate Windows AutoCAD command VPLA locks floating viewports across the drawing and reports how many it changed. [VPLA command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-vpla)

![Worked viewport example](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Python source](src/viewports.py) · [Validation](VALIDATION.md) · [DXF viewport fields](https://ezdxf.readthedocs.io/en/stable/dxfentities/viewport.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/viewport-plot-check/)
