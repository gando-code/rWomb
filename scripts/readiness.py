"""Developer-side research security checks; not a compliance certification."""

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import uuid
from datetime import UTC, datetime
from pathlib import Path

import jsonschema
import regex
import yaml

ROOT = Path(__file__).resolve().parents[1]
PROFILE_HASH = "cfd4f5d9a192eb42dc04b745d82f95a85926a2a85a45418034a380a42bda9424"
SCHEMA_HASH = "da5f452b9e7bdf85246b79ed32475cd419321eb600e6928439ae67aef5a63e53"
CANONICAL = (
    "Fractional-Chern Floquet Time-Crystal Bio-Metamaterials",
    "Non-Abelian Anyonic Hydration Shells (Zero-Entropy Germline Stasis)",
    "Morphogenetic Holographic Endometrial Transmutation (Acomys-Axolotl-Cetacean Fusion)",
    "Piezo-Acoustic Prostaglandin Annihilators & On-Demand Myometrial Synth-Engines",
    "Autonomous In Vivo Gametogenesis (IVG) Vascular Organoid Lattices",
    "Post-Neuro-Symbolic Closed-Loop Endocrine Homeostasis (HPO Decoupling)",
    "Orthogonal Synthetic Microbiome & BiTE-Secreting Pelvic Immune Shield",
    "Passive Brownian-Motion Base-Editor & Methylome-Locking Patrols",
    "Orthogonal Mitochondrial Vaults & Archaeal T-Loop Telomere Knots",
    "Systemic Exosomal Longevity Broadcast (The Ovary as a Whole-Body Youth Engine)",
)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def unicode_pattern(_validator, pattern, instance, _schema):
    r"""OSCAL uses ECMA Unicode property regexes (e.g. \p{L}); Python re cannot parse these."""
    if isinstance(instance, str) and regex.search(pattern, instance) is None:
        yield jsonschema.ValidationError("String fails the upstream schema pattern.")


def validate_oscal(instance: dict, schema: dict) -> list[str]:
    # Use the exact upstream Draft 7 schema with a Unicode-capable pattern handler.
    # Do not call jsonschema.validate(): its metaschema uses Python re to validate ECMA regex.
    validator = jsonschema.validators.extend(
        jsonschema.Draft7Validator, {"pattern": unicode_pattern}
    )(schema, format_checker=jsonschema.Draft7Validator.FORMAT_CHECKER)
    return [
        f"OSCAL shape violation at {'/'.join(map(str, err.absolute_path))}: {err.validator}"
        for err in validator.iter_errors(instance)
    ]


def workflow_issues(name: str, workflow: dict) -> list[str]:
    issues = []
    default = "read-all" if name == "scorecard.yml" else {"contents": "read"}
    if workflow.get("permissions") != default:
        issues.append(f"{name}: missing least-privilege default")
    triggers = workflow.get("on", workflow.get(True, {}))
    if not isinstance(triggers, dict) or {"pull_request_target", "workflow_run"} & triggers.keys():
        issues.append(f"{name}: unsafe or unsupported event structure")
    for job_name, job in workflow.get("jobs", {}).items():
        if name == "codeql.yml" and job_name == "analyze":
            allowed = {"contents": "read", "security-events": "write"}
        elif name == "assurance.yml" and job_name == "attest":
            allowed = {"contents": "read", "id-token": "write", "attestations": "write"}
            condition = job.get("if", "")
            if (
                condition
                != "github.ref == 'refs/heads/main' && (github.event_name == 'push' || github.event_name == 'schedule')"
                or set(job.get("needs", [])) != {"verify", "secrets"}
                or any(
                    "run" in step
                    or step.get("uses", "").split("@")[0]
                    not in {"actions/download-artifact", "actions/attest"}
                    for step in job.get("steps", [])
                )
            ):
                issues.append("assurance.yml: attestation isolation or trusted-event gate missing")
        else:
            allowed = default
        if job.get("permissions", default) != allowed:
            issues.append(f"{name}: unexpected job permissions")
        for step in job.get("steps", []):
            action = step.get("uses")
            if action and not re.fullmatch(r"[^@]+@[0-9a-f]{40}", action):
                issues.append(f"{name}: action not pinned to a full SHA")
            if (
                action
                and action.startswith("actions/checkout@")
                and step.get("with", {}).get("persist-credentials") not in (False, "false")
            ):
                issues.append(f"{name}: checkout credentials not explicitly disabled")
            if "continue-on-error" in step and step["continue-on-error"] not in (False, "false"):
                issues.append(f"{name}: step can hide a failure")
    return issues


