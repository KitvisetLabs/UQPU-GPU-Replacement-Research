#!/usr/bin/env python3
"""Deterministic repository-record checks; not a legal or full license scanner."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "LICENSE": "MITNC-1.1",
    "LICENSE-MIGRATION-PROPOSAL.md": "MITNC-1.1",
    "OPEN_SOURCE_PRINCIPLES.md": "Fair and evidence-based enforcement",
    "docs/OPEN_SOURCE_PROTECTION_SYSTEM.md": "Incident workflow",
    "THIRD_PARTY_NOTICES.md": "Third-Party Notices",
    "PROVENANCE.yml": "schema_version: 1",
}
errors = []
for rel, marker in REQUIRED.items():
    path = ROOT / rel
    if not path.is_file():
        errors.append(f"Missing required record: {rel}")
        continue
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeError:
        errors.append(f"Not valid UTF-8: {rel}")
        continue
    if marker not in content:
        errors.append(f"Expected marker {marker!r} not found in {rel}")

license_text = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").is_file() else ""
migration = (ROOT / "LICENSE-MIGRATION-PROPOSAL.md").read_text(encoding="utf-8") if (ROOT / "LICENSE-MIGRATION-PROPOSAL.md").is_file() else ""
if license_text and "LicenseRef-MITNC-1.1" not in license_text:
    errors.append("LICENSE must retain the declared custom SPDX identifier LicenseRef-MITNC-1.1")
if migration and ("not OSI-approved Open Source" not in migration and "not OSI" not in migration):
    errors.append("License migration record must disclose the custom license's non-OSI status")

if errors:
    print("OPEN SOURCE RECORD CHECK: FAILED")
    for item in errors:
        print(f" - {item}")
    sys.exit(1)

print("OPEN SOURCE RECORD CHECK: PASSED")
print("Core policy, license-history, third-party, and provenance records are present.")
print("LIMITATION: this check does not audit every dependency, establish ownership, detect copying, or determine anyone's beliefs or eligibility.")
provenance = (ROOT / "PROVENANCE.yml").read_text(encoding="utf-8")
if "audit_status: \"template_only_not_yet_audited\"" in provenance:
    print("ACTION REQUIRED: complete PROVENANCE.yml and THIRD_PARTY_NOTICES.md before claiming a full provenance audit.")
