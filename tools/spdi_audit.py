#!/usr/bin/env python3
"""Audit organizational security configurations against IT (SPDI) Rules 2011 baselines."""
import json
from pathlib import Path

REQUIRED_CONTROLS = [
    ("privacy_policy_published", "Rule 4: Accessible privacy policy for handling personal information"),
    ("prior_written_consent", "Rule 5: Obtain consent before collecting Sensitive Personal Data"),
    ("purpose_limitation", "Rule 5(2): Collect SPDI only for lawful, connected purpose"),
    ("grievance_officer_named", "Rule 5(9): Designate Grievance Officer and publish contact details"),
    ("documented_iso27001_or_equiv", "Rule 8: Documented reasonable security practices (e.g., IS/ISO/IEC 27001)"),
]


def audit_org(config: dict) -> list[str]:
    return [desc for key, desc in REQUIRED_CONTROLS if not bool(config.get(key))]


if __name__ == "__main__":
    orgs = json.loads(Path("samples/org_policies.json").read_text(encoding="utf-8"))
    for org in orgs:
        gaps = audit_org(org)
        print(f"{org['org']}: {'COMPLIANT' if not gaps else f'{len(gaps)} gaps'}")
        for g in gaps:
            print("  -", g)
