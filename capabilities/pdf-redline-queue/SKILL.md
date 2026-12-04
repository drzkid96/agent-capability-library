---
name: pdf-redline-queue
description: Use when an annotated PDF needs a drafting or backcheck queue. Extract review annotations, page labels and crop-aware page positions into an editable CSV queue.
---

# Turn PDF markups into a drafting backcheck list

1. Establish the deliverable with the person who will use the result. For example, receive a marked-up plan set. Collect original annotated pdf with review comments and keep the original privately.
2. Read README.md for the supported entities, scope and failure cases. Reproduce the synthetic example:

```sh
python src/markups.py examples/review.pdf
```

3. Check the expected result. Two comments become two open backcheck items. On the cropped, rotated sheet the first annotation center is 60 pt from the displayed left and 50 pt from the top.
4. Run on a working copy of the actual input. Preserve row IDs or handles and flag ambiguous or unmeasured results. Record addressed, deferred or needs clarification beside each item and return to the source annotation.
5. Hand the output to the named drafter or checker with the input revision, units or page frame where applicable, any exceptions, and what remains to be checked in the host application.
