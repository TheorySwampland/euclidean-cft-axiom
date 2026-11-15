# Compatibility map

Status: synthesis of the exploration through the twenty-first batch, 2026-11-15. The fixed CFT proposition remains unresolved. This map distinguishes constructed counterexamples to auxiliary implications from candidates satisfying the actual CFT axioms.

## Counterexample scope

| Construction | Established property | Missing or failed CFT requirement |
| --- | --- | --- |
| [General scalar seed](general-seed.md) | Positive finite coefficient matrices, locally finite exponents, equal absolute iterated sums and an analytic negative kernel | No common conformal field algebra or all-channel hierarchy |
| [Fixed-spectrum extension](fixed-spectrum-approximation.md) | The negative scalar seed exists on every prescribed locally finite spectrum containing infinitely many distinct fractional-class integer tails | Coefficients are freely chosen, without canonical conformal descendant linkage or crossing |
| [Radial semigroup seed](semigroup-seed.md) | Adds a positive discrete-spectrum semigroup and all positive radial separations | It fails the source expansion against its own lowest-energy one-field probe, as proved in [spectral-residue.md](spectral-residue.md) |
| [Both fusion orders](fusion-order-lemma.md) | Finite coordinate synthesis, both indicated fusion orders, a holomorphic Hilbert-valued coefficient vector, finite inner sums, and absolute outer sums still coexist with a negative kernel | The finite-band coefficients are not actual primary/descendant intertwiners and have no crossing-consistent full hierarchy |
| [Common selfadjoint extension](pair-operator-extension.md) | Adds one symmetric field matrix, genuine radial Hilbert sources, and one selfadjoint extension containing every source holomorphically; the same negative open kernel survives as a Green form | The damped output probes violate that extension's boundary condition; conformal intertwiners and the other Euclidean channels remain absent |
| [Canonical common algebra](canonical-algebra-model.md) | One associative ambient product and canonical symmetric three-point tensor; positive pair Hilbert space, every four-point crossing identity, absolute pair expansions against all finite words, and square-summable word probes, yet a negative triple | The formal constant-correlator realization has infinitely many dimension-zero fields and violates spectral local finiteness; no locally finite conformal lift is supplied |
| [Meromorphic completion](meromorphic-completion.md) | A local completion has exact \(SL(2)\) generators and all positive radial times, with extra representation sectors | It is not a signed correlator hierarchy; global configuration coverage and canonical absolute OPE convergence are not supplied |
| [Ward-only coefficients](conformal-intertwiner.md) | Positive conformal modules and common cyclic scalar three-point constants allow arbitrarily large heavy diagonal entries | Four-point crossing has not been solved |
| [Ordered \(SL(2)\) crossing family](mixed-crossing-example.md) | Exact positive one-dimensional blocks and the ordered four-point crossing equation allow arbitrary amplitude | No complete hierarchy or higher-dimensional conformal-block/permutation completion |
| [Four-dimensional crossing ray](crossing-realization.md) | All identical-field permutations and positive full four-dimensional conformal blocks allow arbitrary amplitude; the dimension-four interval \(0\leq\lambda\leq1\) has [complete positive realizations](current-charge.md) | No general completion for \(\lambda>1\) or arbitrarily coupled common heavy tower has been supplied |
| [Spectator cross-ratio construction](spectator-regularity.md) | Genuine source descendant coefficients, positive individual output modules, analytic summed function, and absolute undifferentiated OPE coexist with divergent spectator derivatives | Only one local channel is supplied; other pair OPEs, crossing, and a complete hierarchy are absent |
| [Continued singlet model](continued-singlet.md) | Formal noninteger-\(N\) singlet Wick correlations have explicit conformal local fields | An explicit singlet primary already has negative two-point norm, violating the input |
| [Noise/contact model](noise-cft-model.md) | The specified kernels have explicit covariance and cumulant formulas | The documented families fail scaling, finiteness or the ordinary discrete-power OPE; the higher-contact exclusion states its composite-closure hypothesis |
| [Independent sphere model](sphere-model.md) | Conformally covariant character correlators from a signed Poisson sphere process; exact planar restriction and overlap cusp | Nontrivial visible jumps give a separated four-point \(|y|^3\) cusp in every \(d\); Gaussian characters force a dimension-one vector below the \(d\geq3\) unitarity bound. A nonnegative scalar-profile shot-noise repair has divergent high-point cospherical correlators |
| [Regular covariant higher kernel](gaussian-four-point-route.md) | A nonzero permutation-symmetric scalar kernel is real analytic through every single pair collision and has the prescribed conformal weights | No common OPE data, positive block decomposition, or hierarchy; it only disproves a proposed inference from pair regularity and covariance to vanishing |

