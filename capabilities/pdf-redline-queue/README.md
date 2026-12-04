![Turn PDF markups into a drafting backcheck list diagram](media/header.png)

# Turn PDF markups into a drafting backcheck list

Extract review annotations, page labels and crop-aware page positions into an editable CSV queue. Send the drafter a CSV of comments, page labels and locations.

| When it comes up | What to bring | What goes back to the team |
| --- | --- | --- |
| Receive a marked-up plan set | Original annotated PDF with review comments | Send the drafter a CSV of comments, page labels and locations. |
| Backcheck the next submittal | Queue from the same reviewed PDF and its page labels | Record addressed, deferred or needs clarification beside each item and return to the source annotation. |
| Give review notes to an AI assistant | Exported comment text and sheet-local positions | Ask for a draft work list. Interpret the markup before making any CAD edit. |

### Run the example

Use Python 3.10+ and install the pinned dependency with `python -m pip install -r requirements.txt`. Run from this package directory. Redirect CSV output to a new file when handing it to another reviewer.

```sh
python src/markups.py examples/review.pdf
```

Two comments become two open backcheck items. On the cropped, rotated sheet the first annotation center is 60 pt from the displayed left and 50 pt from the top. Each CSV row identifies the source filename and SHA-256 digest. An ID such as `p1-1` identifies the annotation's position in that exact PDF revision.

The queue reads text and free-text notes, highlights, underlines, strikeouts, squiggles, ink, squares, circles, lines, polygons, polylines, stamps and carets. It keeps the plain comment or extracts readable text from rich content. A reply carries its same-page parent ID and any stored review state. `disposition` starts open for the drafting backcheck. Review a source state such as `Completed` with its parent before assigning work.

The location is the center of the annotation rectangle in displayed page points. The calculation uses the CropBox, quarter-turn rotation and PDF user unit. For a leader or ink annotation, open the original to see the feature indicated. Mapping that point to CAD requires a separate sheet-to-model relationship. Flattened markup, scanned handwriting and graphical marks with no comment text require visual review.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [PDF annotation reference](https://pypdf.readthedocs.io/en/stable/user/reading-pdf-annotations.html) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/pdf-redline-queue/)
