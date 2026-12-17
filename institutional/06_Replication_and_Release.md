# Reproduction and release evidence

Use Python 3.12 on Linux and the existing hash-locked security requirements.
From the repository root:
```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r requirements-security.txt
export PYTHONPATH=src
ruff check .
ruff format --check .
python -m unittest discover -s tests -v
python -m scripts.institutional
python scripts/readiness.py
sha256sum verification-output/institutional-v0.2.json
```

Compare the digest against institutional-v0.2.sha256.json and the CI artifact for the exact
same commit. The versioned JSON embeds the original hypothesis registry, ten exact benchmark
results, source metadata, 149 artifact availability results, dependency inventory and SHA-256
manifest. JSON serialization is deterministic; the separate readiness report has a timestamp.
The scheduled assurance workflow re-runs these tests and uploads JSON. On successful trusted
main push/schedule runs its existing isolated attestation job attests JSON artifacts. Verify provenance
using the Actions UI or GitHub CLI with the appropriate exact artifact and repository:
`gh attestation verify verification-output/institutional-v0.2.json --repo gando-code/rWomb`.
Do not claim an attestation until produced and verified; a checksum alone is not a signature.
The version is in pyproject and CITATION; a GitHub tag/release is separate from the versioned CI artifact.
No network is needed for the benchmark itself after dependencies are installed.
