# Agent Capability Library

Open-source technical capabilities built to be consumed, adapted, and extended by AI agents.

**Release the capability, not the application.**

This library collects independent reference implementations, reusable code, algorithms, and technical methods that solve specific engineering and software problems. Each release provides the underlying mechanism rather than a prescribed end-user product.

## Usage

Browse the [catalog](catalog.json), select a capability, and provide its directory or pinned revision to your coding agent. Ask it to inspect the source, reproduce the examples, run the tests, and integrate the mechanism into your project.

## Publishing skills

Use the [Capability Publisher](skills/) to prepare and publish releases from ChatGPT, Codex, Claude or Claude Code. One capability, one home: existing releases are updated in place rather than duplicated.

## Releases

[Download the portable CAD kit](downloads/cad-capabilities-v0.1.0.zip) · [Browse the existing SDS LISP catalog](https://streetdesignstudio.github.io/cad/autolisp/)

| Capability | Use it to |
| --- | --- |
| [AutoLISP workbench](capabilities/autolisp-workbench/) | Catch malformed LISP, assemble an ordered load file, and isolate drawing errors with small CAD probes. |
| [Plan reverse-curve kernel](capabilities/plan-curve-kernel/) | Create one three-vertex bulged polyline and independently check its radius and tangent continuity. |
| [DXF to DWG round trip](capabilities/dxf-dwg-roundtrip/) | Encode a real DWG, decode it again, and package the drawing with a measured fidelity report. |
| [Native rotation-grip lab](capabilities/dynamic-grip-lab/) | Generate an AutoLISP block seed, bind a native rotation action, and test measured endpoint motion. |
| [Asset placement and imagery review](capabilities/asset-placement-review/) | Fit a local plan to projected controls, withhold failed placements, and record map or field observations. |

## Contributing

See [release guidance](CONTRIBUTING.md) and the [release template](templates/capability/README.md). Individual releases must document their license, dependencies, limitations, provenance and validation status. The repository scaffold is MIT licensed.
