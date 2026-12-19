"""Independent checker: exact grid unisolvence, not the producer's normalizer.

If a polynomial of degree <= d_i in variable i vanishes on the Cartesian
product of d_i+1 distinct rational points for each i, it vanishes identically.
Proof: univariate root bound, iterated in the remaining variables.
"""

from itertools import product
from math import prod

from rwomb.proof_spec import STATEMENTS


def degree(expr, variables):
    if type(expr) is int:
        return (0,) * len(variables)
    if isinstance(expr, str):
        return tuple(int(v == expr) for v in variables)
    op, a, b = expr
    left, right = degree(a, variables), degree(b, variables)
    return tuple(x + y if op == "*" else max(x, y) for x, y in zip(left, right, strict=True))


def evaluate(expr, values):
    if type(expr) is int:
        return expr
    if isinstance(expr, str):
        return values[expr]
    op, a, b = expr
    x, y = evaluate(a, values), evaluate(b, values)
    return x * y if op == "*" else x + y if op == "+" else x - y


def check(records):
    """Reject unregistered statements, missing proofs and malformed certificates."""
    if not isinstance(records, list) or len(records) != len(STATEMENTS):
        raise ValueError("incomplete theorem set")
    points_checked = 0
    for record, (name, (variables, left, right)) in zip(records, STATEMENTS.items(), strict=True):
        if (
            not isinstance(record, dict)
            or set(record) != {"theorem", "variables", "normal_form"}
            or record["theorem"] != name
            or record["variables"] != list(variables)
        ):
            raise ValueError("untrusted theorem statement")
        bounds = tuple(
            map(max, zip(degree(left, variables), degree(right, variables), strict=True))
        )
        terms = record["normal_form"]
        if not isinstance(terms, list) or len(terms) > prod(d + 1 for d in bounds):
            raise ValueError("invalid normal form")
        previous = None
        for term in terms:
            if not isinstance(term, list) or len(term) != 2:
                raise ValueError("invalid term")
            powers, coefficient = term
            if (
                not isinstance(powers, list)
                or len(powers) != len(bounds)
                or any(
                    type(p) is not int or not 0 <= p <= d
                    for p, d in zip(powers, bounds, strict=True)
                )
                or type(coefficient) is not int
                or coefficient == 0
                or abs(coefficient) > 1000
                or (previous is not None and powers <= previous)
            ):
                raise ValueError("invalid coefficient, exponent or ordering")
            previous = powers
        for point in product(*(range(d + 1) for d in bounds)):
            values = dict(zip(variables, point, strict=True))
            claimed = sum(
                n * prod(x**p for x, p in zip(point, powers, strict=True)) for powers, n in terms
            )
            if claimed != evaluate(left, values) or claimed != evaluate(right, values):
                raise ValueError(f"polynomial identity rejected: {name} at {point}")
            points_checked += 1
    return {"theorems": len(records), "exact_grid_points": points_checked}
