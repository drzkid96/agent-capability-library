# Turn PDF comments into a queue

<a href="../../capabilities/pdf-redline-queue/media/header.png"><img src="../../capabilities/pdf-redline-queue/media/header.png" width="100%" alt="Turn PDF comments into a queue — Sheet review"></a>

Read electronic annotations and retain the sheet and review position for each one.

<a href="../../capabilities/pdf-redline-queue/media/walkthrough.gif"><img src="../../capabilities/pdf-redline-queue/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Turn PDF comments into a queue showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/pdf-redline-queue/media/walkthrough.gif) · [Open static banner](../../capabilities/pdf-redline-queue/media/header.png) · [Open source](../../capabilities/pdf-redline-queue/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/markups.py examples/review.pdf
```

```text
page,page_label,review_id,kind,comment,from_left_pt,from_top_pt,disposition,source_pdf,source_sha256,annotation_name,reply_to,source_state_model,source_state
1,1,p1-1,Text,Confirm clearance at the fixture.,60.0,50.0,open,review.pdf,934fdc2928e259ebd7e30d4020a3154b5526e125b487080ac926963968bf0850,,,,
2,2,p2-1,FreeText,Move label clear of linework.,70.0,235.0,open,review.pdf,934fdc2928e259ebd7e30d4020a3154b5526e125b487080ac926963968bf0850,,,,
```

Exit status 0.
