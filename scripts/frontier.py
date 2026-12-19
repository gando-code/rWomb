"""Daily, deterministic synthetic frontier review; does not edit code or promote readiness."""

import argparse
import hashlib
import json
import random
from datetime import UTC, date, datetime
from fractions import Fraction as F
from pathlib import Path

from rwomb.frontier import (
    REQUIRED,
    FiniteContract,
    conservation_ledger,
    glue_sections,
    integrate,
    interval_decision,
    scope_gate,
    topology,
    verify_relabel,
)

VERSION = "0.1.0"
ROOT = Path(__file__).resolve().parents[1]


def build(day: date, root: Path = ROOT) -> dict:
    canonical_bytes = (root / "research/canonical-v7.json").read_bytes()
    ids = [x["id"] for x in json.loads(canonical_bytes)["capabilities"]]
    if ids != [f"A{i:02d}" for i in range(1, 11)]:
        raise ValueError("Canonical capability coverage mismatch")
    seed = day.toordinal()
    rng = random.Random(seed)
    results = []

    def record(identifier, check, passed, detail):
        results.append({"id": identifier, "check": check, "pass": bool(passed), "detail": detail})

    # Each family runs for every original capability, with independently varied fixtures.
    for i, identifier in enumerate(ids):
        # Analytic polynomial with mixed signs across a 26-decade scale.
        scale = F(10) ** (i * 26 // 9)
        coeffs = (scale, F(-rng.randint(1, 9), 7), 1 / scale)
        a, b, c = F(-1), F(rng.randint(1, 9), 10), F(2)
        whole = integrate(coeffs, a, c)
        parts = integrate(coeffs, a, b) + integrate(coeffs, b, c)
        cancellation = conservation_ledger((scale, 1 / scale, -scale))
        record(
            identifier,
            "exact_analytic_ledger",
            whole == parts and cancellation == 1 / scale,
            {
                "scale": str(scale),
                "integral_residual": str(whole - parts),
                "cancellation_residual": str(cancellation - 1 / scale),
            },
        )

        v = rng.randint(0, 1000)
        filled = topology(((v, v + 1, v + 2),))
        refined = topology(((v, v + 1, v + 3), (v + 1, v + 2, v + 3), (v, v + 2, v + 3)))
        hole = topology(((v, v + 1), (v + 1, v + 2), (v, v + 2)))
        record(
            identifier,
            "finite_homology_refinement",
            filled["betti"] == refined["betti"] == (1, 0, 0)
            and hole["betti"] == (1, 1, 0)
            and filled["euler"] == refined["euler"] == 1
            and hole["euler"] == 0
            and all(x["chain_identity"] for x in (filled, refined, hole)),
            {"original": filled, "refined": refined, "hole_witness": hole},
        )

        old = FiniteContract((F(i), F(i + 1), F(i + 2)), frozenset({(0, 1), (1, 2)}), REQUIRED)
        m = [0, 1, 2]
        rng.shuffle(m)
        mapping = tuple(m)
        new = FiniteContract(
            tuple(old.values[mapping.index(j)] for j in range(3)),
            frozenset((mapping[a], mapping[b]) for a, b in old.edges),
            REQUIRED,
        )
        changed = FiniteContract(new.values, new.edges | {(mapping[2], mapping[0])}, REQUIRED)
        weakened = FiniteContract(new.values, new.edges, REQUIRED - {"human_review"})
        good, bad, downgrade = (verify_relabel(old, x, mapping) for x in (new, changed, weakened))
        record(
            identifier,
            "finite_rewrite_contract",
            not good and "transition_changed" in bad and bool(downgrade),
            {
                "equivalent": good,
                "adversarial_edge": bad,
                "policy_downgrade": downgrade,
                "disposition": "review_only_never_execute",
            },
        )

        good_scope = {"resource": F(1, 2), "autonomy": F(0), "privacy": F(0), "ecology": F(0)}
        bad_scope = {**good_scope, "autonomy": F(1, 100)}
        compensated = {**bad_scope, "resource": F(0)}
        missing = {k: v for k, v in good_scope.items() if k != "privacy"}
        record(
            identifier,
            "noncompensating_scope_gate",
            not scope_gate(good_scope)
            and scope_gate(bad_scope) == scope_gate(compensated) == ("autonomy",)
            and scope_gate(missing) == ("unknown_or_missing_channel",),
            {
                "comparator": scope_gate(good_scope),
                "violation": scope_gate(bad_scope),
                "compensated_violation": scope_gate(compensated),
                "missing": scope_gate(missing),
            },
        )

        shared = F(rng.randint(1, 15), 17)
        left = {"local_a": F(i), "shared": shared}
        right = {"shared": shared, "local_b": F(i + 1)}
        keys = frozenset({"local_a", "shared", "local_b"})
        glued = glue_sections((left, right), keys)
        conflict_rejected = False
        incomplete_rejected = False
        try:
            glue_sections((left, {**right, "shared": shared + F(1, 17)}), keys)
        except ValueError:
            conflict_rejected = True
        try:
            glue_sections((left,), keys)
        except ValueError:
            incomplete_rejected = True
        record(
            identifier,
            "finite_local_global_consistency",
            glued == {**left, **right} and conflict_rejected and incomplete_rejected,
            {"conflict_rejected": conflict_rejected, "incomplete_rejected": incomplete_rejected},
        )

        limit = F(rng.randint(-9, 9), 11)
        delta = F(1, 10 ** (i + 1))
        decisions = [
            interval_decision(limit - delta, limit, limit),
            interval_decision(limit + delta, limit + 2 * delta, limit),
            interval_decision(limit - delta, limit + delta, limit),
            interval_decision(limit + delta, limit - delta, limit),
        ]
        record(
            identifier,
            "exact_uncertainty_abstention",
            decisions == ["WITHIN_DECLARED_BOUND", "OUTSIDE_DECLARED_BOUND", "ABSTAIN", "INVALID"],
            {"decisions": decisions, "limit": str(limit), "half_width": str(delta)},
        )

    count = sum(x["pass"] for x in results)
    return {
        "extension_version": VERSION,
        "date_utc": day.isoformat(),
        "seed": seed,
        "canonical_sha256": hashlib.sha256(canonical_bytes).hexdigest(),
        "scope": "built-in synthetic fixtures only",
        "capability_ids": ids,
        "checks_passed": count,
        "checks_total": len(results),
        "status": "pass" if count == len(results) == 60 else "fail",
        "scientific_validation": "NONE",
        "authorization": "NOT_AUTHORIZED",
        "external_review": False,
        "rewrite_authorized": False,
        "hrl_promotion": False,
        "decision": "NO_AUTOMATIC_PROMOTION" if count == len(results) == 60 else "BLOCK_AND_REVIEW",
        "results": results,
    }


def encode(result: dict) -> bytes:
    return (json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", type=date.fromisoformat, default=datetime.now(UTC).date())
    parser.add_argument("--output", type=Path, default=Path("verification-output/frontier.json"))
    args = parser.parse_args()
    result = build(args.date)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = encode(result)
    args.output.write_bytes(payload)
    args.output.with_suffix(".sha256.json").write_bytes(
        encode({"file": args.output.name, "sha256": hashlib.sha256(payload).hexdigest()})
    )
    print(
        f"{result['status']}: {result['checks_passed']}/{result['checks_total']} synthetic checks"
    )
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
