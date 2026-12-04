import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import unittest
import pandas as pd
from site_screening import screen_sites


class SiteScreeningTests(unittest.TestCase):
    def setUp(self):
        self.sites = pd.DataFrame([
            {"site_id":"S1","access_score":8,"constraint_score":7,"lon":72.86,"lat":19.08},
            {"site_id":"S2","access_score":6,"constraint_score":9,"lon":72.91,"lat":19.12},
        ])
        self.facilities = pd.DataFrame([
            {"facility_id":"F1","lon":72.88,"lat":19.10},
            {"facility_id":"F2","lon":72.93,"lat":19.14},
        ])

    def test_nearest_facility_and_score_are_created(self):
        result = screen_sites(self.sites, self.facilities)
        self.assertEqual(len(result), 2)
        self.assertTrue(result["distance_to_facility_m"].ge(0).all())
        self.assertTrue(result["screening_score"].between(1, 10).all())
        self.assertTrue(result["nearest_facility"].isin(["F1", "F2"]).all())

    def test_invalid_score_is_rejected(self):
        sites = self.sites.copy()
        sites.loc[0, "access_score"] = 11
        with self.assertRaisesRegex(ValueError, "access_score"):
            screen_sites(sites, self.facilities)

    def test_empty_facilities_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "At least one site"):
            screen_sites(self.sites, self.facilities.iloc[0:0])


if __name__ == "__main__":
    unittest.main()
