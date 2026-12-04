import csv
import unittest
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "sales_sample.csv"


class SalesDatasetTests(unittest.TestCase):
    def test_dataset_has_unique_orders_and_two_years(self):
        with DATA.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 240)
        ids = [row["order_id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        years = {date.fromisoformat(row["order_date"]).year for row in rows}
        self.assertEqual(years, {2024, 2025})

    def test_numeric_fields_are_valid(self):
        with DATA.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        for row in rows:
            self.assertGreater(int(row["quantity"]), 0)
            self.assertGreaterEqual(float(row["unit_price"]), 0)
            self.assertGreaterEqual(float(row["unit_cost"]), 0)
            self.assertLessEqual(float(row["unit_cost"]), float(row["unit_price"]))


if __name__ == "__main__":
    unittest.main()
