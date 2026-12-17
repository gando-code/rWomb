# Falsification and mathematical verification specification

## Preregistered developer fixtures (v0.2)
The unitless test quantities below are invented and exact rational numbers. They are not measured
physical or biological parameters. The target is a necessary logical condition, not the full
scientific claim. A positive metric flags the adversarial example, while a nonpositive control
must not be flagged. All ten must pass to release the developer report; any failed fixture blocks
the release, not merely a warning. The result does not give a probability of biological success.

| ID | Necessary assumption / test metric | Comparator and adversarial witness |
|---|---|---|
| A01 | Closed finite ledger: output minus accounted input | 8−10 = −2; 12−10 = +2 |
| A02 | Lossless injective encoding requires at least as many memory states | 8−16 = −8; 32−16 = +16 |
| A03 | Appearance improvement alone cannot establish function | baseline function 4/5, comparator 9/10, witness 1/2; appearance improvement stipulated in both |
| A04 | A shared scalar observation does not guarantee identical latent state | latent pair (1/2,1/2) vs (1/5,4/5); spread 0 vs 3/5 |
| A05 | Finite resource ledger with stated cost 2 and budget 10 | 4 slots gives −2; 6 slots gives +2 |
| A06 | Same mean cannot uniquely identify trajectory | constant reference (1/2,1/2) vs (1/5,4/5); range 0 vs 3/5 |
| A07 | Class-level errors cannot be replaced by aggregate error | balanced classes (1/5,1/5) vs (0,2/5), both mean 1/5; worst-class error minus illustrative 1/5 limit is 0 vs +1/5 |
| A08 | Integer parity is not a collision-free identity function | values 1 and 2 distinct parity; 1 and 3 share parity |
| A09 | Equal means cannot establish equal distributions | population (1/2,1/2) vs (0,1); variance 0 vs 1/4 |
| A10 | Pooled association need not preserve stratum direction | equal weights control −1/100; fictional two-stratum weighted difference +19/50 despite within-stratum −1/10; sign-product metric +19/500 |

The A01 ledger is not a full thermodynamic model; account for stored energy, boundary fluxes
and uncertainties before empirical conclusions. A02 is classical cardinality, not proof about
anyon dynamics or quantum memory. A03–A10 are identifiability/accounting examples, not models
of cells, clinical effects, molecular editing or engineered organisms.

## External validation gates
1. Expert checks assumptions, units, scope, alternative explanations and a relevant literature baseline.
2. Independent reviewer confirms code, equations and negative controls and reports failures.
3. If warranted, a qualified institution proposes a separately approved, preregistered nonclinical
   study with uncertainty budget, meaningful comparator, sample size rationale, and stopping rules.
4. Preserve null results; a failed assumption must trigger rearchitecture or explicit unresolved status.
   No inferred efficacy, no intervention protocol, no operational deployment.

Each precise subclaim and evidence requirement is in hypotheses.json. Original names are maintained;
this release does not validate the entire scientific construct.
