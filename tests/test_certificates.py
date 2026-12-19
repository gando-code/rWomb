"""Adversarial checks for bounded proof and numerical certificate artifacts."""

import copy
import json
import unittest
from datetime import date
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from rwomb.certified import enclose, verify
from rwomb.proof_checker import check
from rwomb.proof_producer import produce
from rwomb.relational import Affine, Observable, State
from scripts.certificates import ROOT, build, check_baseline, encode, verify_report


class CertificateTests(unittest.TestCase):
    def test_all_fixed_polynomial_identities(self):
        self.assertEqual(check(produce()), {"theorems": 7, "exact_grid_points": 324})

    def test_proof_tampering(self):
        for edit in (
            lambda r: r.pop(),
            lambda r: r[0].update(theorem="untrusted"),
            lambda r: r[0]["normal_form"][0].__setitem__(1, 2),
            lambda r: r[0]["normal_form"][0][0].__setitem__(0, 99),
            lambda r: r[0]["normal_form"].append(r[0]["normal_form"][0]),
            lambda r: r[0]["normal_form"][0].__setitem__(1, True),
        ):
            records = produce()
            edit(records)
            with self.assertRaises(ValueError):
                check(records)

    def test_exact_square(self):
        certificate = enclose("sqrt", F(9, 16), F(1, 100))
        self.assertEqual(certificate["lower"], "3/4")
        self.assertEqual(verify(certificate), F(0))

    def test_irrational_square_root(self):
        certificate = enclose("sqrt", F(2), F(1, 10**14))
        self.assertLessEqual(verify(certificate), F(1, 10**14))
        self.assertLess(F(certificate["lower"]) ** 2, F(2))
        self.assertGreater(F(certificate["upper"]) ** 2, F(2))

    def test_exp_and_zero(self):
        for x in (F(0), F(1, 3), F(1)):
            certificate = enclose("exp", x, F(1, 10**14))
            self.assertLessEqual(verify(certificate), F(1, 10**14))
        self.assertEqual(verify(enclose("exp", F(0), F(1, 100))), 0)

    def test_numeric_tampering(self):
        for function, x in (("sqrt", F(2)), ("exp", F(1, 2))):
            cert = enclose(function, x, F(1, 1000))
            for edit in (
                {"lower": "0", "upper": "0"},
                {"steps": True},
                {"x": "01"},
                {"lower": "2", "upper": "1"},
                {"tolerance": "0"},
            ):
                with self.assertRaises(ValueError):
                    verify({**cert, **edit})

    def test_abstain_and_reject_unsupported(self):
        self.assertIsNone(enclose("sqrt", F(2), F(1, 10**20), 1))
        self.assertIsNone(enclose("exp", F(1), F(1, 10**20), 1))
        for fn, x in (("log", F(1)), ("sqrt", F(-1)), ("exp", F(2)), ("sqrt", 2.0)):
            with self.assertRaises(ValueError):
                enclose(fn, x, F(1, 10))

    def test_affine_composition_and_invariance(self):
        a = Affine("a", "b", ((F(2), F(3)), (F(1), F(2))), (F(4), F(5)))
        b = Affine("b", "c", ((F(0), F(-1)), (F(1), F(0))), (F(-1), F(2)))
        state = State("a", (F(-1), F(3)), ((F(4), F(-2)), (F(-2), F(1))))
        o = Observable("a", (F(3), F(2)), F(1, 2))
        self.assertEqual(a.then(b).state(state), b.state(a.state(state)))
        self.assertEqual(a.then(b).observable(o).measure(a.then(b).state(state)), o.measure(state))
        self.assertEqual(a.inverse().state(a.state(state)), state)

    def test_invalid_frames(self):
        with self.assertRaises(ValueError):
            Affine("a", "b", ((F(1), F(0)), (F(0), F(0))), (F(0), F(0)))
        with self.assertRaises(ValueError):
            State("a", (F(0), F(0)), ((F(1), F(1)), (F(0), F(1))))
        with self.assertRaises(ValueError):
            Observable("a", (F(1), 0.0))

    def test_report_reproducible_and_scope(self):
        day = date(2026, 12, 18)
        report = build(day)
        self.assertEqual(encode(report), encode(build(day)))
        self.assertNotEqual(encode(report), encode(build(date(2026, 12, 19))))
        result = verify_report(report)
        self.assertEqual(result["frame_checks"], 120)
        self.assertEqual(result["numerical_certificates"], 20)
        self.assertEqual(result["budget_exhaustion"], "ABSTAIN")
        self.assertFalse(result["scope"]["hrl_promotion"])

    def test_baseline_mismatch(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "synthetic.json"
            report = json.loads((ROOT / "research/baseline.json").read_bytes())
            path.write_bytes(encode(report))
            self.assertEqual(check_baseline(path)["trials"], 50000)
            report["results"][0]["gated_false_clear_count"] += 1
            path.write_bytes(encode(report))
            with self.assertRaises(ValueError):
                check_baseline(path)

    def test_report_fail_closed(self):
        report = build(date(2026, 12, 18))
        for edit in (
            lambda r: r.update(hrl_promotion=True),
            lambda r: r.update(hrl_promotion=0),
            lambda r: r["reference_frames"].pop(),
            lambda r: r["reference_frames"][0]["checks"].update(inverse_state=False),
            lambda r: r["numerical"][0]["certificates"].pop(),
            lambda r: r["numerical"][0]["certificates"][0].update(x="3"),
            lambda r: r.update(canonical_sha256="wrong"),
            lambda r: r.update(extra="unapproved"),
        ):
            bad = copy.deepcopy(report)
            edit(bad)
            with self.assertRaises(ValueError):
                verify_report(bad)


if __name__ == "__main__":
    unittest.main()
