# 03 — Civil Infrastructure Site Intelligence (GIS)

**Role alignment:** Business Analyst · Operations Analyst · Infrastructure Analyst  
**Tools:** QGIS, Python, GeoPandas, Shapely

## Business problem
Infrastructure planning teams need a transparent first-pass method to screen candidate sites against access, proximity and environmental constraints.

## Demonstration
This project creates fictional candidate sites and fictional facility/constraint points around a Mumbai-like coordinate frame, then calculates nearest-facility distances and a simple weighted screening score.

## Run
```bash
python -m pip install -r requirements.txt
python src/site_screening.py
python -m unittest -v test_site_screening.py
```

Open `outputs/candidate_site_screening.geojson` in QGIS to style and inspect the results.

## Important
All points are synthetic demonstration coordinates and do not represent real properties, project assets, environmental boundaries or official planning data. The score is a teaching example, with proximity normalised against the candidate sites in the current run; it is not a statutory suitability assessment or engineering recommendation. Real projects require verified datasets, field surveys, statutory clearances and qualified professional review.
