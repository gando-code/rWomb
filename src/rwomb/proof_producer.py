"""Sparse integer coefficient normalizer for the fixed theorem catalog."""

from rwomb.proof_spec import STATEMENTS


def normalize(expr, variables):
    zero = (0,) * len(variables)
    if type(expr) is int:
        return {zero: expr} if expr else {}
    if isinstance(expr, str):
        return {tuple(int(v == expr) for v in variables): 1}
    op, left, right = expr
    a, b = normalize(left, variables), normalize(right, variables)
    if op == "*":
        result = {}
        for p, x in a.items():
            for q, y in b.items():
                k = tuple(i + j for i, j in zip(p, q, strict=True))
                result[k] = result.get(k, 0) + x * y
    else:
        result = a.copy()
        for k, v in b.items():
            result[k] = result.get(k, 0) + (v if op == "+" else -v)
    return {k: v for k, v in result.items() if v}


def produce():
    records = []
    for name, (variables, left, right) in STATEMENTS.items():
        a, b = normalize(left, variables), normalize(right, variables)
        if a != b:
            raise ValueError(f"false identity: {name}")
        records.append(
            {
                "theorem": name,
                "variables": list(variables),
                "normal_form": [[list(p), n] for p, n in sorted(a.items())],
            }
        )
    return records
