# Higher-point CFT reflection positivity

Status: active exploration, updated 2026-11-15. The fixed CFT proposition is **unresolved**: no proof under its exact assumptions and no admissible counterexample have been obtained. The third batch derived a quantitative four-point transition bound and extended the abstract counterexample to include a positive discrete-spectrum radial semigroup. Mathematical results below are research derivations, not independently reviewed results.

## Entry

Read [ENTRY.md](ENTRY.md) in full when resuming. [The fixed proposition](input/108-higher-point-cft-reflection-positivity.md) is authoritative; [the input guide](input/README.md) fixes the source versions and their authority. In particular, single-pair OPE convergence must retain the source's finite grouping, and no simultaneous OPE, full Hilbert-space positivity, or stress tensor is added.

## Result

* [Conformal transition bound](work/conformal-bound.md): crossing and the short-distance OPE determine the polynomial cumulative high-output-energy transition weight for every fixed finite scalar-primary input space. The estimate is not uniform when the incoming energy cutoff increases.
* [Radial semigroup counterexample](work/semigroup-seed.md): even a positive semigroup with locally finite discrete spectrum, together with both absolute scalar OPE-shaped sums at every positive separation, can retain a negative summed kernel. [The geometric reduction](work/radial-separation.md) explains the CFT meaning and the missing intermediate-channel spectral identification.
* [Multichannel norm criterion](work/multichannel-route.md): bounded low-point Hilbert norms of single-pair three-word truncations suffice for mixed six-point positivity by weak convergence. Local scalar convergence against every geometric low-point probe does not itself prove that bound.
* [Model exclusion](work/hierarchy-model.md): honest random-variance Wick closure is positive under its local two-point conditions; fixed-dimensional Gaussian constructions cannot access the required shrinking-gap OPE mechanism. No interacting conformal realization has been constructed.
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

Use the **full CFT consistency relations** to decide whether the completion mechanism can occur. Its high-energy finite blocks approximate a low-energy analytic function in every fixed scalar pairing, while an unbounded map retains a nonzero boundary value at infinite block number. Even the positive discrete radial semigroup does not prevent an apparent intermediate zero-energy contribution absent from the true Hilbert coefficients.

The sharpest affirmative target is now the incoming-energy dependence of the four-point transition estimate in [conformal-bound.md](work/conformal-bound.md), equations (12)–(14). An exponential onset or shell-operator bound would give a local norm bound for triple words. Existing derivations control each fixed incoming field but do not control this dependence; mixed crossing and the full descendant/intertwiner relations must supply any improvement.

For a negative route, ordinary Gaussian, polynomial-moment and position-independent auxiliary models are excluded. A candidate must use genuinely infinite interacting OPE operations and supply compatible three-point tensors, all four-point crossing equations, and a complete analytic hierarchy. The birth–death semigroup construction supplies none of these conformal identities; invariance under its heat flow is not invariance under the full conformal group.

Do not resume either refuted generic seed lemma, with or without the positive radial semigroup, as an open problem. The restricted lattice and uniformly separated cases, the analytic propagation theorem, and the CFT null-consistency statements remain useful. The [scoped literature note](work/summability-literature.md) explains why an existing Dirichlet-kernel theorem assumes stronger double convergence.

## Verification boundary

The source's Section 3 proves the length-at-most-two baseline. No positivity theorem for all three-insertion words, and hence no general six-point milestone, has been claimed here. The records contain explicit derivations and source links; there has been no independent proof audit. No numerical experiment is being used as evidence for the universal proposition.
