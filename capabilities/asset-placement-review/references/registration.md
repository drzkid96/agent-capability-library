# Register a local sketch only when the job needs it

Supply planar source and target coordinates, drawing units, well-separated fit controls, an independent check and a tolerance set by the job owner. Run `python src/placement.py examples/local-grid.json`. The sample fits scale 2 and rotation 90°. It returns P1 at (94, 204). Moving check C by 0.10 with a 0.05 tolerance withholds all asset coordinates.

Use `python src/project.py LONGITUDE LATITUDE TARGET_CRS` to project geographic values into a specified projected CRS with the optional pyproj dependency. Its axis order differs from the LATITUDE LONGITUDE signature for src/review.py links. The projection checks the published CRS area of use. Record source datum, units and projection choice before import.

The similarity fit models rotation, translation and uniform scale. Use distributed independent checks spanning the features. A single passing residual cannot establish survey accuracy. A reviewed street-level observation still needs a position derived from the asset itself.
