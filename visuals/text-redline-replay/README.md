# Replay an approved text edit

<a href="../../capabilities/text-redline-replay/media/header.png"><img src="../../capabilities/text-redline-replay/media/header.png" width="100%" alt="Replay an approved text edit — Sheet revisions"></a>

Apply the approved change to one layout handle and reopen the written DXF to read it back.

<a href="../../capabilities/text-redline-replay/media/walkthrough.gif"><img src="../../capabilities/text-redline-replay/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Replay an approved text edit showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/text-redline-replay/media/walkthrough.gif) · [Open static banner](../../capabilities/text-redline-replay/media/header.png) · [Open source](../../capabilities/text-redline-replay/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/redlines.py list examples/notes.dxf
```

```text
source_sha256,layout,layer,handle,before,after,edit_status
adecd23eabc7bf2570d5179c08546022fecfd62b4f8b0cbb4ccd260579173fec,Model,0,2F,CHECK DIMENSION,,plain text
adecd23eabc7bf2570d5179c08546022fecfd62b4f8b0cbb4ccd260579173fec,Layout1,0,30,CHECK DIMENSION,,plain text
adecd23eabc7bf2570d5179c08546022fecfd62b4f8b0cbb4ccd260579173fec,Layout1,0,31,FIELD NOTE,,plain text
```

Exit status 0.

```sh
python src/redlines.py apply examples/notes.dxf examples/approved.csv revised.dxf
```

```text
1 verified edit
```

Exit status 0.

```sh
python src/redlines.py list revised.dxf
```

```text
source_sha256,layout,layer,handle,before,after,edit_status
e15cb2f248fb2320141de95cc9deeb85d3493f1c75b596abd603a6aae371fc1a,Model,0,2F,CHECK DIMENSION,,plain text
e15cb2f248fb2320141de95cc9deeb85d3493f1c75b596abd603a6aae371fc1a,Layout1,0,30,VERIFY CLEARANCE,,plain text
e15cb2f248fb2320141de95cc9deeb85d3493f1c75b596abd603a6aae371fc1a,Layout1,0,31,FIELD NOTE,,plain text
```

Exit status 0.
