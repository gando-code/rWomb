# rWomb | Reproductive Autonomy & Regenerative Health Research

An open, nonclinical research portfolio connecting ovarian reserve, reproductive tissue health, autonomy and systemic aging. The long-range vision is preserved as a map of falsifiable hypotheses; clinical efficacy, indefinite lifespan, infinite fertility, and zero-risk interventions are **not demonstrated**.

## Start here
- [Portfolio index](docs/00_Portfolio_Index.md)
- [Institutional teaser](docs/01_Sovereign_Institutional_Teaser.md)
- [Ten capability dossiers](docs/09_Capability_Dossiers.md)
- [120-day pilot](docs/12_Pilot_Statement_of_Work.md)
- [Assurance engine](docs/15_Assurance_Architecture.md)
- [Research references](docs/13_Research_References.md)
- [Governance](docs/10_Ethics_Governance.md)

## Reproduce
The synthetic runtime uses Python 3.11+ and no runtime dependencies. For the complete security and research test suite use Python 3.12 on Linux in an isolated virtual environment.
```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements-security.txt
ruff check .
ruff format --check .
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m rwomb --trials 5000
```
Daily CI executes validation, not new scientific experiments. Results are dimensionless synthetic exercises only; code does not optimize or design biological treatments. This public repository contains no personal genomic data or clinical protocols.

License: Apache-2.0 for original materials. See [IP strategy](docs/06_IP_Research_Security.md). No affiliations, endorsement or funding implied.

[View the ten-panel concept atlas](docs/16_Visual_Storyboard.md) (AI-generated illustration; not evidence).

## Canonical v7.0 hypotheses and cybersecurity readiness

[Original capability registry](research/canonical-v7.json): all ten original names retained without substituting the supporting research tracks. They are unvalidated hypotheses, not operational biological capabilities.

[Cybersecurity authorization readiness package](compliance/README.md): NIST RMF planning, full preliminary LOW baseline inventory, OSCAL draft, hash-locked CI and security evidence. No ATO, CMMC, FedRAMP or independent assessment is claimed. No CUI/FCI, patient data, or clinical deployment.

## Institutional verification v0.2.0
[Start the institutional review](institutional/README.md). All ten original names remain
unchanged; exact-arithmetic counterexamples and control evidence-availability checks are
developer verification only. Run `PYTHONPATH=src python -m scripts.institutional` to produce
the reproducible versioned report and SHA-256 digest. No scientific or security authorization
claim is promoted by passing these checks.

## Frontier mathematical assurance extension v0.1.0

[NPCC-TCA / VERITAS research tracks](institutional/08_Frontier_Assurance.md) add exact rational
checks, finite homology, typed finite rewrite contracts, noncompensating scope guards, local
consistency and uncertainty abstention without replacing the ten v7.0 hypotheses.
Run `PYTHONPATH=src python -m scripts.frontier` for a date-seeded 60-check synthetic report.
Daily CI runs this extension; it does not autonomously rewrite code, prove biological efficacy,
establish universal complexity improvements, promote HRL/TRL or issue authorization.

## Restricted proof-carrying verification v0.1.0

[Verification architecture and external-kernel roadmap](institutional/09_Certified_Verification.md):
seven checkable polynomial identities, finite affine reference-frame counterexamples
for all ten IDs, and bounded rational square-root/exponential enclosures with explicit
error certificates and abstention. Generate and independently replay artifacts:
```sh
PYTHONPATH=src python -m scripts.certificates --date 2026-12-18
PYTHONPATH=src python -m scripts.certificates --verify verification-output/certificates.json
```
The daily pipeline also compares the existing 50,000 synthetic trials against the preserved
seed-42 baseline. No Lean compilation, general quantum reference-frame theorem, biological
validation, independent institutional review or security authorization is claimed.
