"""Exact finite affine reference frames and observable-specific uncertainty, not QRF physics."""

from dataclasses import dataclass
from fractions import Fraction as F


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2)
    )


def transpose(a):
    return tuple(zip(*a, strict=True))


def matvec(a, b):
    return tuple(sum(x * y for x, y in zip(row, b, strict=True)) for row in a)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def matrix(a):
    if (
        type(a) is not tuple
        or len(a) != 2
        or any(
            type(row) is not tuple or len(row) != 2 or any(type(x) is not F for x in row)
            for row in a
        )
    ):
        raise ValueError("expected two by two exact rational matrix")


def vector(a):
    if type(a) is not tuple or len(a) != 2 or any(type(x) is not F for x in a):
        raise ValueError("expected exact rational pair")


@dataclass(frozen=True)
class Affine:
    source: str
    target: str
    a: tuple
    b: tuple

    def __post_init__(self):
        matrix(self.a)
        vector(self.b)
        if not self.source or not self.target or not determinant(self.a):
            raise ValueError("singular or unidentified frame")

    def inverse(self):
        ((a, b), (c, d)) = self.a
        det = determinant(self.a)
        inv = ((d / det, -b / det), (-c / det, a / det))
        return Affine(self.target, self.source, inv, tuple(-x for x in matvec(inv, self.b)))

    def then(self, following):
        if self.target != following.source:
            raise ValueError("frame composition mismatch")
        return Affine(
            self.source,
            following.target,
            matmul(following.a, self.a),
            plus(matvec(following.a, self.b), following.b),
        )

    def state(self, state):
        if state.frame != self.source:
            raise ValueError("state frame mismatch")
        return State(
            self.target,
            plus(matvec(self.a, state.mean), self.b),
            matmul(matmul(self.a, state.cov), transpose(self.a)),
        )

    def observable(self, observable):
        if observable.frame != self.source:
            raise ValueError("observable frame mismatch")
        c = matvec(transpose(self.inverse().a), observable.c)
        return Observable(
            self.target, c, observable.d - sum(x * y for x, y in zip(c, self.b, strict=True))
        )


@dataclass(frozen=True)
class State:
    frame: str
    mean: tuple
    cov: tuple

    def __post_init__(self):
        vector(self.mean)
        matrix(self.cov)
        if (
            not self.frame
            or self.cov[0][1] != self.cov[1][0]
            or self.cov[0][0] < 0
            or self.cov[1][1] < 0
            or determinant(self.cov) < 0
        ):
            raise ValueError("invalid covariance")


@dataclass(frozen=True)
class Observable:
    frame: str
    c: tuple
    d: F = F(0)

    def __post_init__(self):
        vector(self.c)
        if not self.frame or type(self.d) is not F:
            raise ValueError("invalid observable")

    def measure(self, state):
        if self.frame != state.frame:
            raise ValueError("observable/state frame mismatch")
        mean = sum(x * y for x, y in zip(self.c, state.mean, strict=True)) + self.d
        variance = sum(x * y for x, y in zip(self.c, matvec(state.cov, self.c), strict=True))
        return mean, variance