None of these rows is a counterexample to the fixed proposition. In particular the strongest abstract construction is evidence that certain implications fail, not evidence that the CFT class contains a negative system.

There is now an [admissible positive comparison hierarchy](primary-sum-boundary.md) with locally finite but superexponentially large species multiplicity. It has no finite thermal trace, and a fixed damped field is bounded but not Hilbert–Schmidt. This disproves automatic trace/summed-family-Hilbert–Schmidt requirements, while satisfying the original positivity conclusion.

## Exact CFT information retained

The current positive results give increasingly strong control without establishing the full norm identification.

* The source identifies one- and two-insertion states with a positive Hilbert space.
* [Descendant convergence](descendant-convergence.md) justifies every finite source-position derivative in the original grouped OPE ball. The new [low-point complex normality theorem](low-point-normality.md) gives local \(\ell^1\)-valued holomorphy in all coordinates through five insertion positions, including a spectator-label-independent domain. General higher-point spectator derivatives remain separate.
* [Primary iterates](primary-iterate.md) now represent the actual six-point seed as either of two successive absolute sums of Hilbert Gram entries after resumming every fixed primary's descendants. Only the primary-label iterates are asserted; a joint primary sum and the full Hilbert norm identification are still unproved.
* [Conserved-current flux](current-charge.md) gives a finite local charge action, selecting energy \(\Delta_A+s-1-p\) for a degree-\(p\) conformal Killing tensor, and exact all-point Ward identities. It does not identify every conserved spin-two current with the full translation generator.
* [Charge adjoints and mixed constraints](charge-algebra.md) give essentially selfadjoint Hermitian zero-grade charges and a positive mixed commutator matrix on scalar-primary spaces with \(0<h\leq d\). These are constraints on finite local charge images, not arbitrary separated words.
* [The separated-spectrum theorem](separated-spectrum-cft.md) proves the full all-point conclusion if each fixed primary pair's accessible distinct OPE energies have a positive minimum gap. The gap may depend on the pair; this additional condition is not an axiom of the fixed problem.
* [Pair-cover positivity](pair-cover-positivity.md) needs separation only for the selected source pairs: arbitrary words of length at most two, triples containing such a pair, and quadruples covered by two such pairs form one positive mixed family. It forces positive \(H\)-only words through length four in any full completion of the integer-spectrum crossing ray.
* [Polyharmonic positivity](polyharmonic-positivity.md) derives the selected-pair separation from a local null equation \(\Box^pF=0\): every \(F\times A\) primary dimension lies in \(\Delta_F+\Delta_A+\mathbb Z\). It proves mixed positivity for arbitrary finite words with at most two insertions outside a chosen polyharmonic collection. For scalars at the unitarity bound, harmonic removability also gives the scalar-only Wick hierarchy in each positive central sector.
* [The free-scalar operator bound](free-scalar-transfer.md) obtains oscillator relations from the four-point identity-pole jump, on the original one-field finite-energy domain. Positive energy then yields a Fock mode decomposition and the polynomial estimate \(\|e^{-bD}\varphi(e)P_{\le E}\|\leq C_b(1+E)^{(d-1)/2}\). Harmonic removability and finite regular OPE extraction give a corresponding correlator factorization. Full positivity reduces to the original correlators restricted to mode-vacuum fields; it is not proved for that remaining part, and no new primary-basis OPE admissibility is asserted.
* [Exact probe completeness](spectral-residue.md) says that an ordinary finite word with every one-field primary/descendant coefficient zero has all spectator pairings zero. A finite word with finite spectral support is the corresponding finite local-field state and has positive norm.
* [Low-point null decoupling](cft-specific-route.md) now includes arbitrary descendant constituents and isolated null derivative jets in words of length at most two. It still does not imply continuity on norm-small nonzero sequences.
* [The actual-pair estimate](pair-domain.md) controls the complete source tail at each fixed outgoing energy cutoff, including descendants and spin. It prevents high incoming blocks from creating a nonzero contribution at fixed outgoing energy.
* [The full-family transfer estimate](family-transfer.md) controls all descendants of any fixed primary, including spin and shortening. A Casimir frame bound and the identity OPE give one sufficient outgoing margin valid for every family. At that margin, output projection onto all primaries below a fixed dimension cutoff has an exponentially small source tail, even though the projection contains infinitely many descendants.
* [The finite-level refinement](finite-level-transfer.md) makes the higher-level frame uniform in the primary representation by starting from normalized level \(2(d-1)\). All remaining family constants are contained in four-point data from the first \(2d-1\) levels. Their actual-source weighted sum is an explicit sufficient condition, not an established consequence.
* [The real-configuration refinement](real-transfer-quantity.md) replaces the complex supremum in that finite-level data by a finite sum \(Q_A\) of real four-point values, with an arbitrarily small exponential primary-dimension loss. Uniform positive-energy generator estimates give the needed bounded damped complex translation. The joint growth of \(Q_A\) and the actual source weights is still uncontrolled.
* [The primary-band estimate](primary-band-transfer.md) makes the same reduction in operator norm for every complete primary-dimension interval. Its constants are independent of multiplicity, and its finite four-point quantity is a largest eigenvalue rather than a trace. The source multiplicity submodule may be retained. A complete positive model shows that absolute individual-family summability is not forced in an arbitrary primary basis, even when the actual source weights are kept and all output vectors are orthogonal.
* [The Gaussian tensor estimate](gaussian-tensor-bound.md) gives a polynomial field bound for any finite-energy Wick tensor, including infinite one-particle rank and infinitely many active species. It needs a positive one-particle energy gap but no ambient spectral-density bound. Proper OPE-closed Wick subtheories inherit the bound and positive hierarchy; their finite one-particle support is not asserted or needed.
* [Exact Gaussian four-point data](gaussian-four-point-route.md) imply that the identity-subtracted self-pair product is jointly analytic through coincidence with any fixed spectator word. The proof identifies polynomial energy coefficients in the positive pair space and then uses only the literal OPE and complexification. It does not identify the full hierarchy with a Wick realization or establish a global commutator on the one-field domain.
* [The scalar-primary bound](conformal-intertwiner.md) gives exponential high-primary suppression for fixed light probes, including a dyadic-shell bound.
* [The source-specific growth criterion](pair-domain.md) needs exponential control only along the actual pair's canonical partial-shell directions. It is weaker than an operator bound on all incoming vectors and would yield a genuine open three-word positive kernel.
* [The radial-phase criterion](radial-phase-criterion.md) weakens the sharp-cutoff target further: uniform Hilbert-valued temperedness of the four-point probe coefficients gives strongly convergent smooth finite cutoffs after extra contraction. It is an unproved sufficient condition, not an added axiom.
* [Three-channel recontraction](triple-channel-boundary.md) gives exact finite-cutoff formulas using shared CFT data. The cyclic associator relation controls differences of tails or boundary defects, not a common nonzero component.
* [Analytic propagation](analytic-route.md) extends a positive open kernel to the whole connected test domain. It cannot create the initial positive region.

