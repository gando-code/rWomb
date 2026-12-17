# Causal-contract uncertainty and reproducibility engine (CCURE)

**rWomb | Institutional research edition | 2026-12-16 | v0.1**

The proposed upgrade replaces unsupported claims about RQRF, MHE, NMQC, SFF-TTT and NC-AMPI with a measurable cross-capability assurance architecture. Those names do not identify verified solvers for this problem. Abstract quantum or categorical formalisms can be investigated only if a mathematically defined mapping, dimensions, complexity bound and baseline exist.

**Layer 1: typed evidence contracts.** Input identifiers, units, provenance, assumptions, uncertainty and scope. Missing or incompatible evidence → hold.

**Layer 2: causal robustness.** Preregister competing graphs, negative controls, intervention-identifiability assumptions and held-out evaluation. No observation-to-treatment leap.

**Layer 3: probabilistic counterexample search.** For each capability a different bounded synthetic proxy maps stress and noise to a quality-risk observable, with explicit arbitrary assumptions. Naive gate uses partially observed proxy; conservative gate adds uncertainty/burden and can abstain. Synthetic threshold 0.5 is arbitrary, not medical. No optimizing biological interventions. A model is useful only if it predicts externally measured outcomes better than a simple comparator.

**Layer 4: compositional assurance.** Test bounds, seed reproducibility, invalid input rejection, and gate monotonicity. An implementation property is not a biological property.

**Layer 5: audit and real options.** Preserve evidence, null results, uncertainty tradeoffs, rights, cost and decision. Scale only where external evidence supports it.

Run: `PYTHONPATH=src python -m rwomb --trials 5000 --seed 42`; tests: `PYTHONPATH=src python -m unittest discover -s tests -v`; lint: `ruff check . && ruff format --check .`. Baseline JSON is an initial synthetic run. The gate intentionally rejects all cases in four scenarios; zero false-clears comes partly from abstention and must never be sold as accuracy. Report both coverage and false-clear counts. Independent loss illustrative equation ignores correlation. No physical simulation, quantum solver or clinical validation is implemented.
