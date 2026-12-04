"""Synthetic GIS screening demo. Coordinates are fictional and illustrative only."""
from pathlib import Path
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# Fictional points near Mumbai; not real assets or recommended sites.
sites = pd.DataFrame({
    "site_id": ["SITE-A", "SITE-B", "SITE-C", "SITE-D"],
    "access_score": [8, 6, 9, 5],       # 1 (poor) to 10 (good)
    "constraint_score": [7, 9, 5, 8],   # 1 (high constraint) to 10 (low constraint)
    "lon": [72.86, 72.91, 72.82, 72.95],
    "lat": [19.08, 19.12, 19.03, 19.16],
})
facilities = pd.DataFrame({
    "facility_id": ["FAC-1", "FAC-2"],
    "lon": [72.88, 72.93], "lat": [19.10, 19.14]
})
site_gdf = gpd.GeoDataFrame(sites, geometry=gpd.points_from_xy(sites.lon, sites.lat), crs="EPSG:4326")
facility_gdf = gpd.GeoDataFrame(facilities, geometry=gpd.points_from_xy(facilities.lon, facilities.lat), crs="EPSG:4326")

# Project to metres for distance calculations.
site_m = site_gdf.to_crs("EPSG:32643")
facility_m = facility_gdf.to_crs("EPSG:32643")
nearest = []
for _, site in site_m.iterrows():
    distances = facility_m.geometry.distance(site.geometry)
    idx = distances.idxmin()
    nearest.append((facility_m.loc[idx, "facility_id"], round(float(distances.loc[idx]), 1)))
site_gdf["nearest_facility"] = [x[0] for x in nearest]
site_gdf["distance_to_facility_m"] = [x[1] for x in nearest]
site_gdf["screening_score"] = (0.4 * site_gdf.access_score + 0.4 * site_gdf.constraint_score + 0.2 * (10 - (site_gdf.distance_to_facility_m / site_gdf.distance_to_facility_m.max() * 10))).round(2)
site_gdf.sort_values("screening_score", ascending=False).to_file(OUT / "candidate_site_screening.geojson", driver="GeoJSON")
site_gdf.drop(columns="geometry").sort_values("screening_score", ascending=False).to_csv(OUT / "candidate_site_screening.csv", index=False)
print(site_gdf[["site_id", "nearest_facility", "distance_to_facility_m", "screening_score"]].sort_values("screening_score", ascending=False).to_string(index=False))