The abstract construction with both fusion orders has a small Hilbert coefficient vector but a negative prescribed kernel. Thus proving square summability of the coefficients alone would still leave a logical step: the source cutoff limit must equal the Hilbert pairing of those coefficients. Canonical boundedness or an appropriately justified replacement approximation would establish that identification.

The selfadjoint-extension refinement now expresses this difference as a Green form between a source and a damped output probe. It is possible for every source to belong to one selfadjoint extension while the probes fail its boundary condition. Source-domain membership alone is therefore insufficient even when it holds holomorphically on the full open parameter family.

The [joint tensor-product multiplication obstruction](pair-operator-extension.md) is separate: a coherent tensor source contracts to zero under dilation, while its actual pair state has a nonzero vacuum limit. Thus closability of that joint multiplication fails even in a positive theory and cannot be used as an extra automatic requirement.

The same negative model cannot have Hilbert-valued tempered radial-phase coefficients on even one vertical line when its defect is nonzero. The smoothing theorem would otherwise identify its scalar kernel with the positive Hilbert pairing. This pinpoints a growth property absent from that countermechanism without proving that actual CFT data have it.

## Current missing statement

For a scalar with an exact generalized-free four-point function, local pair regularity is now proved even in higher-point correlators. The remaining specialized route must turn its local identity monodromy into a global operator statement with controlled domains, or find a different constraint on the mixed higher couplings. A full Wightman reconstruction and its positivity assumptions cannot be imported into this weak Euclidean problem. The existing Wick-tensor bounds apply only after a suitable common field realization is established.

Static common-field consistency no longer remains an untested escape from the abstract obstruction: [the canonical algebra model](canonical-algebra-model.md) satisfies it at every insertion number and still has a shared rank-one negative component. Its canonical expansions are actual Hilbert basis expansions of pair products, and all scalar sums are absolutely convergent. The missing ingredient in that model is a locally finite conformal grading, not another static associativity identity.

For a scalar at the unitarity bound, the interval-growth statement is now established and its free oscillator factor does not cause the positivity gap. The remaining question concerns general non-polyharmonic fields. Their self-OPE has no corresponding finite harmonic jump, so the oscillator argument does not extend merely from conservation or positive two-point modules.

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

