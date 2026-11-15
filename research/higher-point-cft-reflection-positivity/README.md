# Higher-point CFT reflection positivity

Status: active exploration. The fixed proposition is **unresolved**: no proof under its exact assumptions and no admissible counterexample have been obtained. The initial exploration batch was recorded on 2026-11-15. Mathematical results below are research derivations, not independently reviewed results.

## Entry

Read [ENTRY.md](ENTRY.md) in full when resuming. [The fixed proposition](input/108-higher-point-cft-reflection-positivity.md) is authoritative; [the input guide](input/README.md) fixes the source versions and their authority. In particular, single-pair OPE convergence must retain the source's finite grouping, and no simultaneous OPE, full Hilbert-space positivity, or stress tensor is added.

## Result

* [Analytic kernel propagation](work/analytic-route.md): a jointly real-analytic kernel positive on one nonempty open region is positive throughout a connected configuration domain. The derivation covers mixed field tuples and word lengths. The missing input is an open local positive kernel for higher-point words.
* [OPE reduction](work/ope-kernel-reduction.md): an insertion-number induction reduces that local question to a positive coefficient matrix with two absolutely convergent **iterated** generalized-power expansions on an open rectangle. The general positivity implication is not established.
* [Restricted seed theorem](work/dirichlet-seed.md): the abstract implication is proved for a fixed arithmetic lattice of energies, and for a uniformly separated energy set. Those extra restrictions are absent from the target axioms; these are partial results only.
* [Hierarchy constraint](work/counterexample-route.md): fixed low-point and OPE data determine at most one complete analytic hierarchy. A field relation already decoupled at low point propagates to all point counts. Arbitrarily appending a six-point defect cannot give a counterexample.
* [Operator obstruction](work/operator-route.md): finite positive matrices can have negative absolutely iterated scalar sums. The explicit example fails the open-domain CFT conditions. Closability of damped field transfers alone also fails to resolve the needed domain and norm estimates.
* [Summation constraint](work/analytic-route.md): an explicit locally finite, nearly degenerate spectrum permits absolute iterated sums on the full real rectangle while all ungrouped double absolute sums diverge. The resulting kernel is positive. Thus joint absolute convergence is an unnecessarily strong general target.
* [Tube obstruction](work/tube-route.md): even positivity and the open-rectangle iterated hypotheses need not permit holomorphic extension to any product of sufficiently far-right half-planes. This excludes another stronger shortcut.
* [Negative-route restriction](work/dirichlet-obstruction.md): finite-rank, independent finite-block, and certain graph-Laplacian constructions cannot violate the reduced positivity statement under its summability hypotheses.

## Next step

The most focused unresolved question is the generalized-series positivity lemma in [the reduction](work/ope-kernel-reduction.md), with arbitrary locally finite real energies and finite external label blocks. Seek positivity directly, permitting cancellations or an appropriate distributional summation; do not require ungrouped absolute convergence, convergence of natural energy-cutoff vectors, or a full product half-plane extension. The explicit positive examples show those stronger targets can fail.

An abstract counterexample to that lemma would still leave the CFT question open. In that event, use additional conformal/OPE associativity and crossing constraints to decide whether the offending mechanism can occur in a complete hierarchy. A counterexample to the fixed proposition must verify all source axioms and exhibit a finite mixed smeared Gram test.

## Verification boundary

The source's Section 3 proves the length-at-most-two baseline. No positivity theorem for all three-insertion words, and hence no general six-point milestone, has been claimed here. The records contain explicit derivations and source links; there has been no independent proof audit. No numerical experiment is being used as evidence for the universal proposition.
