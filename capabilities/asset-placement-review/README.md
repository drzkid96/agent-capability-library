![Asset placement and imagery review technical header](media/header.png)

# Asset placement and imagery review

Two points can make a plan appear to fit perfectly. A third point that stayed out of the calculation can tell you whether the fit deserves to be used. This kit also keeps the asset location, the panorama camera, and the actual field observation separate.

```sh
python src/placement.py examples/local-grid.json
python src/review.py check examples/observation.json
```

Result: **P1 → (94, 204)**. A and B fit a scale of 2 and a rotation of 90°. C independently checks that fit. Move C's expected X by 0.10 with the sample tolerance of 0.05 and the tool returns **check-failed**, exits 2 and emits no asset positions.

| Starting data | Operation | Evidence |
| --- | --- | --- |
| Geographic lon/lat | Optional `src/project.py LONGITUDE LATITUDE TARGET_CRS` via pyproj | Projected X, Y and axis unit, with an area-of-use check |
| Plan and projected control pairs | Fit translation, uniform scale and rotation by least squares | Residual at each control, independent checks and accepted asset XY |
| Candidate location in WGS84 | `src/review.py links LATITUDE LONGITUDE HEADING` | A Maps search and Street View link |
| An actual observation | `src/review.py check RECORD.json` | Required fields, date, status and evidence-reference validation |

Supply projected coordinates and declare the units before fitting. Choose well-separated controls spanning the assets and held-out checks away from the fit baseline. A similarity transform assumes one scale, rotation and translation; warped scans, reflections and grid-to-ground corrections may require a different model. A zero residual on one checkpoint cannot certify an entire sheet. Keep author-supplied tolerance, source CRS/datum, projection choice, and evidence IDs with the private job record.

The [Claude in Chrome field-review guide](references/imagery.md) covers both map and panorama, imagery dates, occluded faces, multiple approaches and an actual on-site confirmation. It includes a paste-ready browser prompt. No credentials or external data are needed for the synthetic fixture.

![Asset placement and imagery review illustrated walkthrough](media/walkthrough.gif)

[Agent instructions](SKILL.md) · [Source](src/) · [Tests](tests/) · [Validation](VALIDATION.md) · [MIT license](LICENSE)

