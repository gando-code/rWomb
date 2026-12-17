"""Regression and invariant checks for the synthetic software only."""

import unittest

from rwomb.engine import SCENARIOS, archive_survival, proxy, stress_test


class EngineTests(unittest.TestCase):
    def test_all_capabilities_bounded_and_reproducible(self):
        for key in SCENARIOS:
            with self.subTest(key=key):
                result = stress_test(key, 500, 123)
                self.assertEqual(result, stress_test(key, 500, 123))
                self.assertGreaterEqual(result["mean_proxy"], 0)
                self.assertLessEqual(result["mean_proxy"], 1)
                self.assertLessEqual(result["gated_accept_count"], result["naive_accept_count"])
                self.assertLessEqual(
                    result["gated_false_clear_count"], result["naive_false_clear_count"]
                )

    def test_proxy_corners(self):
        for item in SCENARIOS.values():
            for s in (0.0, 0.5, 1.0):
                for n in (0.0, 0.5, 1.0):
                    self.assertTrue(0 <= proxy(item.mechanism, s, n) <= 1)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            stress_test("A01", 0)
        with self.assertRaises(ValueError):
            proxy("archive", float("nan"), 0)
        with self.assertRaises(ValueError):
            archive_survival(-0.1, 100)

    def test_finite_horizon(self):
        self.assertEqual(archive_survival(0.2, 0), 1)
        self.assertLess(archive_survival(0.01, 1000), archive_survival(0.01, 100))
        self.assertEqual(archive_survival(1, 1), 0)


if __name__ == "__main__":
    unittest.main()
