import unittest
from cohort_analysis import analyse, make_data


class CohortAnalysisTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        self.assertTrue(make_data().equals(make_data()))

    def test_retention_is_bounded_and_starts_at_one(self):
        retention, customers = analyse(make_data())
        self.assertTrue(((retention >= 0) & (retention <= 1)).all().all())
        self.assertTrue((retention.iloc[:, 0] == 1).all())
        self.assertFalse(customers.empty)

    def test_customer_summary_has_expected_measures(self):
        _, customers = analyse(make_data())
        self.assertTrue({"orders", "revenue", "avg_order_value"}.issubset(customers.columns))
        self.assertTrue((customers["orders"] >= 1).all())


if __name__ == "__main__":
    unittest.main()
