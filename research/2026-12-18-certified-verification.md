# 2026-12-18 — Restricted proof-carrying verification evidence

**Scope:** public-safe abstract mathematical verification only. No material change to biological
or physical feasibility, HRL/TRL, ethics, clinical or security authorization. All ten original
v7.0 capability names, hypotheses, earlier evidence logs and baseline are preserved.

## Local executed results (developer verification)

| Check | Result |
|---|---|
| Fixed polynomial identity certificates | 7/7, 324 exact grid points; separate producer/checker algorithms |
| Classical finite affine transformations | 120/120 checks across A01–A10, including false-equivalence adversarial cases |
| Certified rational intervals | 20/20 accepted, exact symbolic squares when available; largest interval width 1/131072 |
| Precision exhaustion | ABSTAIN; no numerical estimate |
| Institutional benchmark | 10/10; 149 evidence references, zero independent control assessments; NOT_AUTHORIZED |
| Date-seeded frontier benchmark | 60/60 |
| Historical regression | 50,000 synthetic trials, seed 42, all ten original result records exactly matched |
| Ruff 0.17.7 | lint and formatting passed |
| Unit tests | 46/46 |
| Bandit medium+ severity/confidence | zero reported findings |
| Strict hash-locked dependency audit | 39 packages; no reported known vulnerabilities |

Evidence snapshot: [certificate JSON](certificates/2026-12-18.json) and
[SHA-256 digest](certificates/2026-12-18.sha256.json).
SHA-256 of certificate JSON: `7ac222af8b759aa1690b59bba744266d100fd0898e5165957ecd188afbeabe01`.
Two independently generated outputs for this date were byte-identical.
SHA-256 of the baseline results array with this extension's sorted/indented canonical
serialization: `17796f77c7f69dae7a69e692a5b75e6438c69b6c6c4b7fdc047fa52de5512830`
(encoding differs from earlier reported baseline digest; no results changed).

## Primary technical references checked

Lean official language reference: [Validating a Lean proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
and [External kernels](https://lean-lang.org/doc/reference/latest/External-Kernels/) describe
separate kernel replay and independent implementations including Nanoda/lean4lean.
[Lean 4.35.0 release notes, 2026-10-12](https://lean-lang.org/doc/reference/latest/releases/v4.35.0/)
describe Lake check/comparator tooling. These are software documentation, not peer-reviewed
scientific or biological evidence. No Lean or Rocq compiler was installed in the local execution
environment; no claim of executed proof-assistant compilation. The proposed external-kernel
and cross-foundation replication process requires approved, pinned tools and expert review.

The new checks run in the existing daily GitHub pipeline on PR, main push, dispatch and schedule.
No paid tool, new runtime dependency, external research data, self-modification, automated
scientific readiness promotion, or outreach was introduced. The hosted run and artifact
attestation must be checked separately from this local evidence. See
[verification scope and limitations](../institutional/09_Certified_Verification.md).
