---
name: asset-placement-review
description: Resolve a missing or questionable existing-conditions asset before updating a basemap, inventory or fieldwork list. Use Maps and Street View in Claude in Chrome, then return GIS candidate edits, evidence and field tickets.
---

# Resolve an existing-conditions inventory question

1. Start from the actual work order. Collect one stable ID per question, the asset type, what needs deciding, the search area, approach, optional map pin and minimum usable image date. Use examples/tickets.csv as the template. Keep real inputs private.
2. Run `python src/inventory.py prepare tickets.csv review`. Open review/queue.html. Search the approach in Google Maps, then inspect Street View with the protocol in references/imagery.md. Capture the visible face/feature, side, panorama date, supporting reference and uncertainty.
3. For an accepted position, record the asset's WGS84 longitude/latitude and its source. A camera pin is ineligible. Use a field evidence ID and date for a site visit. Visual non-detection alone goes to field review.
4. Complete review/observations.csv. Run `python src/inventory.py finish review handoff`. Read decisions.csv and check that the ticket count reconciles. Send candidate-edits.geojson to the inventory editor and field-visits.csv to the crew lead.
5. An actual visit can return a retirement recommendation for an inventory owner. Keep source IDs through review. Use the optional planar registration worksheet only when an unregistered local sketch is part of the source material.
