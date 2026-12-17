# Supply-chain risk management plan

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

Pin GitHub Actions to verified upstream commit SHA; Dependabot updates are proposals, not auto-approved. Pin direct and transitive Python tooling with wheel hashes; install binary-only with hash enforcement in CI. Review lock changes, license, source, advisories and review provenance. Use least-privilege job tokens and no persistent checkout credentials. Audit advisories daily; scanner outage is not a clean result. No third-party system trust assumed. Approve supplier and runner baseline with sponsor before federal deployment. Attestation job uses an isolated trusted-event identity and only consumes successful evidence artifacts. Remote signed provenance not yet verified. Scorecard runs read-only and does not publish to an external service.

Actionlint 1.7.12 and Gitleaks 8.30.1 Linux x64 binaries are downloaded from official GitHub releases and verified against pinned upstream SHA-256 digests before execution. Scope: action syntax, worktree and (in CI) full available Git history.