def locked_packages(lock: str) -> dict[str, str]:
    packages = {}
    for line in lock.splitlines():
        match = re.fullmatch(r"([a-zA-Z0-9_.-]+)==([^ ;\\]+)\s*(?:;[^\\]+)?\s*\\?", line)
        if match:
            name, version = match.groups()
            if name in packages:
                raise ValueError("Duplicate lock entry")
            packages[name] = version
    if not packages or lock.count("--hash=sha256:") < len(packages):
        raise ValueError("Missing pinned or hashed tool inventory")
    return packages


def canonical_issues(registry: list[dict], canonical: dict) -> list[str]:
    expected = [(f"A{i:02d}", n) for i, n in enumerate(CANONICAL, 1)]
    actual = [(x["id"], x["name"]) for x in registry]
    preserved = [(x["id"], x["name"]) for x in canonical["capabilities"]]
    if actual != expected or preserved != expected:
        return ["Original v7.0 capability identity changed"]
    if any(not x.get("supporting_research_track") for x in registry):
        return ["Supporting research lineage missing"]
    return []


def matrix_issues(matrix: list[dict], profile_ids: set[str], ssp: dict, root: Path) -> list[str]:
    issues = []
    controls = [x["control_id"] for x in matrix]
    oscal_controls = [
        x["control-id"]
        for x in ssp["system-security-plan"]["control-implementation"]["implemented-requirements"]
    ]
    if len(controls) != len(set(controls)) or set(controls) != profile_ids:
        issues.append("CSV baseline IDs missing, duplicated or unexpected")
    if len(oscal_controls) != len(set(oscal_controls)) or set(oscal_controls) != profile_ids:
        issues.append("OSCAL control inventory differs from official baseline")
    by_id = {
        x["control-id"]: x
        for x in ssp["system-security-plan"]["control-implementation"]["implemented-requirements"]
    }
    for row in matrix:
        if row["status"] not in {"partial", "planned", "unassessed"}:
            issues.append(f"{row['control_id']}: unsupported implementation claim")
        if row["assessment"] != "not independently assessed":
            issues.append(f"{row['control_id']}: unsupported assessment claim")
        evidence = (root / "compliance" / row["evidence_path"]).resolve()
        if not evidence.is_relative_to(root.resolve()) or not evidence.is_file():
            issues.append(f"{row['control_id']}: invalid evidence reference")
        record = by_id.get(row["control_id"])
        if record:
            state = record["by-components"][0]["implementation-status"]["state"]
            expected = "partial" if row["status"] == "partial" else "planned"
            if state != expected:
                issues.append(f"{row['control_id']}: OSCAL implementation state mismatch")
    return issues


def inventory_manifest(root: Path) -> dict[str, str]:
    # Explicit allowlist; no hashed private data, logs or local environment files.
    paths = [
        root / n
        for n in (
            "README.md",
            "CONTRIBUTING.md",
            "CITATION.cff",
            "SECURITY.md",
            "LICENSE",
            "pyproject.toml",
            "requirements-dev.txt",
            "requirements-security.in",
            "requirements-security.txt",
            ".gitignore",
        )
    ]
    for directory in (
        ".github",
        "src",
        "tests",
        "scripts",
        "research",
        "docs",
        "compliance",
        "assets",
        "institutional",
    ):
        paths.extend((root / directory).rglob("*"))
    allowed = {
        ".md",
        ".py",
        ".json",
        ".csv",
        ".yml",
        ".yaml",
        ".txt",
        ".in",
        ".cff",
        ".png",
        ".toml",
    }
    result = {}
    for path in sorted(paths):
        if path.is_symlink() or not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(p in {"__pycache__", "private", "evidence"} for p in rel.parts):
            continue
        if path.suffix not in allowed and path.name not in {"LICENSE", "CODEOWNERS", ".gitignore"}:
            continue
        result[rel.as_posix()] = sha(path)
    return result


