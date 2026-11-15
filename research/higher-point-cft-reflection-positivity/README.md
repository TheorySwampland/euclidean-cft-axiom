# Higher-point CFT reflection positivity

Status: active exploration, updated 2026-11-15. The fixed CFT proposition is **unresolved**: no proof under its exact assumptions and no admissible counterexample have been obtained. The second batch refuted the abstract positivity lemma proposed in the first batch. Mathematical results below are research derivations, not independently reviewed results.

## Entry

Read [ENTRY.md](ENTRY.md) in full when resuming. [The fixed proposition](input/108-higher-point-cft-reflection-positivity.md) is authoritative; [the input guide](input/README.md) fixes the source versions and their authority. In particular, single-pair OPE convergence must retain the source's finite grouping, and no simultaneous OPE, full Hilbert-space positivity, or stress tensor is added.

## Result

* [Abstract counterexample](work/general-seed.md): a locally finite positive spectrum and positive finite coefficient matrices admit two equal, absolutely and locally uniformly convergent iterated sums on a full complex product, while the summed kernel has a strictly negative diagonal. The coefficient matrix can even have every finite principal submatrix positive definite. This refutes the generic seed lemma, **not** the CFT proposition.
* [Realization boundary](work/nonlocal-counterexample.md): the mechanism has a symmetric operator realization, but no conformal covariance, crossing-consistent common OPE data, or complete CFT hierarchy has yet been supplied.
* [Analytic kernel propagation](work/analytic-route.md): a jointly real-analytic kernel positive on one nonempty open region is positive throughout a connected configuration domain. The derivation covers mixed field tuples and word lengths. The missing input is an open local positive kernel for higher-point words.
* [OPE reduction](work/ope-kernel-reduction.md): an insertion-number induction extracts a positive coefficient matrix with two absolutely convergent **iterated** generalized-power expansions on an open rectangle. The counterexample proves these extracted scalar properties are insufficient without more CFT structure.
* [Restricted seed theorem](work/dirichlet-seed.md): the abstract implication is proved for a fixed arithmetic lattice of energies, and for a uniformly separated energy set. Those extra restrictions are absent from the target axioms; these are partial results only.
* [CFT consistency](work/cft-specific-route.md): exact null sums of ordinary words of length at most two decouple against longer spectators; local null field equations propagate through the hierarchy. The unresolved issue concerns approximate null sequences and continuity of longer spectator pairings.
* [Hierarchy constraint](work/counterexample-route.md): fixed low-point and OPE data determine at most one complete analytic hierarchy, and low-point hermiticity propagates to all points. Arbitrarily appending a six-point defect cannot give a counterexample.
* [Operator obstruction](work/operator-route.md): finite positive matrices can have negative absolutely iterated scalar sums. The explicit example fails the open-domain CFT conditions. Closability of damped field transfers alone also fails to resolve the needed domain and norm estimates.
* [Schur obstruction](work/schur-route.md): finite Cholesky extraction is valid, but the abstract counterexample makes the proposed evaluation norm bound diverge.
* [Summation constraint](work/analytic-route.md): an explicit locally finite, nearly degenerate spectrum permits absolute iterated sums on the full real rectangle while all ungrouped double absolute sums diverge. The resulting kernel is positive. Thus joint absolute convergence is an unnecessarily strong general target.
* [Tube obstruction](work/tube-route.md): even positivity and the open-rectangle iterated hypotheses need not permit holomorphic extension to any product of sufficiently far-right half-planes. This excludes another stronger shortcut.
* [Negative-route restriction](work/dirichlet-obstruction.md): finite-rank, independent finite-block, and certain graph-Laplacian constructions cannot violate the reduced positivity statement under its summability hypotheses.

## Next step

Use the **full CFT consistency relations** to decide whether the mechanism in the abstract counterexample can occur. Its high-energy finite blocks approximate a low-energy analytic function in every fixed scalar pairing, while an unbounded map retains a nonzero boundary value at infinite block number. Absolute single-pair convergence and analyticity alone do not prevent this.

An affirmative route should derive quantitative control on approximate null sequences from crossing, conformal representation structure, or identities involving different pair choices. Exact null decoupling alone cannot suffice, since a small positive diagonal perturbation removes every finite coefficient null vector while retaining the abstract negative value. A negative route must realize compatible two- and three-point data and a complete conformal hierarchy, not merely the negative matrix kernel.

Do not resume the refuted generic seed lemma as an open problem. Its restricted lattice and uniformly separated cases, the analytic propagation theorem, and the earlier convergence obstructions remain useful. The [scoped literature note](work/summability-literature.md) explains why an existing Dirichlet-kernel theorem assumes stronger double convergence.

## Verification boundary

The source's Section 3 proves the length-at-most-two baseline. No positivity theorem for all three-insertion words, and hence no general six-point milestone, has been claimed here. The records contain explicit derivations and source links; there has been no independent proof audit. No numerical experiment is being used as evidence for the universal proposition.
