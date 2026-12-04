import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import unittest
import pandas as pd
from analyze_retail import analyze


class RetailAnalysisTests(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            {"order_id":"O1","customer_id":"C1","order_date":"2025-01-01","order_amount":100,"status":"Delivered"},
            {"order_id":"O2","customer_id":"C1","order_date":"2025-01-02","order_amount":50,"status":"Returned"},
            {"order_id":"O3","customer_id":"C2","order_date":"2025-01-03","order_amount":80,"status":"Cancelled"},
            {"order_id":"O4","customer_id":"C2","order_date":"2025-02-03","order_amount":60,"status":"Pending"},
        ])

    def test_monthly_kpis_and_customer_revenue(self):
        checks, monthly, customers = analyze(self.sample())
        jan = monthly.loc[monthly["month"] == "2025-01"].iloc[0]
        self.assertEqual(jan["delivered_revenue"], 100)
        self.assertEqual(jan["delivered_aov"], 100)
        self.assertAlmostEqual(jan["return_rate"], 0.5)
        c1 = customers.loc[customers["customer_id"] == "C1"].iloc[0]
        self.assertEqual(c1["delivered_revenue"], 100)
        self.assertEqual(checks["row_count"], 4)

    def test_duplicate_order_id_fails(self):
        data = pd.concat([self.sample(), self.sample().iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "Data quality checks failed"):
            analyze(data)

    def test_invalid_status_fails(self):
        data = self.sample()
        data.loc[0, "status"] = "Unknown"
        with self.assertRaisesRegex(ValueError, "Data quality checks failed"):
            analyze(data)


if __name__ == "__main__":
    unittest.main()
