# Check a binary DWG

<a href="../../capabilities/dxf-dwg-roundtrip/media/header.png"><img src="../../capabilities/dxf-dwg-roundtrip/media/header.png" width="100%" alt="Check a binary DWG — Drawing exchange"></a>

The five-entity fixture matches at R2000. At R2018 the named block loses its allow-explode flag. Keep the packet for review.

<a href="../../capabilities/dxf-dwg-roundtrip/media/walkthrough.gif"><img src="../../capabilities/dxf-dwg-roundtrip/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Check a binary DWG showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/dxf-dwg-roundtrip/media/walkthrough.gif) · [Open static banner](../../capabilities/dxf-dwg-roundtrip/media/header.png) · [Open source](../../capabilities/dxf-dwg-roundtrip/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python examples/make_fixture.py fixture.dxf
```

Exit status 0.

```sh
python src/roundtrip.py fixture.dxf packet.zip --version r2000
```

```text
{
  "status": "checked-fields-match",
  "backend": "libredwg",
  "version": "r2000",
  "decoder_audit_errors": 0,
  "decoder_audit_fixes": 0,
  "tool_messages": [
    "Warning: Object handle not found 31/0x1F in 30 objects of max 0x3C handles\nWarning: Object handle not found 31/0x1F in 30 objects of max 0x3C handles",
    ""
  ],
  "tool_messages_need_review": true,
  "comparison": {
    "missing": 0,
    "added": 0,
    "missing_examples": [],
    "added_examples": [],
    "unmeasured": []
  },
  "outside_comparison": [
    "native CAD opening, rendering, plotting and grip behavior",
    "external font files, xrefs, plot devices and style files",
    "complete symbol tables, object handles, drawing order and dependency graph"
  ]
}
```

Exit status 0.

```sh
python src/roundtrip.py fixture.dxf review.zip --version r2018 --keep-for-review
```

```text
{
  "status": "review-required",
  "backend": "libredwg",
  "version": "r2018",
  "decoder_audit_errors": 0,
  "decoder_audit_fixes": 0,
  "tool_messages": [
    "Warning: Object handle not found 31/0x1F in 30 objects of max 0x3C handles\nWarning: Object handle not found 31/0x1F in 30 objects of max 0x3C handles",
    ""
  ],
  "tool_messages_need_review": true,
  "comparison": {
    "missing": 1,
    "added": 1,
    "missing_examples": [
      "[\"block\",\"sample_pin\",{\"base_point\":[0,0,0],\"explode\":1,\"flags\":0,\"scale\":0,\"units\":0}]"
    ],
    "added_examples": [
      "[\"block\",\"sample_pin\",{\"base_point\":[0,0,0],\"explode\":0,\"flags\":0,\"scale\":0,\"units\":0}]"
    ],
    "unmeasured": []
  },
  "outside_comparison": [
    "native CAD opening, rendering, plotting and grip behavior",
    "external font files, xrefs, plot devices and style files",
    "complete symbol tables, object handles, drawing order and dependency graph"
  ]
}
```

Exit status 2.
