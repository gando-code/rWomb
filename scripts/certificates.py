"""Build/replay fixed public-safe certificates; never authorize or modify research."""

import argparse
import hashlib
import json
from datetime import UTC, date, datetime
from fractions import Fraction as F
from pathlib import Path

from rwomb.certified import enclose, verify
from rwomb.proof_checker import check
from rwomb.relational import Affine, Observable, State

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.0"
IDS = [f"A{i:02d}" for i in range(1, 11)]
SCOPE = {
    "scientific_validation": "NONE",
    "authorization": "NOT_AUTHORIZED",
    "external_review": False,
    "hrl_promotion": False,
    "rewrite_authorized": False,
    "scope": "built-in abstract synthetic fixtures only",
}


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def canonical_hash(root):
    raw = (root / "research/canonical-v7.json").read_bytes()
    if [c["id"] for c in json.loads(raw)["capabilities"]] != IDS:
        raise ValueError("canonical coverage mismatch")
    return hashlib.sha256(raw).hexdigest()


def rejected(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def frame_fixture(index, day):
    # Bounded date-derived variation, no external inputs or observations.
    s = F(1 + ((day.toordinal() + index) % 17), 7)
    t = F(1 + index, 5)
    first = Affine("a", "b", ((F(1), s), (F(0), F(1))), (F(index), F(-1)))
    second = Affine("b", "c", ((F(2), F(0)), (t, F(1, 2))), (F(0), F(3)))
    third = Affine("c", "d", ((F(0), F(1)), (F(1), F(0))), (F(2), F(0)))
    state = State("a", (F(index), F(2)), ((F(4), F(1)), (F(1), F(9))))
    obs = Observable("a", (F(1), F(0)), F(3))
    transformed = first.state(state)
    moved_obs = first.observable(obs)
    combined = first.then(second)
    expected = (F(index + 3), F(4))
    diagonal = State(
        "b", transformed.mean, ((transformed.cov[0][0], F(0)), (F(0), transformed.cov[1][1]))
    )
    naive = Observable("b", obs.c, obs.d)
    checks = {
        "inverse_state": first.inverse().state(transformed) == state,
        "inverse_observable": first.inverse().observable(moved_obs) == obs,
        "composition_state": combined.state(state) == second.state(transformed),
        "composition_observable": combined.observable(obs) == second.observable(moved_obs),
        "associativity": first.then(second).then(third) == first.then(second.then(third)),
        "invariant_mean_variance": moved_obs.measure(transformed) == obs.measure(state) == expected,
        "naive_coordinates_fail": naive.measure(transformed) != expected,
        "omitting_cross_covariance_fails": moved_obs.measure(diagonal)[1] != expected[1],
        "mismatched_observable_rejected": rejected(lambda: obs.measure(transformed)),
        "mismatched_composition_rejected": rejected(lambda: second.then(first)),
        "singular_rejected": rejected(
            lambda: Affine("a", "b", ((F(1), F(1)), (F(1), F(1))), (F(0), F(0)))
        ),
        "invalid_covariance_rejected": rejected(
            lambda: State("a", state.mean, ((F(1), F(2)), (F(2), F(1))))
        ),
    }
    return {
        "id": IDS[index],
        "checks": checks,
        "shear": str(s),
        "original": list(map(str, expected)),
        "transformed": list(map(str, moved_obs.measure(transformed))),
        "naive": list(map(str, naive.measure(transformed))),
        "diagonal_only": list(map(str, moved_obs.measure(diagonal))),
    }


def numeric_specs(index, day):
    return (
        ("sqrt", F(2 + index), F(1, 10 ** (5 + index))),
        ("exp", F(1 + (day.toordinal() + index) % 19, 20), F(1, 10 ** (5 + index))),
    )


def build(day, root=ROOT):
    from rwomb.proof_producer import produce

    return {
        "version": VERSION,
        "date_utc": day.isoformat(),
        "canonical_sha256": canonical_hash(root),
        **SCOPE,
        "proofs": produce(),
        "reference_frames": [frame_fixture(i, day) for i in range(10)],
        "numerical": [
            {"id": identifier, "certificates": [enclose(*spec) for spec in numeric_specs(i, day)]}
            for i, identifier in enumerate(IDS)
        ],
        "budget_exhaustion": "ABSTAIN"
        if enclose("sqrt", F(2), F(1, 10**20), 1) is None
        else "FAIL",
    }


def verify_report(report, root=ROOT):
    if not isinstance(report, dict) or set(report) != {
        "version",
        "date_utc",
        "canonical_sha256",
        "proofs",
        "reference_frames",
        "numerical",
        "budget_exhaustion",
        *SCOPE,
    }:
        raise ValueError("invalid report schema")
    day = date.fromisoformat(report["date_utc"])
    if (
        report["date_utc"] != day.isoformat()
        or report["version"] != VERSION
        or report["canonical_sha256"] != canonical_hash(root)
        or any(type(report[k]) is not type(v) or report[k] != v for k, v in SCOPE.items())
        or report["budget_exhaustion"] != "ABSTAIN"
        or enclose("sqrt", F(2), F(1, 10**20), 1) is not None
    ):
        raise ValueError("scope, registry or abstention check failed")
    proof = check(report["proofs"])
    frames = report["reference_frames"]
    if len(frames) != len(IDS):
        raise ValueError("incomplete frame coverage")
    for i, item in enumerate(frames):
        if item != frame_fixture(i, day) or not all(v is True for v in item["checks"].values()):
            raise ValueError("reference-frame benchmark failed")
        # Independent scalar witness, derived directly for the fixed shear.
        s = F(item["shear"])
        start = F(i + 3)
        if (
            item["transformed"] != [str(start), "4"]
            or item["naive"] != [str(start + i + 2 * s), str(4 + 2 * s + 9 * s * s)]
            or item["diagonal_only"] != [str(start), str(4 + 2 * s + 18 * s * s)]
        ):
            raise ValueError("independent scalar shear witness failed")
    if (
        not isinstance(report["numerical"], list)
        or any(
            not isinstance(item, dict) or set(item) != {"id", "certificates"}
            for item in report["numerical"]
        )
        or [item["id"] for item in report["numerical"]] != IDS
    ):
        raise ValueError("incomplete numerical coverage")
    widths = []
    for i, item in enumerate(report["numerical"]):
        for cert, (fn, value, tolerance) in zip(
            item["certificates"], numeric_specs(i, day), strict=True
        ):
            if cert is None or (cert["function"], cert["x"], cert["tolerance"]) != (
                fn,
                str(value),
                str(tolerance),
            ):
                raise ValueError("missing or substituted numerical certificate")
            widths.append(verify(cert))
    return {
        **proof,
        "frame_checks": sum(len(item["checks"]) for item in frames),
        "numerical_certificates": len(widths),
        "numerical_max_width": str(max(widths)),
        "budget_exhaustion": "ABSTAIN",
        "scope": SCOPE,
        "status": "pass",
    }


def check_baseline(path, root=ROOT):
    actual = json.loads(path.read_bytes())
    historical = json.loads((root / "research/baseline.json").read_bytes())
    if actual["scope"] != historical["scope"] or encode(actual["results"]) != encode(
        historical["results"]
    ):
        raise ValueError("historical seed-42 baseline mismatch; investigate, never overwrite")
    return {
        "status": "pass",
        "capabilities": len(actual["results"]),
        "trials": sum(r["trials"] for r in actual["results"]),
        "results_sha256": hashlib.sha256(encode(actual["results"])).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", type=date.fromisoformat, default=datetime.now(UTC).date())
    parser.add_argument(
        "--output", type=Path, default=Path("verification-output/certificates.json")
    )
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    if args.baseline:
        print(json.dumps(check_baseline(args.baseline), sort_keys=True))
        return
    if args.verify:
        if args.verify.stat().st_size > 2_000_000:
            raise ValueError("certificate exceeds size limit")
        raw = args.verify.read_bytes()
        report = json.loads(raw)
        digest = json.loads(args.verify.with_suffix(".sha256.json").read_bytes())
        if encode(report) != raw or digest != {
            "file": args.verify.name,
            "sha256": hashlib.sha256(raw).hexdigest(),
        }:
            raise ValueError("artifact encoding or digest invalid")
        print(json.dumps(verify_report(report), sort_keys=True))
        return
    report = build(args.date)
    verify_report(report)
    raw = encode(report)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(raw)
    args.output.with_suffix(".sha256.json").write_bytes(
        encode({"file": args.output.name, "sha256": hashlib.sha256(raw).hexdigest()})
    )


if __name__ == "__main__":
    main()
