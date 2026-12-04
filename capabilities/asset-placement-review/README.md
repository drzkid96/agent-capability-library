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

**handoff/decisions.csv** accounts for every original ticket. **candidate-edits.geojson** contains positioned candidates for a GIS review layer. **field-visits.csv** contains unresolved items. Import reviewed points into a CAD basemap only after projecting to its declared CRS and units. A camera pin is a search aid. A missing street-level view or an unreadable face routes to field review.

Each input row represents one candidate question. To review a longer corridor, assign a separate ID to each approach/feature or inventory record and name the limits. These tools do not discover every object in imagery. A reviewer or browser-capable agent inspects the views. The synthetic demo never contacts a map service.

### If the source is an unregistered sketch

Only jobs that start with a local diagram need the [optional control-point worksheet](references/registration.md). Ordinary imagery review starts with the ticket above.

![Inventory decisions and field handoff](media/walkthrough.gif)

[Agent skill](SKILL.md) · [Example tickets](examples/tickets.csv) · [Synthetic observations](examples/completed.csv) · [Validation](VALIDATION.md) · [License](LICENSE)
