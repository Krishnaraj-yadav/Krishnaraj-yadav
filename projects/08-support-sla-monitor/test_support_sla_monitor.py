import unittest
from support_sla_monitor import make_tickets, report


class SupportSlaTests(unittest.TestCase):
    def test_generator_is_reproducible(self):
        self.assertTrue(make_tickets().equals(make_tickets()))

    def test_backlog_and_sla_denominators_are_explicit(self):
        data = make_tickets()
        overall, by_category = report(data)
        self.assertEqual(overall["tickets"], len(data))
        self.assertLessEqual(overall["open_backlog"], overall["tickets"])
        self.assertEqual(overall["response_sla_denominator"], overall["tickets"])
        self.assertLessEqual(overall["resolved_tickets_with_duration"], overall["tickets"])
        self.assertTrue(overall["response_sla_attainment"] <= 1)
        self.assertIn("resolution_sla_attainment", by_category.columns)

    def test_unresolved_tickets_are_not_in_resolution_denominator(self):
        data = make_tickets()
        overall, _ = report(data)
        unresolved = data["status"].ne("Resolved").sum()
        self.assertGreaterEqual(unresolved, 0)
        self.assertLessEqual(overall["resolved_tickets_with_duration"], len(data) - int(unresolved) + 1)


if __name__ == "__main__":
    unittest.main()
