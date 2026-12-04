# Agent Capability Library

Practical, open-source tools for the moments between a CAD task and a checked deliverable. Start with the job in front of you.

**[Find a workflow](WORKFLOWS.md)** · **[Download the portable CAD kit](downloads/cad-capabilities-v0.2.0.zip)** · **[Find an SDS LISP command](SDS-COMMANDS.md)**

| On your desk | Start here |
| --- | --- |
| A consultant drawing or a sheet ready to plot | [Xref transmittal](capabilities/xref-handoff/) · [Viewport backcheck](capabilities/viewport-plot-check/) · [DXF/DWG exchange](capabilities/dxf-dwg-roundtrip/) |
| A marked-up PDF or a list of wording changes | [PDF review queue](capabilities/pdf-redline-queue/) · [Approved text revisions](capabilities/text-redline-replay/) |
| An AI-authored command, sketch or grip | [AutoLISP workbench](capabilities/autolisp-workbench/) · [Editable sketch DXF](capabilities/ai-sketch-dxf/) · [Rotation grip lab](capabilities/dynamic-grip-lab/) |
| A plan transition, quantity schedule or shared symbol | [Reverse curves](capabilities/plan-curve-kernel/) · [Linear quantities](capabilities/polyline-quantity-check/) · [Block takeoff](capabilities/block-takeoff/) · [Block inheritance](capabilities/symbol-library-check/) |
| An inventory gap before a basemap update or site visit | [Maps and Street View work order](capabilities/asset-placement-review/) |

Every capability includes source, an agent skill, fixtures, tests, a validation record, a technical figure and an animated walkthrough. Use the [machine-readable catalog](catalog.json) for integrations. The [SDS crosswalk](SDS-COMMANDS.md) routes 129 existing commands across eight suites to their original documentation.

## Use a capability

Open its README, run the worked example, then provide the directory and its SKILL.md to your agent. Native AutoCAD checks and field observations are identified separately from file-level tests.

## Contribute

[Publishing skills](skills/) · [Release guidance](CONTRIBUTING.md) · [Capability template](templates/capability/README.md)
