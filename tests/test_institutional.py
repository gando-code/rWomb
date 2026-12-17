"""Regression and adversarial tests for the public synthetic release."""

import copy
import unittest
from fractions import Fraction as F

from rwomb.verification import evaluate, population_variance, report, reversal_metric
from scripts.institutional import ROOT, build, encode, load_json, validate_register


class InstitutionalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.canonical = load_json(ROOT / "research/canonical-v7.json")
        cls.hypotheses = load_json(ROOT / "institutional/hypotheses.json")
        cls.sources = load_json(ROOT / "institutional/sources.json")
        cls.result = build(ROOT)

    def test_every_benchmark_distinguishes_witness(self):
        self.assertEqual(len(report()), 10)
        for case in report():
            with self.subTest(identifier=case["id"]):
                self.assertTrue(case["benchmark_pass"])
                self.assertFalse(case["comparator_flagged"])
                self.assertTrue(case["witness_flagged"])
                self.assertEqual(case["scientific_status"], "unvalidated_hypothesis")

    def test_unknown_id_fails(self):
        with self.assertRaises(KeyError):
            evaluate("A11")

    def test_original_names_and_sources(self):
        self.assertEqual(validate_register(self.canonical, self.hypotheses, self.sources), [])

    def test_rename_rejected(self):
        altered = copy.deepcopy(self.hypotheses)
        altered[0]["name"] = "replacement"
        self.assertTrue(validate_register(self.canonical, altered, self.sources))

    def test_invented_source_rejected(self):
        altered = copy.deepcopy(self.hypotheses)
        altered[0]["sources"] = ["invented"]
        self.assertTrue(validate_register(self.canonical, altered, self.sources))

    def test_claim_and_sensitive_data_rejected(self):
        for key, value in (("status", "validated"), ("dataset", "patient"), ("review", "approved")):
            altered = copy.deepcopy(self.hypotheses)
            altered[0][key] = value
            self.assertTrue(validate_register(self.canonical, altered, self.sources))

    def test_release_no_false_authorization(self):
        self.assertEqual(self.result["issues"], [])
        self.assertEqual(self.result["authorization"], "NOT_AUTHORIZED")
        self.assertEqual(self.result["scientific_validation"], "NONE")
        self.assertFalse(self.result["independent_assessment"])

    def test_control_inventory_not_assessment(self):
        controls = self.result["control_evidence"]
        self.assertEqual(len({c["control_id"] for c in controls}), 149)
        self.assertTrue(all(c["evidence_available"] for c in controls))
        self.assertTrue(all(c["formal_assessment"] == "not_assessed" for c in controls))

    def test_byte_reproducibility(self):
        self.assertEqual(encode(self.result), encode(build(ROOT)))

    def test_equal_weight_contrast_never_reverses(self):
        for i in range(11):
            w = F(i, 10)
            self.assertEqual(reversal_metric((w, w)), F(-1, 100))

    def test_variance_translation_invariant(self):
        for i in range(-5, 6):
            self.assertEqual(population_variance((F(i), F(i + 2))), F(1))

    def test_duplicate_sources_fail(self):
        self.assertTrue(validate_register(self.canonical, self.hypotheses, self.sources * 2))
