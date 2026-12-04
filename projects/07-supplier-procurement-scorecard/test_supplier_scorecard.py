import unittest
import pandas as pd
from supplier_scorecard import generate_orders, scorecard


class SupplierScorecardTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        self.assertTrue(generate_orders().equals(generate_orders()))

    def test_kpis_are_valid(self):
        result = scorecard(generate_orders())
        self.assertTrue(result["on_time_rate"].between(0, 1).all())
        self.assertTrue(result["defect_rate"].between(0, 1).all())
        self.assertTrue(result["illustrative_score"].between(0, 100).all())
        self.assertTrue((result["orders"] > 0).all())

    def test_missing_columns_raise_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            scorecard(pd.DataFrame({"po_id": ["PO-1"]}))


if __name__ == "__main__":
    unittest.main()
