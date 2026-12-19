# Restricted proof-carrying verification extension v0.1.0

**2026-12-18 | Developer-side synthetic assurance | Base release v0.2.0**

The ten original v7.0 names, assumptions and baseline remain unchanged. This extends the
verification substrate rather than replacing any proposed capability. All inputs are built-in
dimensionless mathematical examples; no patient, genomic, experimental or intervention data.

## 1. Mechanized finite identities: proof artifact plus separate checker

| ID | Restricted mathematical statement |
|---|---|
| ledger_cancellation | (a+b)-a=b |
| interval_telescoping | (b-a)+(c-b)=c-a |
| oriented_triangle_boundary_squared | (c-b)-(c-a)+(b-a)=0; a single oriented triangle |
| shear_inverse | (x+sy)-sy=x |
| shear_composition | (x+sy)+ty=x+(s+t)y |
| shear_variance_invariance | (u+2sv+s²w)-2s(v+sw)+s²w=u |
| determinant_multiplicativity_2x2 | det(AB)=det(A)det(B) for two 2×2 matrices |

The trusted theorem registry is `src/rwomb/proof_spec.py`. The untrusted producer expands
expressions into sparse integer coefficient normal forms. The independent checking algorithm
in `proof_checker.py` derives per-variable degree bounds directly from the fixed statements,
rejects malformed or unregistered terms, then evaluates each side and the certificate at
every point in the Cartesian product {0,...,d_i}. If polynomial differences over Q vanish
at all these points, they vanish identically by the univariate root bound and induction
on variables. This is **not random testing**: exact arithmetic plus the stated degree
bound makes the grid sufficient for the specific polynomial identity. It is not a proof of
the grid lemma itself, which is an explicit mathematical assumption of the checker.
The seven identities are not seven proofs of biological or physical mechanisms.

The trusted computing base (TCB) includes the pinned statement registry, independent grid
algorithm, exact Python integer arithmetic/runtime, grid lemma and execution environment.
The checker does not import the producer. Any discrepancy is a blocking failure. SHA-256
detects alteration relative to an authenticated digest; a digest alone is not authenticity.
No proof assistant kernel is implemented or compiled by this extension.

### Beyond a single Lean checker — staged proposal (not implemented)

- **HRL -2 (statement and representation mapping):** map each exact registry identity to an
  independently reviewed proposition over a commutative ring in Lean 4. Keep the proposition
  registry separate from generated proof terms; never permit proposed edits to redefine it.
- **HRL -1 (replayable proof assistant artifacts):** compile pinned Lean 4 and mathlib versions,
  reject axioms introduced by the proof (including sorryAx), export checked declarations.
  Run `lean4checker --fresh` and a separately implemented Lean kernel such as Nanoda or
  lean4lean. Validate theorem statements against the trusted catalog.
- **HRL 0 (cross-foundation replication):** independently formalize the same statements and
  grid unisolvence lemma in Rocq; compare agreed statement semantics and exact witnesses,
  not text or proof hashes. Specify extraction/refinement obligations for executable Python
  algorithms. Freeze the TCB and require external reviewer signoff before claiming stronger
  assurance. No unrestricted auto-generated proof execution, automated merging or promotion.
- Promotion stops if any statement shifts, a kernel or axiom audit fails, the toolchain cannot
  be reproduced or an independent reviewer finds an unproven equivalence.

The numbers are a project-local **proposed** hypothesis-readiness scale, not standards or
validated ratings. This is deeper assurance via heterogeneous checking and reproducibility,
not a claim of a more expressive logic or intrinsically stronger kernel than Lean 4.
Lean's official documentation explicitly supports external kernels and separate proof replay:
[External kernels](https://lean-lang.org/doc/reference/latest/External-Kernels/),
[Validating a Lean proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).
These are technical references, not validation of rWomb.

## 2. Finite relational benchmark

A state is a frame label, column mean m and symmetric positive semidefinite rational
2×2 covariance Σ. A frame change is an invertible affine map x' = A x + b. The transformed
state is m' = Am+b, Σ' = AΣAᵀ; the observable f(x)=cᵀx+d transforms as
c'=A⁻ᵀc and d'=d-c'ᵀb. Hence mean and covariance-induced variance cᵀΣc are invariant
when **both** state and observable are consistently transformed. This is a classical finite
reference-frame exercise, not a quantum reference-frame, entanglement or spacetime model.

Date-derived fixture variation covers A01–A10: 12 named checks each, including inverse,
composition and associativity, observable invariance, mismatched labels, singular maps,
invalid covariance, naive coordinate reuse and loss of cross-covariance. A separate scalar
formula checks the shear example against the matrix implementation. Covariance is not a
full distribution, and invariance of these two moments alone is not equivalence of a model.

## 3. Certified numerical fallback

All numbers are canonical exact fractions. For sqrt(x), x in [0,100], return an exact
rational root when possible; otherwise perform bounded rational bisection. Verify the
certificate using 0 ≤ L ≤ U, L² ≤ x ≤ U², and U-L ≤ epsilon.

For exp(x), x in [0,1], use a rational truncated Taylor series. After degree n, the
positive remainder is at most x^(n+1)/(n+1)! divided by (1-x/(n+2)), because subsequent
term ratios are no larger than x/(n+2). The independent checker recomputes the series via
factorials and requires the interval enclose both the partial sum and its tail bound.
The enclosure width must be at most the declared tolerance. Tolerance is absolute, not
relative. No claim extends outside these domains, to arbitrary PDEs, quantum solvers
or black-box functions. No unbounded computation: input rational bit lengths, iteration
count and artifact size are bounded. Exhausted budget yields no numerical estimate (ABSTAIN).

## 4. Reproduce, review, falsify

```sh
PYTHONPATH=src python -m scripts.certificates --date 2026-12-18
PYTHONPATH=src python -m scripts.certificates --verify verification-output/certificates.json
PYTHONPATH=src python -m rwomb --trials 5000 --seed 42 > verification-output/synthetic-assurance.json
PYTHONPATH=src python -m scripts.certificates --baseline verification-output/synthetic-assurance.json
```

The [immutable example artifact](../research/certificates/2026-12-18.json) and its companion digest
can be replayed directly before generating a fresh report. CI checks the snapshot as well.
All certificate outputs, the independent replay result and historical baseline regression
result are machine-readable and included in the existing CI artifact and trusted-main
attestation path. A fork PR has only read permission; no paid service or write-back required.
Daily checks use UTC dates, reproduce byte-identical certificates twice and fail closed.
Unit tests reject altered theorem coefficients, extra/missing cases, substituted numerical
operands, unsupported domains, false precision, invalid covariance and scope changes.
The trusted statements, checker and fixture definitions should be reviewed before interpreting
an artifact; this is developer verification, not independent institutional certification.

**Acceptance gate:** all seven specified polynomial identities check, 120/120 frame checks,
20/20 numerical enclosures verify, budget exhaustion abstains, and seed-42 historical
results match exactly. Preserve failed reports for investigation. All scientific and
security readiness remains unchanged; no automated code rewrites or promotions.
