# Continuous monitoring strategy

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

| Frequency | Activity | Owner |
|---|---|---|
| Push and PR | Lint, tests, policy evidence, dependency review, secrets, CodeQL | CI maintainer |
| Daily | Re-run policy evidence, synthetic model, SAST, locked dependency audit, secrets | CI maintainer |
| Weekly | Review advisories, tool updates, CodeQL and OpenSSF Scorecard schedule | Maintainer |
| Monthly | Account access, settings, open POA&M review; artifact recovery sample | Owner + reviewer |
| Significant change | Reassess boundary, data, threats, controls and authorization impact | Sponsor / owner |

Preserve public-safe artifacts 30 days; archive longer only according to sponsor records policy. Alert owners privately for exposure. Failed, skipped or stale evidence is not a pass. A delayed/disabled schedule is a failure of monitoring until investigated. Daily research automation previously configured is independent of this security CI. No automatic deployment or closure of findings.

Authenticated successful default-branch push/scheduled checks produce artifact attestations in a separate no-checkout/no-shell job; verify provenance with GitHub CLI before using evidence. No attestations claimed until remote runs are verified.
