"""Synthetic proxy stress tests, not validated biology or intervention advice."""

from dataclasses import dataclass
from math import exp, isfinite
from random import Random
from statistics import mean


@dataclass(frozen=True)
class Scenario:
    name: str
    mechanism: str
    # All numbers are dimensionless invented proxy inputs in [0, 1].
    stress: float
    uncertainty: float
    burden: float


SCENARIOS = {
    "A01": Scenario("Mechanical transfer", "transfer", 0.30, 0.22, 0.12),
    "A02": Scenario("Archive integrity", "archive", 0.20, 0.15, 0.08),
    "A03": Scenario("Tissue recovery", "recovery", 0.42, 0.28, 0.15),
    "A04": Scenario("Contractility observation", "force", 0.44, 0.32, 0.18),
    "A05": Scenario("Niche capacity", "capacity", 0.45, 0.35, 0.20),
    "A06": Scenario("Endocrine confounding", "lag", 0.35, 0.32, 0.14),
    "A07": Scenario("Barrier selectivity", "barrier", 0.40, 0.35, 0.22),
    "A08": Scenario("Readout fidelity", "readout", 0.25, 0.16, 0.08),
    "A09": Scenario("Organelle heterogeneity", "mixture", 0.35, 0.28, 0.16),
    "A10": Scenario("Systemic causal ambiguity", "confound", 0.48, 0.40, 0.18),
}


def proxy(mechanism: str, stress: float, noise: float) -> float:
    """Ten distinct toy observation functions; no tissue or patient predictions."""
    if not all(isfinite(x) and 0 <= x <= 1 for x in (stress, noise)):
        raise ValueError("proxy inputs must be finite and within [0, 1]")
    functions = {
        "transfer": lambda: stress / (1 + stress) + noise / 2,
        "archive": lambda: 1 - (1 - stress) ** 2 * (1 - noise),
        "recovery": lambda: 1 - exp(-stress * (1 + noise)),
        "force": lambda: stress**2 + noise / 2,
        "capacity": lambda: max(0.0, stress + noise - 0.4),
        "lag": lambda: abs(stress - noise) + 0.25 * noise,
        "barrier": lambda: stress + noise - stress * noise,
        "readout": lambda: 1 - (1 - stress) * (1 - noise),
        "mixture": lambda: 0.6 * stress + 0.4 * noise,
        "confound": lambda: min(1.0, stress + 0.7 * noise),
    }
    return min(1.0, max(0.0, functions[mechanism]()))


def stress_test(identifier: str, trials: int = 2000, seed: int = 42) -> dict:
    """Compare a naive decision with an uncertainty-aware *review* gate."""
    if trials < 1:
        raise ValueError("trials must be positive")
    s = SCENARIOS[identifier]
    rng = Random(seed)
    proxy_values = []
    naive_accept = gated_accept = false_naive = false_gated = 0
    for _ in range(trials):
        stress = rng.uniform(0, min(1.0, 2 * s.stress))
        noise = rng.uniform(0, min(1.0, 2 * s.uncertainty))
        truth = proxy(s.mechanism, stress, noise)
        # The observer cannot see the complete latent proxy.
        observed = proxy(s.mechanism, stress, noise / 2)
        naive = observed < 0.5
        gated = observed + s.uncertainty + s.burden < 0.5
        bad = truth >= 0.5
        proxy_values.append(truth)
        naive_accept += naive
        gated_accept += gated
        false_naive += naive and bad
        false_gated += gated and bad
    return {
        "capability": identifier,
        "trials": trials,
        "seed": seed,
        "mean_proxy": round(mean(proxy_values), 6),
        "naive_accept_count": naive_accept,
        "gated_accept_count": gated_accept,
        "naive_false_clear_count": false_naive,
        "gated_false_clear_count": false_gated,
        "interpretation": "synthetic review gate only; not biological evidence",
    }


def archive_survival(per_epoch_loss: float, epochs: int) -> float:
    """Independent stationary loss illustration; correlated failures not modeled."""
    if not 0 <= per_epoch_loss <= 1 or epochs < 0:
        raise ValueError("invalid loss or horizon")
    return (1 - per_epoch_loss) ** epochs
