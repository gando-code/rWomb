# rWomb cybersecurity authorization readiness
**Status: developer self-assessment and preliminary planning only — not authorized.**
No independent assessor, Authorizing Official, government tenant, CUI capability or FedRAMP authorization is claimed. Initial scope is open-source nonclinical research software, public data and synthetic simulations, not the ten speculative biological capabilities themselves.

## Start here
- [Executive summary](00_Executive_Authorization_Summary.md)
- [System boundary](02_System_Architecture_and_Boundary.md)
- [Preliminary SSP](01_System_Security_Plan.md)
- [Full LOW baseline inventory](04_NIST_800_53_Control_Matrix.csv)
- [Assessment plan](05_Security_Assessment_Plan.md) / [self-assessment report](06_Security_Assessment_Report.md)
- [Open corrective actions](07_POAM.csv)
- [OSCAL 1.1.3 draft](oscal/rwomb-ssp.json) and [provenance](oscal/README.md)
- [Evidence validation tool](../scripts/readiness.py)
- [Owner configuration checklist](16_Authorization_Readiness_Checklist.md)

## Reproduce
Use Python 3.12 on Linux. In an isolated virtual environment:
```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements-security.txt
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/readiness.py --output verification-output/readiness.json
ruff check . && ruff format --check .
bandit -r src scripts -ll -ii
pip-audit --strict --require-hashes --disable-pip -r requirements-security.txt
```
A failed, skipped, unavailable or incomplete check is not a pass. Evidence in public CI must not include secrets, internal assessment records, detailed vulnerabilities, private account attributes or regulated data. The owner reviews alerts privately.

## Scope expansion gate
Any move into a live service, sensitive data, federal information, or clinical environment requires new categorization, contractual review, control inheritance and assessment. Obtain the sponsor's written boundary and authorization requirements before deploying.

## Evidence provenance
Successful trusted main pushes or scheduled runs can issue GitHub build provenance for JSON artifacts. Fork PRs never receive attestation write permissions. Download results, then verify an artifact with `gh attestation verify <file> --repo gando-code/rWomb`. A valid signature establishes provenance, not correctness or authorization. OpenSSF Scorecard runs on public repository metadata without external result publication.
