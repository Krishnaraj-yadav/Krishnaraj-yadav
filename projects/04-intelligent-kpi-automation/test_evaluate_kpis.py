import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import unittest
from evaluate_kpis import evaluate


class KpiEvaluatorTests(unittest.TestCase):
    def payload(self):
        return {"report_date":"2026-12-04","kpis":[
            {"name":"revenue","value":80,"threshold":90,"direction":"below"},
            {"name":"quality","value":99,"threshold":98,"direction":"below"},
        ]}

    def test_breaches_are_reported(self):
        result = evaluate(self.payload())
        self.assertEqual(result["alert_count"], 1)
        self.assertEqual(result["status"], "ATTENTION_REQUIRED")
        self.assertEqual(result["alerts"][0]["kpi"], "revenue")

    def test_no_breaches_returns_all_clear(self):
        payload = self.payload()
        payload["kpis"][0]["value"] = 95
        result = evaluate(payload)
        self.assertEqual(result["alert_count"], 0)
        self.assertEqual(result["status"], "ALL_CLEAR")

    def test_invalid_direction_is_rejected(self):
        payload = self.payload()
        payload["kpis"][0]["direction"] = "equal"
        with self.assertRaisesRegex(ValueError, "Unsupported direction"):
            evaluate(payload)

    def test_non_finite_value_is_rejected(self):
        payload = self.payload()
        payload["kpis"][0]["value"] = float("nan")
        with self.assertRaisesRegex(ValueError, "finite"):
            evaluate(payload)


if __name__ == "__main__":
    unittest.main()
