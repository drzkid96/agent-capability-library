# Backcheck sheet viewports

<a href="../../capabilities/viewport-plot-check/media/header.png"><img src="../../capabilities/viewport-plot-check/media/header.png" width="100%" alt="Backcheck sheet viewports — Sheet review"></a>

Compare the stored paper-to-model scale factor with the expected value and inspect the lock state.

<a href="../../capabilities/viewport-plot-check/media/walkthrough.gif"><img src="../../capabilities/viewport-plot-check/media/walkthrough.gif" width="100%" alt="Source-guided animated walkthrough of Backcheck sheet viewports showing drafting interaction and resulting change."></a>

[Open full-size GIF](../../capabilities/viewport-plot-check/media/walkthrough.gif) · [Open static banner](../../capabilities/viewport-plot-check/media/header.png) · [Open source](../../capabilities/viewport-plot-check/README.md) · [All visual guides](../)

## Fixture transcript

These commands ran against the included fixtures. The drawing panel illustrates the example.

```sh
python src/viewports.py examples/sheets.dxf --expected-factor 0.2
```

```text
layout,count,handle,viewport_id,paper_per_model,locked,twist_degrees,frozen_layers,issue,view_center_x,view_center_y,target_x,target_y,target_z,paper_center_x,paper_center_y,layout_plot_scale
Layout1,2,2F,2,0.2,True,0.0,,,2.0,2.0,0.0,0.0,0.0,50.0,70.0,custom 1:1
Layout1,2,30,3,0.25,False,0.0,,unlocked; check scale,2.0,2.0,0.0,0.0,0.0,150.0,70.0,custom 1:1
```

Exit status 0.
