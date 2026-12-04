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

Reports geometric length in drawing units. LINE uses 3-D distance and planar ARC and LWPOLYLINE use their object-plane lengths. Polyline bulge encodes circular sweep, including negative and major arcs. INSERT contents, splines, widths, double-stripe multipliers, overlaps, station equations and pay-item rules are outside the measured total. Confirm drawing units and the intended payment basis.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-qtybase) · [Technical reference](https://ezdxf.readthedocs.io/en/stable/dxfentities/lwpolyline.html) · [License](LICENSE)
