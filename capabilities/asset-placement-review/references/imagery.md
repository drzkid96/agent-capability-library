# Map and street-level review with Claude in Chrome

Use this for a single candidate asset whose identity, side or orientation is uncertain. Work in a private case record. The example in this package is invented.

1. Start with the candidate pin in WGS84, the desired approach heading in degrees clockwise from north, and a description specific enough to distinguish adjacent assets. Generate links with `python src/review.py links LAT LON HEADING`. The tool prints them locally. Opening one sends the location to the map service.
2. Open the map in Chrome. Ask Claude in Chrome to identify the approach, cross street or other stable landmark and which side of the path contains the candidate. Check the pin against the surrounding layout. A viewpoint in a Street View URL selects nearby imagery; the camera can be some distance from the asset.
3. Open the generated Street View link. Read the displayed imagery month and year if available. Identify the candidate using its support, facing, side and nearby fixed objects. Move to the next panorama or look back from the opposite direction. Keep the image date for each observation if it changes.
4. Distinguish a legible face from a visible back, an occluded object and unavailable coverage. Record the viewed panorama/share link or a private evidence ID. Keep alternative interpretations in the basis. A different month may show an earlier installation.
5. Return the result to the private case record. Enter the result into observations.csv and run `python src/inventory.py finish review handoff`. The optional single-record checker accepts the older JSON record format. If ambiguity affects the decision, carry it to an on-site visit. After the visit, record the actual date, observed face and side, and the private evidence ID in field_evidence_id. Use `field-confirmed` only for that visit.

**Prompt for the browser side panel**

> Review the candidate in these two open tabs. Start with the map approach and side. Then inspect the Street View face from two positions if available. Report the display date, the feature you can actually read, stable landmarks, and what remains hidden. If the face is unreadable, say so. Return one observations.csv row per ticket using the exact column names I supplied. Keep the original ID and record the position source. Leave the tabs open at the supporting views.

**Decision example.** A post is visible from both approaches. One image shows its back and the other is occluded. Record `occluded` or `ambiguous` and describe the post. That evidence cannot establish the face legend. A stored camera position is also insufficient to assign survey coordinates.

[Maps URLs](https://developers.google.com/maps/documentation/urls/get-started) · [Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