def make_sbom(packages: dict[str, str], lock_digest: str) -> dict:
    """Inventory, not a full transitive relationship map or runtime host attestation."""
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "serialNumber": f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, lock_digest)}",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": "rwomb-research",
                "version": "0.2.0",
                "bom-ref": "rwomb-research",
                "description": "Python standard-library runtime",
            }
        },
        "components": [
            {
                "type": "library",
                "name": name,
                "version": version,
                "purl": f"pkg:pypi/{name.lower().replace('_', '-')}@{version}",
                "bom-ref": f"tool:{name}@{version}",
                "properties": [{"name": "rwomb:scope", "value": "development/security tooling"}],
            }
            for name, version in sorted(packages.items())
        ],
    }


def run(root: Path) -> tuple[dict, dict]:
    c = root / "compliance"
    profile_path = c / "oscal/nist-low-profile-snapshot.json"
    schema_path = c / "oscal/nist-ssp-schema-v1.1.3.json"
    profile = load_json(profile_path)["profile"]
    schema = load_json(schema_path)
    ssp = load_json(c / "oscal/rwomb-ssp.json")
    matrix = load_csv(c / "04_NIST_800_53_Control_Matrix.csv")
    profile_ids = {
        i for imp in profile["imports"] for inc in imp["include-controls"] for i in inc["with-ids"]
    }
    issues = []
    if sha(profile_path) != PROFILE_HASH or sha(schema_path) != SCHEMA_HASH:
        issues.append("Pinned NIST artifacts differ from verified SHA-256")
    issues += validate_oscal(ssp, schema)
    issues += matrix_issues(matrix, profile_ids, ssp, root)
    issues += canonical_issues(
        load_json(root / "research/capabilities.json"),
        load_json(root / "research/canonical-v7.json"),
    )
    workflows = sorted((root / ".github/workflows").glob("*.yml"))
    if not workflows:
        issues.append("No workflows found")
    for path in workflows:
        issues += workflow_issues(path.name, yaml.safe_load(path.read_text()))
    lock_path = root / "requirements-security.txt"
    packages = locked_packages(lock_path.read_text())
    poam = load_csv(c / "07_POAM.csv")
    if not poam or not any(r["status"] == "open" for r in poam):
        issues.append("POA&M has no open evidence gaps; review required")
    commit = os.environ.get("GITHUB_SHA", "")
    report = {
        "generated_utc": datetime.now(UTC).isoformat(),
        "commit": commit if re.fullmatch(r"[0-9a-f]{40}", commit) else None,
        "scope": "Developer-side structural and policy checks only",
        "authorization": "NOT_AUTHORIZED",
        "independent_assessment": False,
        "check_status": "pass" if not issues else "fail",
        "issues": issues,
        "profile_version": profile["metadata"]["version"],
        "baseline_control_count": len(profile_ids),
        "control_status_counts": {
            status: sum(r["status"] == status for r in matrix)
            for status in ("partial", "planned", "unassessed")
        },
        "open_poam_count": sum(r["status"] == "open" for r in poam),
        "locked_tool_count": len(packages),
        "workflow_count": len(workflows),
        "manifest_sha256": inventory_manifest(root),
        "limitations": [
            "No sponsor, AO, approved boundary, full control assessment, provider or account verification.",
            "Schema validation uses Unicode-aware pattern handling; no semantic catalog resolution.",
            "External scanner evidence is separate; this check does not imply scanner success.",
        ],
    }
    return report, make_sbom(packages, sha(lock_path))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("verification-output/readiness.json"))
    args = parser.parse_args()
    try:
        report, bom = run(ROOT)
    except (
        ValueError,
        KeyError,
        TypeError,
        OSError,
        jsonschema.SchemaError,
        yaml.YAMLError,
    ) as exc:
        print(f"Readiness check could not complete: {type(exc).__name__}", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    args.output.with_name("sbom.cdx.json").write_text(json.dumps(bom, indent=2) + "\n")
    print(
        f"{report['check_status'].upper()}: {report['baseline_control_count']} control IDs, "
        f"{report['locked_tool_count']} locked tools; authorization: NOT_AUTHORIZED"
    )
    return 0 if report["check_status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
