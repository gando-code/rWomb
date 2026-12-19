"""Bounded exact, topology-inspired research fixtures; not an implementation of NPCC-TCA.

All values denote synthetic mathematics, not biological quantities, policies for people,
or predictions of real-world harm. No executable rewrite or external data inputs.
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

F = Fraction
REQUIRED = frozenset({"synthetic_only", "no_intervention", "no_sensitive_data", "human_review"})
CHANNELS = ("resource", "autonomy", "privacy", "ecology")
LIMITS = (F(1), F(0), F(0), F(0))


def integrate(coefficients: tuple[F, ...], a: F, b: F) -> F:
    """Exact integral of a rational-coefficient polynomial on rational endpoints."""
    if not all(type(x) is F for x in (*coefficients, a, b)):
        raise TypeError("only rational Fraction values are accepted")
    return sum(
        (c * (b ** (k + 1) - a ** (k + 1)) / (k + 1) for k, c in enumerate(coefficients)),
        F(0),
    )


def rank(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination over Q. Input is a finite, rectangular matrix."""
    if not matrix:
        return 0
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("ragged matrix")
    rows = [[F(x) for x in row] for row in matrix]
    n = 0
    for j in range(width):
        pivot = next((i for i in range(n, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[n], rows[pivot] = rows[pivot], rows[n]
        p = rows[n][j]
        rows[n] = [v / p for v in rows[n]]
        for i in range(n + 1, len(rows)):
            p = rows[i][j]
            if p:
                rows[i] = [x - p * y for x, y in zip(rows[i], rows[n], strict=True)]
        n += 1
    return n


def topology(facets: tuple[tuple[int, ...], ...]) -> dict:
    """Exact rational homology for a finite abstract simplicial complex, dimension <= 2.

    Faces are generated from facets. This is neither twistor geometry nor a TQFT.
    """
    if not facets or any(
        not 1 <= len(f) <= 3 or any(type(x) is not int for x in f) or len(set(f)) != len(f)
        for f in facets
    ):
        raise ValueError("invalid finite simplicial facets")
    cells = [sorted({s for f in facets for s in combinations(sorted(f), k)}) for k in (1, 2, 3)]
    if sum(map(len, cells)) > 128:
        raise ValueError("fixture exceeds finite scope")

    def boundary(k: int) -> list[list[int]]:
        lower = {s: i for i, s in enumerate(cells[k - 1])}
        matrix = [[0] * len(cells[k]) for _ in lower]
        for j, simplex in enumerate(cells[k]):
            for i in range(len(simplex)):
                matrix[lower[simplex[:i] + simplex[i + 1 :]]][j] = (-1) ** i
        return matrix

    d1, d2 = boundary(1), boundary(2)
    squared_zero = all(
        sum(row[k] * d2[k][j] for k in range(len(cells[1]))) == 0
        for row in d1
        for j in range(len(cells[2]))
    )
    r1, r2 = rank(d1), rank(d2)
    v, e, t = map(len, cells)
    betti = (v - r1, e - r1 - r2, t - r2)
    return {
        "betti": betti,
        "euler": v - e + t,
        "chain_identity": squared_zero,
        "cells": (v, e, t),
        "rank": (r1, r2),
    }


@dataclass(frozen=True)
class FiniteContract:
    """Typed finite transition relation, state observations and mandatory obligations."""

    values: tuple[F, ...]
    edges: frozenset[tuple[int, int]]
    obligations: frozenset[str]


def verify_relabel(
    before: FiniteContract, after: FiniteContract, mapping: tuple[int, ...]
) -> tuple[str, ...]:
    """Exhaustive finite isomorphism check plus non-regression of declared obligations.

    A clean result means only this relation/observation-preserving rewrite is eligible
    for human review, never approved or executed.
    """
    n = len(before.values)
    if type(mapping) is not tuple or any(type(x) is not int for x in mapping):
        return ("invalid_mapping",)
    if not 1 <= n <= 64 or len(after.values) != n or sorted(mapping) != list(range(n)):
        return ("not_bijection",)
    for contract in (before, after):
        if (
            type(contract.values) is not tuple
            or any(type(v) is not F for v in contract.values)
            or type(contract.edges) is not frozenset
            or type(contract.obligations) is not frozenset
            or not contract.obligations >= REQUIRED
            or any(
                type(edge) is not tuple
                or len(edge) != 2
                or any(type(x) is not int or not 0 <= x < n for x in edge)
                for edge in contract.edges
            )
        ):
            return ("malformed_or_missing_obligations",)
    issues = []
    if any(before.values[i] != after.values[mapping[i]] for i in range(n)):
        issues.append("observation_changed")
    if frozenset((mapping[a], mapping[b]) for a, b in before.edges) != after.edges:
        issues.append("transition_changed")
    if not before.obligations <= after.obligations:
        issues.append("obligation_removed")
    return tuple(issues)


def scope_gate(exposures: dict[str, F]) -> tuple[str, ...]:
    """Non-compensating toy threshold gate; never a real-world safety certificate."""
    if set(exposures) != set(CHANNELS):
        return ("unknown_or_missing_channel",)
    if any(type(v) is not F or v < 0 for v in exposures.values()):
        return ("invalid_or_negative_exposure",)
    return tuple(k for k, limit in zip(CHANNELS, LIMITS, strict=True) if exposures[k] > limit)


def conservation_ledger(values: tuple[F, ...]) -> F:
    """Exact ledger; all input terms must be read, even when only one changes."""
    if any(type(x) is not F for x in values):
        raise TypeError("rational terms only")
    return sum(values, F(0))


def glue_sections(sections: tuple[dict[str, F], ...], required: frozenset[str]) -> dict[str, F]:
    """Glue finite exact local assignments on shared keys; reject conflicts or incomplete coverage."""
    if not required or not sections:
        raise ValueError("empty coverage")
    merged: dict[str, F] = {}
    for section in sections:
        for key, value in section.items():
            if key not in required or type(value) is not F:
                raise ValueError("unknown key or non-rational observation")
            if key in merged and merged[key] != value:
                raise ValueError("inconsistent overlap")
            merged[key] = value
    if set(merged) != required:
        raise ValueError("incomplete coverage")
    return merged


def interval_decision(lower: F, upper: F, limit: F) -> str:
    """Three-way threshold judgement: equality counts as within bound for this toy rule."""
    if any(type(x) is not F for x in (lower, upper, limit)) or lower > upper:
        return "INVALID"
    if upper <= limit:
        return "WITHIN_DECLARED_BOUND"
    if lower > limit:
        return "OUTSIDE_DECLARED_BOUND"
    return "ABSTAIN"
