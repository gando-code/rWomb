"""Exact, synthetic counterexamples: no biological design, prediction or treatment."""

from fractions import Fraction as F
from statistics import mean


def reversal_metric(weights: tuple[F, F]) -> F:
    """Two fictional strata have the same negative within-stratum contrast."""
    treated = weights[0] * F(4, 5) + (1 - weights[0]) * F(1, 5)
    reference = weights[1] * F(9, 10) + (1 - weights[1]) * F(3, 10)
    return -(treated - reference) * F(-1, 10)


def population_variance(values: tuple[F, ...]) -> F:
    center = mean(values)
    return mean((value - center) ** 2 for value in values)


def fixtures() -> dict[str, tuple[str, F, F]]:
    """Each metric has an acceptably bounded comparator and an adversarial witness.

    Positive means the specific toy inference is invalid. Values have no biological units.
    """
    return {
        # Energy accounting residual for a finite, closed, abstract ledger.
        "A01": ("unaccounted_output", F(8) - F(10), F(12) - F(10)),
        # Independent bits: 2**n possible states cannot inject into 2**m if n > m.
        "A02": ("storage_state_deficit", F(2**3 - 2**4), F(2**5 - 2**4)),
        # A candidate with higher appearance score but lower functional score.
        "A03": ("function_loss_despite_appearance_gain", F(4, 5) - F(9, 10), F(4, 5) - F(1, 2)),
        # Identical observations can hide different latent values.
        "A04": ("latent_spread_at_fixed_observation", F(1, 2) - F(1, 2), F(4, 5) - F(1, 5)),
        # Capacity ledger with fixed finite abstract resource requirement per slot.
        "A05": ("capacity_excess", F(4 * 2 - 10), F(6 * 2 - 10)),
        # Equal scalar averages are not equal trajectories.
        "A06": (
            "trajectory_difference_at_equal_mean",
            abs(F(1, 2) - F(1, 2)),
            abs(F(1, 5) - F(4, 5)),
        ),
        # Aggregate scores can hide errors in a second class.
        "A07": (
            "worst_class_error_above_toy_limit",
            max(F(1, 5), F(1, 5)) - F(1, 5),
            max(F(0), F(2, 5)) - F(1, 5),
        ),
        # Abstract checksum collision: integer parity, not DNA or editing.
        "A08": ("undetected_symbol_difference", F(int(1 % 2 == 2 % 2)), F(int(1 % 2 == 3 % 2))),
        # Equal means can hide different population variance.
        "A09": (
            "variance_at_equal_mean",
            population_variance((F(1, 2), F(1, 2))),
            population_variance((F(0), F(1))),
        ),
        # Simpson reversal: strata A=(.8,.9), B=(.2,.3); weights differ.
        "A10": (
            "negative_product_of_pooled_and_stratified_differences",
            reversal_metric((F(1, 2), F(1, 2))),
            reversal_metric((F(9, 10), F(1, 10))),
        ),
    }


def evaluate(identifier: str) -> dict:
    metric, comparator, witness = fixtures()[identifier]
    return {
        "id": identifier,
        "metric": metric,
        "comparator": str(comparator),
        "adversarial_witness": str(witness),
        "decision_rule": "flag strictly positive",
        "comparator_flagged": comparator > 0,
        "witness_flagged": witness > 0,
        "benchmark_pass": comparator <= 0 < witness,
        "scope": "exact arithmetic counterexample to a toy inference only",
        "scientific_status": "unvalidated_hypothesis",
    }


def report() -> list[dict]:
    return [evaluate(identifier) for identifier in fixtures()]
