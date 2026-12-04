---
name: asset-placement-review
description: Review a named sign, pushbutton, cabinet or other existing asset from imagery or a field note. Prepare a map search and turn recorded evidence into a WGS84 candidate point, field ticket or retirement review.
---

# Resolve an existing-conditions inventory question

1. Give each question a stable ID in `examples/tickets.csv` format. Record the purpose, asset, frontage and approach. Enter a search pin and earliest acceptable imagery month when known.
2. Run `python src/inventory.py prepare tickets.csv review` and open `review/queue.html`. A reviewer opens Maps and Street View, checks the face, support, side and image month, then records the supporting panorama or private evidence ID. Follow [the imagery procedure](references/imagery.md).
3. For a candidate point, enter the asset's WGS84 longitude and latitude in `review/observations.csv`. Document how the asset itself was positioned in `basis` and select the matching `position_source`. The software checks the label and coordinate range. Verify the source and frontage against the view or field record.
4. Record an unavailable view as `no-coverage` with the review date and reason. The observed feature and side may be blank. A site visit requires its date and evidence ID. A field observer's documented absence can return a retirement recommendation for an existing ID.
5. Run `python src/inventory.py finish review handoff` using a new output folder. Reconcile every ticket in `decisions.csv`. Give the editor `candidate-edits.geojson` and the crew `field-visits.csv`, together with access to the cited evidence. For CAD, confirm the target CRS and units and project the WGS84 point first. Use the [registration worksheet](references/registration.md) for an unregistered local sketch.
