"""Negative and positive developer assurance tests."""

import copy
import unittest

from scripts.readiness import ROOT, load_json, run, validate_oscal, workflow_issues


class ReadinessTests(unittest.TestCase):
    def test_repository_integrity(self):
        report, bom = run(ROOT)
        self.assertEqual(report["issues"], [])
        self.assertEqual(report["authorization"], "NOT_AUTHORIZED")
        self.assertEqual(report["baseline_control_count"], 149)
        self.assertEqual(len(bom["components"]), report["locked_tool_count"])
        self.assertFalse(report["independent_assessment"])

    def test_unpinned_action_rejected(self):
        workflow = {
            "on": {"push": None},
            "permissions": {"contents": "read"},
            "jobs": {"a": {"steps": [{"uses": "actions/checkout@main"}]}},
        }
        self.assertTrue(any("not pinned" in x for x in workflow_issues("bad.yml", workflow)))

    def test_privilege_and_untrusted_trigger_rejected(self):
        workflow = {
            "on": {"pull_request_target": None},
            "permissions": {"contents": "write"},
            "jobs": {},
        }
        self.assertGreaterEqual(len(workflow_issues("bad.yml", workflow)), 2)

    def test_bad_oscal_rejected(self):
        path = ROOT / "compliance/oscal"
        schema = load_json(path / "nist-ssp-schema-v1.1.3.json")
        invalid = copy.deepcopy(load_json(path / "rwomb-ssp.json"))
        del invalid["system-security-plan"]["metadata"]
        self.assertTrue(validate_oscal(invalid, schema))

    def test_bad_oscal_token_rejected(self):
        path = ROOT / "compliance/oscal"
        schema = load_json(path / "nist-ssp-schema-v1.1.3.json")
        invalid = copy.deepcopy(load_json(path / "rwomb-ssp.json"))
        invalid["system-security-plan"]["control-implementation"]["implemented-requirements"][0][
            "control-id"
        ] = "invalid token!"
        self.assertTrue(validate_oscal(invalid, schema))


if __name__ == "__main__":
    unittest.main()
