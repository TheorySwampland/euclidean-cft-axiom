# Compatibility map

Status: synthesis of the exploration through the fifth batch, 2026-11-15. The fixed CFT proposition remains unresolved. This map distinguishes constructed counterexamples to auxiliary implications from candidates satisfying the actual CFT axioms.

## Counterexample scope

| Construction | Established property | Missing or failed CFT requirement |
| --- | --- | --- |
| [General scalar seed](general-seed.md) | Positive finite coefficient matrices, locally finite exponents, equal absolute iterated sums and an analytic negative kernel | No common conformal field algebra or all-channel hierarchy |
| [Radial semigroup seed](semigroup-seed.md) | Adds a positive discrete-spectrum semigroup and all positive radial separations | It fails the source expansion against its own lowest-energy one-field probe, as proved in [spectral-residue.md](spectral-residue.md) |
| [Both fusion orders](fusion-order-lemma.md) | Finite coordinate synthesis, both indicated fusion orders, a holomorphic Hilbert-valued coefficient vector, finite inner sums, and absolute outer sums still coexist with a negative kernel | The finite-band coefficients are not actual primary/descendant intertwiners and have no crossing-consistent full hierarchy |
| [Meromorphic completion](meromorphic-completion.md) | A local completion has exact \(SL(2)\) generators and all positive radial times, with extra representation sectors | It is not a signed correlator hierarchy; global configuration coverage and canonical absolute OPE convergence are not supplied |
| [Ward-only coefficients](conformal-intertwiner.md) | Positive conformal modules and common cyclic scalar three-point constants allow arbitrarily large heavy diagonal entries | Four-point crossing has not been solved |
| [Ordered \(SL(2)\) crossing family](mixed-crossing-example.md) | Exact positive one-dimensional blocks and the ordered four-point crossing equation allow arbitrary amplitude | No complete hierarchy or higher-dimensional conformal-block/permutation completion |
| [Continued singlet model](continued-singlet.md) | Formal noninteger-\(N\) singlet Wick correlations have explicit conformal local fields | An explicit singlet primary already has negative two-point norm, violating the input |
| [Noise/contact model](noise-cft-model.md) | The specified kernels have explicit covariance and cumulant formulas | The documented families fail scaling, finiteness or the ordinary discrete-power OPE; the higher-contact exclusion states its composite-closure hypothesis |

None of these rows is a counterexample to the fixed proposition. In particular the strongest abstract construction is evidence that certain implications fail, not evidence that the CFT class contains a negative system.

## Exact CFT information retained

The current positive results give increasingly strong control without establishing the full norm identification.

* The source identifies one- and two-insertion states with a positive Hilbert space.
* [Exact probe completeness](spectral-residue.md) says that an ordinary finite word with every one-field primary/descendant coefficient zero has all spectator pairings zero. A finite word with finite spectral support is the corresponding finite local-field state and has positive norm.
* [The actual-pair estimate](pair-domain.md) controls the complete source tail at each fixed outgoing energy cutoff, including descendants and spin. It prevents high incoming blocks from creating a nonzero contribution at fixed outgoing energy.
* [The scalar-primary bound](conformal-intertwiner.md) gives exponential high-primary suppression for fixed light probes, including a dyadic-shell bound.
* [The source-specific growth criterion](pair-domain.md) needs exponential control only along the actual pair's canonical partial-shell directions. It is weaker than an operator bound on all incoming vectors and would yield a genuine open three-word positive kernel.
* [Analytic propagation](analytic-route.md) extends a positive open kernel to the whole connected test domain. It cannot create the initial positive region.

The abstract construction with both fusion orders has a small Hilbert coefficient vector but a negative prescribed kernel. Thus proving square summability of the coefficients alone would still leave a logical step: the source cutoff limit must equal the Hilbert pairing of those coefficients. Canonical boundedness or an appropriately justified replacement approximation would establish that identification.

## Current missing statement

For a fixed actual pair state \(u=v_{ab}\), a fixed field \(\psi\), and an outgoing radial margin \(a>0\), define

\[
K_m(u,\psi,a)
=\sup_{m\leq s<m+1}
\left\|e^{-aD}\psi(e)P_{[m,s]}u\right\|.
\]

A concrete sufficient statement is

\[
\limsup_{m\to\infty}
\frac{\log(1+K_m(u,\psi,a))}{m}<\infty
\]

on an open family of actual two-field configurations. The [pair-domain proof](pair-domain.md) shows exactly how this gives a local positive kernel after additional source contraction. This remains a target, not an assumption or a necessary reformulation of the original proposition.

An alternative proof could identify the higher-point spectral pairing directly. [The Mellin-residue analysis](spectral-residue.md) isolates the required source-sum interchange and the unproved endpoint/remainder control. Its descendant-source qualification must be respected: pointwise primary-pair OPE convergence cannot automatically be differentiated term by term.

Further generic matrix conditions should be tested against the strongest construction above before being treated as a new route. The unresolved information is the common conformal intertwiner and all-channel OPE consistency for an actual hierarchy, especially when both source and output energies grow.
