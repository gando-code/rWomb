# STRIDE threat model and mitigations

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

| Threat | Example | Mitigation / evidence | Residual risk |
|---|---|---|---|
| Spoofing | Compromised maintainer credentials | MFA, review, owner access policy; settings pending | Account takeover |
| Tampering | Malicious contribution or dependency | Pinned actions, hash lock, review, SHA manifest | Authorized malicious change |
| Repudiation | Untraceable release | Git history, CI run IDs, planned signed tags | Unverified identity |
| Information disclosure | Credential or restricted dataset | Secret checks, scope restrictions, no persisted tokens | Unrecognized private data |
| Denial of service | CI quota, provider outage | Concurrency limits, backups, tabletop | Provider outage |
| Elevation of privilege | Write-enabled workflow | Read defaults, narrow CodeQL exception, no pull_request_target | Provider/runner compromise |

No offensive experiments or third-party testing. Threat model applies only to research software, not human or biological systems. Reassess if new services or material data types enter scope.
