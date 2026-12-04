---
name: asset-placement-review
description: Place assets from a local plan into a projected grid and verify candidates in Maps and Street View with Claude in Chrome or a human reviewer. Use for holdout residuals, projection and observation records.
---

# Asset placement and imagery review

Work from this directory. See [README.md](README.md) for examples and [VALIDATION.md](VALIDATION.md) for the tested boundary.

1. Ask for the source and target coordinate systems, units, controls and acceptable error. Project geographic coordinates before fitting. Verify axis order for each interface: project.py takes longitude first, while review.py links takes latitude first.
2. Fit two or more well-separated control pairs and reserve one or more independent pairs as checks. Run placement.py. Report fit and check residuals and withhold placements on failure.
3. Open references/imagery.md for the browser protocol. Review the actual map and panorama, keep camera location distinct from asset position, and record the displayed date and what is legible.
4. Check the observation JSON. Use field-confirmed only for a site visit. Carry uncertainty, occlusion and coverage gaps into the record.
5. Keep identifying locations, case notes and imagery in the operator's private workspace. Use synthetic records for demos.

