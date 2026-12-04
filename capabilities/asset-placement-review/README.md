![Existing-conditions asset review](media/header.png)

# Resolve an existing-conditions inventory question

A plan note calls for a sign near an approach, an inventory shows a pushbutton nobody can confirm, or a cabinet appears to have moved. Give the desk reviewer a ticket. They use **Google Maps and Street View in Claude in Chrome** to identify the asset, check its position and record what was visible. The output goes to the GIS/CAD editor or the field crew.

| Where it fits | What the reviewer receives | What gets handed onward |
| --- | --- | --- |
| Fill a gap in an existing-conditions basemap | Asset type, search frontage, approach and an optional starting pin | A candidate GIS point with the position source, observation date and supporting view |
| Backcheck an existing inventory record | Existing asset ID, side of approach and a minimum usable imagery date | A confirmation record, or a field ticket with the precise unresolved question |
| Prepare a site visit | Desk observations obscured by a parked vehicle, unreadable face or stale panorama | A short field queue carrying search location, heading, side, evidence reference and reason for the visit |
| Reconcile a possible removal | Original ID and an actual site-visit note | A retirement-review record for the inventory owner to approve |

### Run one work order end to end

Python 3.10+, standard library only. Start from this directory.

```sh
python src/inventory.py prepare examples/tickets.csv review
python src/inventory.py finish review handoff --observations examples/completed.csv
```

First, open **review/queue.html**. Each ticket opens a map search and, when a search coordinate is available, a panorama. Use the [browser review prompt](references/imagery.md). Record results in **review/observations.csv**. The example finish command supplies completed synthetic observations. For a live job, omit `--observations` to use the edited file.

| Example ticket | Evidence | Handoff decision |
| --- | --- | --- |
| A01 · add a panel if found | Face and support visible from two views; asset position digitized separately | One GeoJSON point with an add-candidate decision |
| A02 · confirm a pushbutton | Vehicle obscures the face | Field visit with approach and reason |
| A03 · investigate an existing cabinet | Field observer documents an empty pad and adjoining frontage | Review retirement; the master inventory is untouched |

**handoff/decisions.csv** accounts for every original ticket. **candidate-edits.geojson** carries the asset's WGS84 longitude and latitude, observed feature, reason, position method, dates and evidence reference. **field-visits.csv** carries the search instructions, observation, required imagery date, actual dates and available panorama or field evidence ID. Give each recipient access to the referenced material. A missing street-level view or an unreadable face routes to field review.

In the example the search pin is at longitude 0.002, latitude 0.001. The reviewer places A01 at longitude 0.0021, latitude 0.0011. The program checks coordinate ranges and position-source labels. A reviewer must establish that a coordinate belongs to the asset and lies on the intended frontage. Describe the position evidence in `basis`, including the map feature or field point used. For `no-coverage`, enter the review date and why the frontage could not be viewed. The observed feature and side can stay blank.

GeoJSON coordinates are longitude first. Project candidates to the receiving CAD drawing's horizontal CRS and units before import. For a single coordinate the optional `python src/project.py LONGITUDE LATITUDE TARGET_CRS` writes easting, northing and the projected unit. It uses pyproj. The CLI that builds map links takes latitude first.

Each input row represents one candidate question. To review a longer corridor, assign a separate ID to each approach/feature or inventory record and name the limits. These tools do not discover every object in imagery. A reviewer or browser-capable agent inspects the views. The synthetic demo never contacts a map service.

### If the source is an unregistered sketch

Only jobs that start with a local diagram need the [optional control-point worksheet](references/registration.md). Ordinary imagery review starts with the ticket above.

![Inventory decisions and field handoff](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Example tickets](examples/tickets.csv) · [Synthetic observations](examples/completed.csv) · [Validation](VALIDATION.md) · [License](LICENSE)

[Full-size walkthrough and fixture transcript](../../visuals/asset-placement-review/)
