"""Reproducible public release evidence, with conservative claim and scope gates."""

import argparse
import hashlib
import json
import re
import tomllib
from pathlib import Path

from rwomb.verification import report
from scripts.readiness import ROOT, load_csv, load_json, run

VERSION = "0.2.0"
ALLOWED_FIELDS = {
    "id",
    "name",
    "testable_subclaim",
    "falsification",
    "evidence_needed",
    "sources",
    "status",
    "dataset",
    "review",
}


def validate_register(canonical: dict, hypotheses: list, sources: list) -> list[str]:
    expected = [(x["id"], x["name"]) for x in canonical["capabilities"]]
    ids = {x["id"] for x in sources}
    issues = []
    if len(ids) != len(sources) or not ids:
        issues.append("duplicate or missing source IDs")
    for s in sources:
        if not all(
            s.get(k) for k in ("title", "url", "record", "year", "type", "relevance", "limitation")
        ):
            issues.append("source metadata incomplete")
        if not all(str(s.get(k, "")).startswith("https://") for k in ("url", "record")):
            issues.append("source locator not HTTPS")
    if [(x["id"], x["name"]) for x in hypotheses] != expected:
        issues.append("hypothesis identities changed")
    for h in hypotheses:
        if set(h) != ALLOWED_FIELDS:
            issues.append("unexpected hypothesis fields")
        if (h.get("status"), h.get("dataset"), h.get("review")) != (
            "unvalidated_hypothesis",
            "built_in_synthetic",
            "not_independently_reviewed",
        ):
            issues.append("inadmissible claim, data or review status")
        if (
            not isinstance(h.get("sources"), list)
            or not h["sources"]
            or not set(h["sources"]) <= ids
        ):
            issues.append("source references unresolved")
        if not all(
            isinstance(h.get(k), str) and h[k].strip()
            for k in ("testable_subclaim", "falsification", "evidence_needed")
        ):
            issues.append("missing falsification or evidence requirement")
    return issues


def assess_inventory(root: Path, manifest: dict) -> list[dict]:
    """Local evidence *availability* checks, not the official assessment determinations."""
    rows = load_csv(root / "compliance/04_NIST_800_53_Control_Matrix.csv")
    results = []
    for row in rows:
        path = (root / "compliance" / row["evidence_path"]).resolve()
        rel = (
            path.relative_to(root.resolve()).as_posix()
            if path.is_relative_to(root.resolve())
            else ""
        )
        digest = manifest.get(rel)
        results.append(
            {
                "control_id": row["control_id"],
                "prior_status": row["status"],
                "local_objective": "Referenced artifact is present in the release inventory",
                "method": "automated artifact examination only",
                "artifact": rel or None,
                "sha256": digest,
                "evidence_available": bool(digest),
                "formal_assessment": "not_assessed",
                "remaining_methods": "Sponsor-tailored examination, interview and/or test as applicable",
                "standard_reference": "https://doi.org/10.6028/NIST.SP.800-53Ar5",
            }
        )
    return results


def build(root: Path) -> dict:
    canonical = load_json(root / "research/canonical-v7.json")
    hypotheses = load_json(root / "institutional/hypotheses.json")
    sources = load_json(root / "institutional/sources.json")
    issues = validate_register(canonical, hypotheses, sources)
    project = tomllib.loads((root / "pyproject.toml").read_text())
    if project["project"]["version"] != VERSION:
        issues.append("project version does not match release version")
    readiness, bom = run(root)
    issues.extend(readiness["issues"])
    benchmarks = report()
    if [b["id"] for b in benchmarks] != [x["id"] for x in canonical["capabilities"]]:
        issues.append("benchmark coverage mismatch")
    if not all(b["benchmark_pass"] for b in benchmarks):
        issues.append("synthetic comparator or counterexample failed")
    controls = assess_inventory(root, readiness["manifest_sha256"])
    if len(controls) != readiness["baseline_control_count"] or not all(
        c["evidence_available"] for c in controls
    ):
        issues.append("control evidence inventory incomplete")
    return {
        "version": VERSION,
        "scope": "Public built-in synthetic fixtures only",
        "authorization": "NOT_AUTHORIZED",
        "scientific_validation": "NONE",
        "independent_assessment": False,
        "check_status": "fail" if issues else "pass",
        "issues": issues,
        "benchmarks": benchmarks,
        "control_evidence": controls,
        "source_register": sources,
        "source_review_scope": "Metadata checked 2026-12-16; no automated literature validity determination",
        "hypotheses": hypotheses,
        "manifest_sha256": readiness["manifest_sha256"],
        "sbom": bom,
    }


def encode(obj: dict) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path, default=Path("verification-output/institutional-v0.2.json")
    )
    args = parser.parse_args()
    result = build(ROOT)
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", VERSION):
        raise ValueError("version malformed")
    payload = encode(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(payload)
    args.output.with_suffix(".sha256.json").write_bytes(
        encode({"file": args.output.name, "sha256": hashlib.sha256(payload).hexdigest()})
    )
    print(
        f"{result['check_status']}: {len(result['benchmarks'])} benchmarks, "
        f"{len(result['control_evidence'])} evidence references; NOT_AUTHORIZED"
    )
    return 0 if result["check_status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
