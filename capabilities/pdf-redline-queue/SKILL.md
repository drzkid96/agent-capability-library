---
name: pdf-redline-queue
description: Use when an annotated PDF needs a drafting or backcheck queue. Extract review annotations, page labels and crop-aware page positions into an editable CSV queue.
---

# Turn PDF markups into a drafting backcheck list

1. Work from the original annotated PDF. If the reviewer supplied a print or scan, inspect it visually for flattened comments.
2. Install the pinned dependency from `requirements.txt`. Run the example from the package directory.

```sh
python src/markups.py examples/review.pdf
```

3. Check for two open rows. The first annotation center is 60 pt from the displayed left and 50 pt from the top on the cropped, rotated sheet.
4. Run `python src/markups.py reviewed.pdf > backcheck.csv` on the actual PDF. Preserve its filename, digest and row IDs. Read replies alongside their `reply_to` parent and check the original reviewer's `source_state`. Use the separate `disposition` column for addressed, deferred or needs clarification.
5. Deliver the CSV with the source PDF. The location is the annotation rectangle's center in displayed page points. Open the sheet to identify a leader endpoint, interpret graphical ink or select the corresponding CAD object.
