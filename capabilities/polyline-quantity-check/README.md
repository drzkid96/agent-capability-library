![Backcheck linear quantities from CAD diagram](media/header.png)

# Backcheck linear quantities from CAD

Measure line, arc and bulged-polyline lengths by layer and expose unmeasured objects. Return the measured total and count of unsupported entities before using it in an estimate.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Check a striping or curb-length estimate | Approved quantity layer and model-space DXF | Return the measured total and count of unsupported entities before using it in an estimate. |
| Explain why a traced curve quantity is short | Polyline containing bulged segments | Compare true circular length with a chord-based estimate using the entity handle. |
| Measure a closed perimeter | Closed lightweight polyline | Include the closing segment and inspect coincident vertices before rounding for scheduling. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/lengths.py examples/quantity.dxf --layer MEASURE --totals
```

A 5-unit LINE plus a semicircular bulged segment with radius 1 totals 8.14159265 drawing units. A text label is counted as unmeasured.

Choose one or more layers with repeated `--layer` arguments. The totals combine different capitalization of one CAD layer. A defined empty layer gets a zero row. An unknown name stops the report and identifies the missing layer. Totals include the number of unmeasured objects and the number of measured objects flagged for review. Omit `--totals` for the DXF handle, stored layer, entity type, length, warning and drawing insertion-unit code for each object.

LINE uses 3-D distance. ARC and LWPOLYLINE use object-plane length, including a closing segment and negative or major bulges. A full-turn ARC with start 0° and end 360° retains its circumference. A circle, legacy POLYLINE, INSERT or spline is counted as an unmeasured object on the selected layer. The tool inspects direct model-space entities. Widths, double-stripe multipliers, overlaps, station equations and pay-item adjustments require a separate decision.

Quantities are in drawing units. The DXF insertion-unit code accompanies both CSVs. Codes 2, 6 and 21 mean international feet, metres and US survey feet, respectively. Code 0 requires confirmation from the drawing owner. Check one known dimension and the project's payment basis before using the total in an estimate.

For a native raw-quantity workbook, QTYBASE collects layer/type totals and can include supported block attributes or states. [QTYBASE command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-qtybase)

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Lightweight polyline reference](https://ezdxf.readthedocs.io/en/stable/dxfentities/lwpolyline.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/polyline-quantity-check/)
