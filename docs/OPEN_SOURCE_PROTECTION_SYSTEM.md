# Open Source Protection System — Technical Blueprint

**Status:** implementation plan plus repository-level baseline checks. This document does not claim that every control below is already deployed.

## 1. Goals and boundaries

Protect authorship, provenance, license compliance, contributor safety, project integrity, and the ability to audit public development. Controls must be proportionate and based on verifiable actions, not beliefs, identity, employer, nationality, choice of AI tool, or criticism of open source.

This system cannot technically prevent every public clone or guarantee that a person will not read public source code. It can improve traceability, deter misrepresentation, detect certain policy violations, protect privileged infrastructure, and support lawful enforcement.

## 2. Threat model

| Threat | Evidence | Proportionate response |
|---|---|---|
| Copyright/license notice removal | Diff, release artifact, source comparison | Preserve evidence; request correction; legal review |
| False authorship or provenance claim | Commit history, signed statements, timestamps | Attribution correction and documented dispute |
| Unlicensed third-party dependency | Dependency inventory, upstream license | Block release pending review or replace dependency |
| Secret/key leakage | Secret-scanning alert | Revoke/rotate credentials; incident response |
| Malicious dependency or workflow change | PR diff, lockfile, workflow audit | Require review; pin dependencies; revert if confirmed |
| Unauthorized infrastructure/API use | Access logs and authorization records | Revoke only affected credentials/scopes; investigate |
| Harassment, retaliation, or contributor impersonation | Reports and platform evidence | Safety process, moderation, appeal |

## 3. Repository controls

Recommended baseline for each GitHub repository:
1. Protect the default branch; require pull requests and at least one independent review for sensitive changes.
2. Require status checks before merge; prohibit force-push and deletion of the default branch.
3. Add CODEOWNERS for LICENSE, security workflows, release configuration, dependency manifests, and provenance records.
4. Enable secret scanning and push protection where available; rotate exposed credentials immediately.
5. Enable Dependabot alerts and review dependency updates before merging.
6. Pin third-party GitHub Actions to full commit SHAs for production workflows; review upgrades.
7. Sign release tags and publish checksums for release artifacts where practical.
8. Generate an SBOM for distributable software and retain build/release provenance.
9. Preserve upstream notices and maintain THIRD_PARTY_NOTICES.md and PROVENANCE.yml.
10. Keep a public, documented correction and appeal path for attribution or license disputes.

These settings require repository-owner configuration in GitHub; adding this document alone does not switch them on.

## 4. Provenance and attribution

For every imported or vendored component, record:
- component name, version, source URL and retrieval date;
- copyright and author notices;
- exact license identifier and a copy/link to its license text;
- local modifications and patch references;
- whether redistribution is permitted and any notice/source obligations.

For original project contributions, retain pull requests, commit history, contributor identity as voluntarily supplied, and applicable contribution terms. Never infer authorship from an AI detector or treat an AI-generated-content score as proof.

## 5. Automated repository guard

The workflow in .github/workflows/open-source-compliance.yml runs a deterministic, local Python check. It verifies the presence and consistency of core policy, license-history, and provenance records. It is a documentation-integrity gate, not a legal opinion, a complete license scanner, an AI-user detector, or proof of misconduct.

A failing check should identify a missing or inconsistent project record. Maintainers should fix the record or document an approved exception; the check must not automatically accuse or blacklist a person.

## 6. Incident workflow

1. Receive a report privately where personal or security-sensitive data is involved.
2. Preserve relevant public URLs, commit IDs, release hashes, timestamps, and exact license clauses.
3. Separate confirmed facts, allegations, and unknowns.
4. Check ownership and third-party rights before asserting infringement.
5. Notify the affected party when appropriate and allow a reasonable response.
6. Choose the narrowest effective remedy: attribution correction, notice restoration, dependency replacement, credential revocation, takedown request, or legal escalation.
7. Record the decision, rationale, evidence retention period, and appeal route.
8. Publish a redacted incident summary when doing so does not expose reporters, secrets, or private data.

## 7. Privacy and anti-abuse safeguards

Do not scrape private accounts, collect sensitive personal data, fingerprint users, infer beliefs, or monitor AI-tool usage to decide whether someone deserves access to publicly licensed code. Do not automatically deny access based on a person's opinions. Infrastructure access may be controlled by explicit, published service terms, least-privilege permissions, rate limits, and abuse evidence.

## 8. Licensing reality

A custom use-restricted license such as MITNC-1.1 is not OSI Open Source. A public repository is not automatically an OSI Open Source project. If a component is released under an OSI-approved license, its grant cannot be narrowed by this policy after the fact; preserve all existing grants and third-party terms. Obtain qualified legal review before changing licensing or sending enforcement notices.

## 9. Rollout checklist

- [ ] Confirm ownership and licensing authority for every file and contribution.
- [ ] Complete THIRD_PARTY_NOTICES.md and PROVENANCE.yml.
- [ ] Review LICENSE and LICENSE-MIGRATION-PROPOSAL.md against actual repository contents.
- [ ] Configure branch protection, CODEOWNERS, secret scanning, and dependency alerts.
- [ ] Review workflow permissions and pin external actions.
- [ ] Test the compliance workflow with a deliberate missing-record test in a branch.
- [ ] Publish reporting and appeal contacts.
- [ ] Review the controls at least every six months and after a material incident.
