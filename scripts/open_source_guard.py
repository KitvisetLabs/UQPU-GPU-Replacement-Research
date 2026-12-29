#!/usr/bin/env python3
"""Deterministic repository-record integrity checks, not legal/provenance audit."""
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "KitvisetLabs/UQPU-GPU-Replacement-Research"
# Fingerprint of the exact root LICENSE text adopted 2026-12-28.
# Read via UTF-8 with normalized line endings; any text change needs review.
LICENSE_SHA256 = "494f9b588cb539682c6050b5cbfb3b9a23e15a7de3ab185a4d600967d25c74e9"
REQUIRED = {
    "LICENSE": ("Apache License", "Version 2.0, January 2004"),
    "LICENSE-MIGRATION-PROPOSAL.md": (
        "Status: Apache License 2.0 adopted in the repository root on 2026-12-28.",
        "Apache-2.0", "MITNC-1.1", "LicenseRef-MITNC-1.1",
        "not OSI-approved Open Source", "does not retroactively revoke",
        "does not relicense third-party",
    ),
    "OPEN_SOURCE_PRINCIPLES.md": (
        "Fair and evidence-based enforcement", "Apache-2.0",
        "No repository statement can relicense",
    ),
    "NOTICE": ("Apache License, Version 2.0", "NOT automatically", "does not modify the license"),
    "docs/OPEN_SOURCE_PROTECTION_SYSTEM.md": (
        "Incident workflow", ".github/workflows/open-source-records.yml",
    ),
    "THIRD_PARTY_NOTICES.md": ("Third-Party Notices",),
    "PROVENANCE.yml": ("schema_version: 1", f'repository: "{REPOSITORY}"'),
}


def validate(records):
    errors = []
    for rel, markers in REQUIRED.items():
        content = records.get(rel)
        if content is None:
            errors.append(f"Missing or unreadable required record: {rel}")
            continue
        for marker in markers:
            if marker not in content:
                errors.append(f"Expected marker {marker!r} not found in {rel}")
    license_text = records.get("LICENSE")
    if license_text is not None and sha256(license_text.encode("utf-8")).hexdigest() != LICENSE_SHA256:
        errors.append("LICENSE differs from the adopted Apache-2.0 text; review any license change")
    notice = records.get("NOTICE")
    if notice is not None and notice.splitlines()[:1] != [REPOSITORY.split("/")[-1]]:
        errors.append("NOTICE heading does not identify the current repository")
    return errors


def regression_tests(records):
    # Verify fail-closed behavior using in-memory mutation, never changing the originals.
    for rel in REQUIRED:
        changed = dict(records)
        del changed[rel]
        if not validate(changed):
            raise AssertionError(f"Missing record not detected: {rel}")
    for rel, markers in REQUIRED.items():
        for marker in markers:
            changed = dict(records)
            changed[rel] = changed[rel].replace(marker, "<removed>")
            if not validate(changed):
                raise AssertionError(f"Missing marker not detected: {rel}, {marker!r}")
    changed = dict(records)
    changed["LICENSE"] += "\nUnauthorized additional license term.\n"
    if not validate(changed):
        raise AssertionError("Tampered license not detected")
    changed = dict(records)
    changed["NOTICE"] = "Incorrect repository\n" + changed["NOTICE"]
    if not validate(changed):
        raise AssertionError("Wrong NOTICE identity not detected")
    print("REGRESSION CHECKS: PASSED (missing records/markers, changed LICENSE, wrong NOTICE)")


def main():
    records = {}
    for rel in REQUIRED:
        try:
            records[rel] = (ROOT / rel).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            pass
    errors = validate(records)
    if errors:
        print("OPEN SOURCE RECORD CHECK: FAILED")
        for item in errors:
            print(f" - {item}")
        return 1
    if "--self-test" in sys.argv[1:]:
        regression_tests(records)
    print("OPEN SOURCE RECORD CHECK: PASSED")
    print("Required policy, license-history, third-party, NOTICE and provenance records are consistent.")
    print("LIMITATION: this is not a legal opinion, dependency/rights audit, ownership proof, or evidence of misconduct.")
    if 'audit_status: "template_only_not_yet_audited"' in records["PROVENANCE.yml"]:
        print("ACTION REQUIRED: complete PROVENANCE.yml and THIRD_PARTY_NOTICES.md before claiming a full provenance audit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