The new alternative is a uniform distribution estimate on the imaginary radial-time continuation of \(\langle q,W\rangle\), with its bound proportional to the one-field Hilbert norm \(\|q\|\). These scalar functions use four-point data. [The radial-phase proof](radial-phase-criterion.md) makes smooth finite OPE weights converge in Hilbert norm after extra contraction. It tolerates near-degenerate cancellations which make every sharp cutoff norm unbounded. Establishing that uniform estimate from all-channel consistency is an open task.

The derived primary-iterate representation supplies a second alternative: bounded Hilbert norms of complete-primary partial sums of each actual triple. Its entries use genuine fixed-family vectors and four-point norms. Unlike an assumed repeated OPE, the descendant reorganization is proved using five-point complex normality and the family frame. The remaining bound is solely on the infinite primary sum.

Equation (15) of [the finite-level note](finite-level-transfer.md) is a concrete, stronger sufficient bound for that primary sum. It retains \(\|P_ku\|\) for the actual pair and uses only a fixed number of normalized levels in each remaining four-point quantity. It may lose cancellations and is not claimed necessary; the infinite-primary estimate remains open.

Equation (18) of [the real-configuration note](real-transfer-quantity.md) expresses this target using only four-point values at a fixed real configuration. Its derivation uses no thermal trace and no simultaneous OPE. The remaining issue is primary growth and actual-source summation, rather than a separate analytic-supremum estimate.

The stronger and basis-independent refinement is [the primary-band operator estimate](primary-band-transfer.md): use the largest eigenvalue \(q_m\) of the low-level four-point Gram matrix for primaries in \([m,m+1)\), optionally restricted to the source multiplicity submodule. Exponential growth of these quantities, or their weighted summability against \(\|P_{S_m}u\|\), is sufficient and still unproved. Its positive comparison warns that the preceding absolute-family criteria can diverge at all margins solely from distributing a source over a large degenerate primary basis.

Equivalently, every completed Hilbert probe \(q\) must give a tempered locally finite source-energy distribution. The Baire lemma upgrades that all-probe assertion to the uniform bound, but finite-energy probes alone do not satisfy its complete-space hypothesis. Every finite collection of full conformal families is now controlled at one common sufficient damping margin. The missing uniformity is in the infinite primary sum.

That primary sum should not be bounded by a global trace without further justification. The positive comparison model has divergent summed Hilbert–Schmidt norms but uniformly bounded operator norms of all partial primary projections. Source-specific information can be weaker still, since a fixed pair need not access most of the spectrum.

An alternative proof could identify the higher-point spectral pairing directly. [The Mellin-residue analysis](spectral-residue.md) isolates the required source-sum interchange and the unproved endpoint/remainder control. Its individual source-descendant expansion is now justified by the new theorem; the infinite interchange is not. Arbitrary higher-point spectator differentiation also remains outside the unconditional result.

The conditional all-point theorem gives a concrete necessary feature of any counterexample: arbitrarily close distinct accessible energies must occur within at least one fixed external primary pair. Because an accessible positive-dimensional primary supplies its full integer descendant tower, this requires infinitely many output-primary dimensions modulo integers for that pair. Small gaps occurring only across unrelated pairs cannot cause a failure under that theorem. This is a restriction on possible counterexamples, not a claim that the original axioms supply the missing separation.

On the infinite-class side, [the compact analytic extraction obstruction](fractional-spectrum.md) and [the relative interpolation theorem](fixed-spectrum-approximation.md) now give a complete scalar boundary: every such fixed spectrum supports the negative abstract seed. Slower appearance of fractional classes or a different arrangement of their gaps does not repair that scalar implication. The original CFT coefficient restrictions remain absent from these constructions.

The [spectator-channel construction](spectator-regularity.md) similarly prevents deriving full spectator convergence from source descendant structure and total conformal differential equations alone. Its uncontrolled functions depend on spectator-only cross ratios. Additional pair-channel identities must constrain them. Baire supplies distributional derivatives on a dense open region, but not pointwise absolute differentiated sums.

Further generic matrix conditions should be tested against the strongest construction above before being treated as a new route. The unresolved information is the common conformal intertwiner and all-channel OPE consistency for an actual hierarchy, especially when both source and output energies grow.

For the crossing-ray completion route, the new positive family excludes a negative \(H\)-only six- or eight-point Gram test in an admissible completion. The finite charge constraints concern additional mixed scalar/current data, which the selected self-correlator does not fix. The free matrix-current example in [the charge-algebra note](charge-algebra.md) also excludes assuming a commutative associative product on the entire spin-two primary sector.

More generally, a negative test through three insertions per word must include a triple with no separated pair: all three pair channels of that triple must have infinitely many accessible fractional classes. This is stronger than merely requiring one nonseparated pair somewhere in the theory.
