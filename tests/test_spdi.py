import unittest
from tools.spdi_audit import audit_org


class TestSpdi(unittest.TestCase):
    def test_compliance(self):
        full = {"privacy_policy_published": True, "prior_written_consent": True, "purpose_limitation": True, "grievance_officer_named": True, "documented_iso27001_or_equiv": True}
        self.assertEqual(audit_org(full), [])
        self.assertEqual(len(audit_org({})), 5)


if __name__ == "__main__":
    unittest.main()
