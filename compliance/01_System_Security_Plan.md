# Preliminary System Security Plan

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

**System ID:** RWOMB-PUBLIC-RND (internal proposal; no government registration).
**Organization:** Mobility Moves LLC, proposed research steward. **Owner:** repository maintainer, pending formal sponsor assignment.

**Purpose:** versioned nonclinical computational research. Data classification: public source and synthetic data only. No production service, application authentication, database, network listener, clinical interface or devices in current scope. Source integrity and reproducibility matter.  
**Boundary:** repository files, workflow definitions, ephemeral hosted runner job workspace, outputs generated from public data. GitHub account/admin, underlying service infrastructure, maintainer endpoints and external dependency/vulnerability feeds are dependencies, not assumed controlled or authorized by this project. See boundary and inventory. 
**Roles:** maintainer proposes changes; independent reviewer verifies; provider and sponsor roles TBD. MFA, access review, branch rules and private reporting require separate settings evidence.
**Baseline:** preliminary NIST SP 800-53B v5.2.0 LOW planning inventory. Each control is partial/planned/unassessed; no inherited controls approved. Parameters, compensating controls, privacy baseline applicability and agency overlays deferred to sponsor.
**Control implementation:** see CSV and OSCAL; code-owned checks include SHA-bound workflow references, no credential persistence, versioned run reports, synthetic constraints and vulnerability checks. Hosted security features are distinct from runtime security.
**Assessment:** developer testing only, no independent review or penetration test. Corrective actions in POA&M and evidence plan. Update boundary and assessment after every significant change.
