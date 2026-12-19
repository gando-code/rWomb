# Daily research and evidence change control

**rWomb | Institutional research edition | 2026-12-16 | v0.1**

The daily GitHub workflow runs lint, formatting, tests and a 5,000-trial synthetic stress audit, storing a dated artifact. A separate daily research process should screen new credible papers and official funding/partner sources and update a dated evidence log only with genuine findings; where none, record sources checked and no material change. Never fabricate a result, automatically contact institutions, or claim human biological efficacy. Changes to assumptions require rationale and rerun. Daily review must preserve previous evidence and avoid claiming clinical validity. Secure public data only, no secrets or personal info. Use branch protection and independent reviewer when available. GitHub schedules may be delayed or disabled; monitor last successful run.

Cybersecurity assurance is separately documented in [the compliance package](../compliance/README.md). Daily CI evidence, weekly CodeQL and Scorecard, and the ongoing research task do not constitute accreditation.

### Frontier extension

The scheduled workflow also runs `python -m scripts.frontier`. Its UTC-date-derived seed,
fixed regression comparators and six families of checks produce an independent JSON report
and digest. A passing report is not a readiness promotion; the runner has no write authority.
New research or model candidates must be evaluated against the documented evidence and
[falsification gates](../institutional/08_Frontier_Assurance.md) before reviewed changes.
Never replace a baseline or widen the approved research boundary because of an automatic score.

### Restricted proof-carrying verification extension

Each scheduled or push run produces and independently replays the fixed theorem and numerical
certificate artifact, tests finite frame transformations, and compares the original seed-42
synthetic results to the preserved baseline. A mismatch blocks attestation rather than updating
the baseline automatically. See [restricted verification](../institutional/09_Certified_Verification.md).
