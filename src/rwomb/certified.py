"""Rational enclosures for two restricted elementary functions.

No uncertified numeric fallback. The checker does not call the producer.
"""

from fractions import Fraction as F
from math import factorial, isqrt

MAX_STEPS = 256


def _validate(function, x, tolerance, max_steps):
    if (
        type(function) is not str
        or function not in {"sqrt", "exp"}
        or type(x) is not F
        or type(tolerance) is not F
        or not 0 <= x <= (1 if function == "exp" else 100)
        or not 0 < tolerance <= 1
        or max(
            x.numerator.bit_length(),
            x.denominator.bit_length(),
            tolerance.numerator.bit_length(),
            tolerance.denominator.bit_length(),
        )
        > 256
        or type(max_steps) is not int
        or not 1 <= max_steps <= MAX_STEPS
    ):
        raise ValueError("outside restricted rational domain")


def enclose(function, x, tolerance, max_steps=MAX_STEPS):
    _validate(function, x, tolerance, max_steps)
    lo, hi = F(0), max(F(1), x)
    if function == "sqrt":
        exact = F(isqrt(x.numerator), isqrt(x.denominator))
        if exact**2 == x:
            return {
                "function": function,
                "x": str(x),
                "tolerance": str(tolerance),
                "lower": str(exact),
                "upper": str(exact),
                "steps": 1,
            }
    if function == "exp":
        lo, term = F(1), F(1)
    for n in range(1, max_steps + 1):
        if function == "sqrt":
            mid = (lo + hi) / 2
            if mid * mid <= x:
                lo = mid
            else:
                hi = mid
        else:
            term *= x / n
            lo += term
            hi = lo + (term * x / (n + 1)) / (1 - x / (n + 2))
        if hi - lo <= tolerance:
            return {
                "function": function,
                "x": str(x),
                "tolerance": str(tolerance),
                "lower": str(lo),
                "upper": str(hi),
                "steps": n,
            }
    return None


def _read_rational(value):
    if type(value) is not str or len(value) > 8192:
        raise ValueError("invalid rational encoding")
    parsed = F(value)
    if str(parsed) != value:
        raise ValueError("noncanonical rational encoding")
    return parsed


def verify(certificate):
    if not isinstance(certificate, dict) or set(certificate) != {
        "function",
        "x",
        "tolerance",
        "lower",
        "upper",
        "steps",
    }:
        raise ValueError("missing error certificate")
    fn = certificate["function"]
    x, tol, lower, upper = (
        _read_rational(certificate[key]) for key in ("x", "tolerance", "lower", "upper")
    )
    n = certificate["steps"]
    _validate(fn, x, tol, n)
    if not 0 <= lower <= upper or upper - lower > tol:
        raise ValueError("error bound not met")
    if fn == "sqrt":
        if not lower**2 <= x <= upper**2:
            raise ValueError("square root enclosure false")
    else:
        # Direct factorial series, not the producer's recurrence. Positive tail
        # bounded by the first omitted term times a geometric series.
        partial = sum((x**k / factorial(k) for k in range(n + 1)), F(0))
        tail = x ** (n + 1) / factorial(n + 1) / (1 - x / (n + 2))
        if not lower <= partial <= partial + tail <= upper:
            raise ValueError("exponential enclosure false")
    return upper - lower
