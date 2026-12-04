# QGIS inspection guide

1. Run `python src/site_screening.py` to generate `outputs/candidate_site_screening.geojson`.
2. In QGIS, use Layer → Add Layer → Add Vector Layer and select the GeoJSON file.
3. Set the project CRS to EPSG:32643 for projected distance inspection, or reproject the layer as needed.
4. Style by `screening_score` using a graduated renderer.
5. Label features using `site_id`; inspect `nearest_facility` and `distance_to_facility_m` in the attribute table.
6. Keep the synthetic-data warning visible in any exported map.

The example is for learning GIS workflows only. Do not use these coordinates or scores for real engineering decisions.
