"""Synthetic GIS screening demo using projected metric distances."""
from pathlib import Path
import pandas as pd
import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
REQUIRED_SITE = {"site_id", "access_score", "constraint_score", "lon", "lat"}
REQUIRED_FACILITY = {"facility_id", "lon", "lat"}


def screen_sites(sites, facilities):
    missing_sites = REQUIRED_SITE.difference(sites.columns)
    missing_facilities = REQUIRED_FACILITY.difference(facilities.columns)
    if missing_sites:
        raise ValueError(f"Missing site columns: {', '.join(sorted(missing_sites))}")
    if missing_facilities:
        raise ValueError(f"Missing facility columns: {', '.join(sorted(missing_facilities))}")
    if sites.empty or facilities.empty:
        raise ValueError("At least one site and one facility are required.")

    site_data, facility_data = sites.copy(), facilities.copy()
    for frame, cols in [(site_data, ["lon", "lat", "access_score", "constraint_score"]),
                        (facility_data, ["lon", "lat"])]:
        for col in cols:
            frame[col] = pd.to_numeric(frame[col], errors="coerce")
        if frame[cols].isna().any().any():
            raise ValueError("Coordinates and scores must be numeric and non-missing.")

    if not site_data["site_id"].is_unique or not facility_data["facility_id"].is_unique:
        raise ValueError("Site and facility identifiers must be unique.")
    if not site_data["lon"].between(-180, 180).all() or not facility_data["lon"].between(-180, 180).all():
        raise ValueError("Longitude must be between -180 and 180.")
    if not site_data["lat"].between(-90, 90).all() or not facility_data["lat"].between(-90, 90).all():
        raise ValueError("Latitude must be between -90 and 90.")
    for col in ["access_score", "constraint_score"]:
        if not site_data[col].between(1, 10).all():
            raise ValueError(f"{col} must be between 1 and 10.")

    site_gdf = gpd.GeoDataFrame(
        site_data, geometry=gpd.points_from_xy(site_data.lon, site_data.lat), crs="EPSG:4326"
    )
    facility_gdf = gpd.GeoDataFrame(
        facility_data, geometry=gpd.points_from_xy(facility_data.lon, facility_data.lat), crs="EPSG:4326"
    )

    # UTM zone 43N is appropriate for this fictional Mumbai-region example.
    site_m, facility_m = site_gdf.to_crs("EPSG:32643"), facility_gdf.to_crs("EPSG:32643")
    nearest_ids, distances = [], []
    for _, site in site_m.iterrows():
        distance = facility_m.geometry.distance(site.geometry)
        nearest_idx = distance.idxmin()
        nearest_ids.append(facility_m.loc[nearest_idx, "facility_id"])
        distances.append(float(distance.loc[nearest_idx]))

    site_gdf["nearest_facility"] = nearest_ids
    site_gdf["distance_to_facility_m"] = [round(value, 1) for value in distances]
    max_distance = max(distances) if distances else 0
    proximity_score = (
        [10.0] * len(distances) if max_distance == 0
        else [10 * (1 - value / max_distance) for value in distances]
    )
    site_gdf["screening_score"] = (
        0.4 * site_gdf["access_score"]
        + 0.4 * site_gdf["constraint_score"]
        + 0.2 * pd.Series(proximity_score, index=site_gdf.index)
    ).round(2)
    return site_gdf.sort_values("screening_score", ascending=False)


def main():
    sites = pd.DataFrame({
        "site_id": ["SITE-A", "SITE-B", "SITE-C", "SITE-D"],
        "access_score": [8, 6, 9, 5],
        "constraint_score": [7, 9, 5, 8],
        "lon": [72.86, 72.91, 72.82, 72.95],
        "lat": [19.08, 19.12, 19.03, 19.16],
    })
    facilities = pd.DataFrame({
        "facility_id": ["FAC-1", "FAC-2"],
        "lon": [72.88, 72.93], "lat": [19.10, 19.14]
    })
    result = screen_sites(sites, facilities)
    OUT.mkdir(exist_ok=True)
    result.to_file(OUT / "candidate_site_screening.geojson", driver="GeoJSON")
    result.drop(columns="geometry").to_csv(OUT / "candidate_site_screening.csv", index=False)
    print(result[["site_id", "nearest_facility", "distance_to_facility_m", "screening_score"]].to_string(index=False))


if __name__ == "__main__":
    main()
