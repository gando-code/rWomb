"""Finite mathematical properties and adversarial scope cases."""

import unittest
from datetime import date
from fractions import Fraction as F

from rwomb.frontier import (
    REQUIRED,
    FiniteContract,
    conservation_ledger,
    glue_sections,
    integrate,
    interval_decision,
    rank,
    scope_gate,
    topology,
    verify_relabel,
)
from scripts.frontier import build, encode


class FrontierTests(unittest.TestCase):
    def test_exact_polynomial_and_orientation(self):
        self.assertEqual(integrate((F(0), F(0), F(1)), F(0), F(1)), F(1, 3))
        self.assertEqual(integrate((F(1),), F(1), F(0)), F(-1))

    def test_exact_cancellation_vs_float(self):
        for exponent in range(27):
            scale = F(10) ** exponent
            self.assertEqual(conservation_ledger((scale, 1 / scale, -scale)), 1 / scale)
        self.assertEqual(float(10**26) + 1e-26 - float(10**26), 0.0)

    def test_reject_float(self):
        with self.assertRaises(TypeError):
            integrate((0.1,), F(0), F(1))
        with self.assertRaises(TypeError):
            conservation_ledger((0.1,))

    def test_rank(self):
        self.assertEqual(rank([[1, 2], [2, 4]]), 1)
        self.assertEqual(rank([[1, 2], [2, 5]]), 2)
        self.assertEqual(rank([[], []]), 0)
        with self.assertRaises(ValueError):
            rank([[1], []])

    def test_topological_distinctions(self):
        self.assertEqual(topology(((0,), (1,)))["betti"], (2, 0, 0))
        self.assertEqual(topology(((0, 1), (1, 2), (0, 2)))["betti"], (1, 1, 0))
        sphere = topology(((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)))
        self.assertEqual(sphere["betti"], (1, 0, 1))
        self.assertEqual(sphere["euler"], 2)
        self.assertTrue(sphere["chain_identity"])

    def test_invalid_facets(self):
        for facets in ((), ((1, 1),), ((0, 1, 2, 3),)):
            with self.assertRaises(ValueError):
                topology(facets)

    def test_contract_rejects_hidden_observation_change_and_bad_mapping(self):
        old = FiniteContract((F(1), F(2)), frozenset({(0, 1)}), REQUIRED)
        changed = FiniteContract((F(2), F(1)), old.edges, REQUIRED)
        self.assertIn("observation_changed", verify_relabel(old, changed, (0, 1)))
        self.assertTrue(verify_relabel(old, old, (0, 0)))
        self.assertTrue(verify_relabel(old, old, (False, True)))
        invalid = FiniteContract(old.values, frozenset({(0, 2)}), REQUIRED)
        self.assertTrue(verify_relabel(old, invalid, (0, 1)))

    def test_contract_preserves_extra_obligations(self):
        old = FiniteContract((F(1),), frozenset(), REQUIRED | {"extra_review"})
        new = FiniteContract(old.values, old.edges, REQUIRED)
        self.assertIn("obligation_removed", verify_relabel(old, new, (0,)))

    def test_scope_fail_closed(self):
        good = {"resource": F(0), "autonomy": F(0), "privacy": F(0), "ecology": F(0)}
        self.assertEqual(scope_gate(good), ())
        self.assertTrue(scope_gate({**good, "unknown": F(0)}))
        self.assertTrue(scope_gate({**good, "privacy": F(-1)}))
        self.assertTrue(scope_gate({**good, "privacy": 0}))
        self.assertEqual(
            scope_gate({**good, "privacy": F(1), "ecology": F(1)}), ("privacy", "ecology")
        )

    def test_gluing_conflicts_and_coverage(self):
        keys = frozenset({"x", "y"})
        self.assertEqual(glue_sections(({"x": F(1)}, {"y": F(2)}), keys), {"x": F(1), "y": F(2)})
        for sections in (({"x": F(1)},), ({"x": F(1)}, {"x": F(2), "y": F(0)})):
            with self.assertRaises(ValueError):
                glue_sections(sections, keys)

    def test_interval_abstention(self):
        self.assertEqual(interval_decision(F(0), F(1), F(1)), "WITHIN_DECLARED_BOUND")
        self.assertEqual(interval_decision(F(0), F(2), F(1)), "ABSTAIN")
        self.assertEqual(interval_decision(F(2), F(3), F(1)), "OUTSIDE_DECLARED_BOUND")
        self.assertEqual(interval_decision(F(2), F(1), F(1)), "INVALID")

    def test_input_sensitive_ledger(self):
        # Last term changes the answer for arbitrarily long finite synthetic lists.
        for n in (1, 5, 100):
            base = (F(0),) * n
            self.assertNotEqual(conservation_ledger(base), conservation_ledger((*base[:-1], F(1))))

    def test_daily_seed_and_scope(self):
        day = date(2026, 12, 18)
        result = build(day)
        self.assertEqual(encode(result), encode(build(day)))
        self.assertNotEqual(encode(result), encode(build(date(2026, 12, 19))))
        self.assertEqual(result["checks_passed"], 60)
        self.assertEqual(result["checks_total"], 60)
        self.assertEqual(result["scientific_validation"], "NONE")
        self.assertEqual(result["authorization"], "NOT_AUTHORIZED")
        self.assertFalse(result["rewrite_authorized"])
        self.assertFalse(result["hrl_promotion"])


if __name__ == "__main__":
    unittest.main()
