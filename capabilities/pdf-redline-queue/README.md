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

Two comments become two open backcheck items. On the cropped, rotated sheet the first annotation center is 60 pt from the displayed left and 50 pt from the top.

Reads actual PDF annotation objects. It handles 0°, 90°, 180° and 270° page rotation, CropBox and user-unit scaling. Locations are page points measured from the displayed top left. They are unsuitable as model-space coordinates without an independently checked mapping. Flattened markup and scanned handwriting require visual review. IDs apply to the same source PDF revision.

![Worked example animated diagram](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Test record](VALIDATION.md) · [Related SDS command](https://streetdesignstudio.github.io/cad/autolisp/#cmd-explayall) · [Technical reference](https://pypdf.readthedocs.io/en/stable/user/reading-pdf-annotations.html) · [License](LICENSE)
