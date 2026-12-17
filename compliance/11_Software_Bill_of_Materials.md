# Software bill of materials and inventory

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

Runtime code uses Python standard library only; the scanner and build toolchain has its own hash-locked dependency inventory. The generated CycloneDX 1.6 BOM distinguishes the application from development/build tooling. It does not inventory GitHub-managed runner OS, platform internals or third-party service dependencies; capture separately during sponsor deployment. CI produces an SBOM from the lockfile and file manifest. Verify any artifact provenance before consuming it; attestation workflow is configured, but successful issuance and verification are not yet established.
