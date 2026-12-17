# Security assessment plan (SAP)

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

**Scope:** proposed research boundary; self-testing methods are inspect, interview (pending), test and compare. Independent assessor TBD. Sample evidence must identify commit and UTC; record method, expected/actual result, tool version, artifacts, exception and reviewer. Tests only on owned/authorized assets.

| Test | Objective | Method | Acceptance |
|---|---|---|---|
| T01 | Integrity of baseline/SSP | Verify source digests, schema, exact inventory parity | All checks pass; no missing IDs |
| T02 | Workflow security | Inspect YAML, fixed SHA, safe trigger, narrow permissions, no persistent credentials | No unpinned actions or unexpected writes |
| T03 | Source integrity | Regression, Ruff, Bandit and CodeQL | Failures and alerts investigated, no unsupported pass |
| T04 | Supply chain | Lock hashes, SBOM, pip-audit, dependency review | Integrity and dependency findings triaged |
| T05 | Secrets | Gitleaks and owner-native settings check | No confirmed finding; false positives documented privately |
| T06 | Account governance | Owner reviews MFA, access and rules evidence | Independent reviewer verifies; no personal screenshots public |
| T07 | Continuity and IR | Tabletop and clean-room recovery exercise | Outcome recorded; no external systems tested |
| T08 | Boundary | Data inventory, provider evidence, reviewer inspection | No regulated data; scope reapproval on expansion |

This is a developer test plan, not a NIST 800-53A full assessment. Sponsor and independent assessor choose control-specific assessment objectives and sampling.
