# Owner security settings and sponsor readiness checklist

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

### Repository settings (owner action, not asserted enabled)
- [ ] Enforce strong MFA/passkey for all privileged account access; review recovery and tokens.
- [ ] Settings → Code security: enable Dependabot alerts and security updates, secret scanning and push protection, private vulnerability reporting, where available.
- [ ] Settings → Actions: default workflow token read-only; restrict approved actions; disable approvals by Actions unless explicitly justified.
- [ ] Ruleset for main: disallow force pushes/deletion; require security CI after it completes successfully; require independent reviews once another authorized reviewer is available. Account for daily research automation through reviewable PRs or approved maintainer process.
- [ ] Verify CodeQL advanced workflow runs successfully; avoid conflict with default configuration.
- [ ] Export dependency graph SBOM; verify settings via authorized CLI or UI; keep sensitive account settings evidence private.
- [ ] Optional owner CLI: install GitHubSecurityLab/gh-secure, inspect `gh secure --help` and reviewed settings prior to enabling security features. 

### Formal authorization gates
- [ ] Identify requesting agency and government system owner/Authorizing Official.
- [ ] Agree on environment, boundary, FIPS category, relevant overlays and common control inheritance.
- [ ] Assign independent SCA, ISSO and risk owner; finalize SSP, SAP, SAR and POA&M.
- [ ] Resolve or formally accept findings; submit package and await written decision.
- [ ] Establish ongoing monitoring and incident reporting obligations.

No formal authorization, certification or control satisfaction is self-issued. IATT/cATO/FedRAMP/CMMC are distinct scope-dependent pathways, not interchangeable.
