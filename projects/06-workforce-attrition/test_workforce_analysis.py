import unittest
from workforce_analysis import build_data, rate_table


class WorkforceAnalysisTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        self.assertTrue(build_data().equals(build_data()))

    def test_attrition_rates_are_bounded(self):
        data = build_data()
        table = rate_table(data, "department")
        self.assertTrue(table["attrition_rate"].between(0, 1).all())
        self.assertEqual(int(table["headcount"].sum()), len(data))
        self.assertEqual(int(table["leavers"].sum()), int(data["left_company"].sum()))

    def test_employee_ids_are_unique(self):
        data = build_data()
        self.assertTrue(data["employee_id"].is_unique)


if __name__ == "__main__":
    unittest.main()
