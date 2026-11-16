# Signed-mixture obstruction to a conformal negative extension

Status: a new obstruction to a non-Gaussian counterexample mechanism, obtained on 2026-11-15; not independently reviewed. A finite signed mixture of positive complete CFT hierarchies cannot produce a negative hierarchy on the same nondegenerate locally finite graded field space if the mixture satisfies the exact weak axioms and has a unique dimension-zero field. The two-point metrics may vary between components. For a finite signed integral, the explicit domination theorem below uses a common two-point metric and bounded individual three-point coordinates; a variable-metric extension additionally controls the inverse metric on each finite block. No locally finite conformal lift of the static common algebra has been constructed, and the fixed proposition remains unresolved.

The result concerns non-Gaussian component theories as well as Gaussian ones. It is separate from [Gaussian factorization](gaussian-factorization.md), [the finite-rank residual restriction](finite-rank-conformal-defect.md), and [the separated-spectrum theorem](separated-spectrum-cft.md). In particular, the common spectrum below may have infinitely many fractional classes and arbitrarily small high-energy gaps.

## Common field space

Let \(G_t\) be complete conformal correlator hierarchies which already have all finite-word reflection positivity. They realize one common graded primary field space, with the same dimensions, spins, adjoint, and identity. Descendants use the same conformal conventions. The common primary spectrum is locally finite, including multiplicity. Assume that the identity is the only dimension-zero primary in every component and in the proposed mixture.

Choose a fixed basis of each finite primary multiplicity space. The physical two-point metric \(g(t)\) on that space may depend on the component; require it to be positive definite. Let \(C_\alpha(t)\) be the physical three-point tensor coordinates in this fixed basis, before raising an index with the inverse two-point metric. In particular, \(C_\alpha\) need not be a normalized three-point coefficient. Use real and imaginary parts to form the combined real data vector

\[
Z(t)=(g(t),C(t)).
\]

There are countably many coordinates. The OPE coefficients in the common physical basis are finite contractions of the physical three-point tensors with \(g(t)^{-1}\); the remaining descendant coefficients depend only on the common representation data.

Each component may use its own canonical primary basis to satisfy the source axioms. So may the proposed mixture, whose physical two-point metric is also required to be nondegenerate. The argument below first aggregates the original absolutely convergent source series by exact energy and changes basis only inside each resulting finite block. It does not assert absolute convergence after an arbitrary infinite change of the source's primary grouping.

For a finite mixture, put

\[
G=\sum_{s=1}^N w_sG_s,
\qquad w_s\in\mathbb R,
\qquad \sum_{s=1}^Nw_s=1.
\tag{1}
\]

Assume that \(G\), on this common graded field space, satisfies exactly the weak axioms in the [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md). Its physical data coordinates are then

\[
\overline Z_\xi=\sum_s w_s Z_\xi(s),
\qquad
\overline g=\sum_s w_sg(s),
\qquad
\overline C_\alpha=\sum_s w_s C_\alpha(s).
\tag{2}
\]

The claim is not that arbitrary signed averages are admissible. Their failure to have the OPE determined by the physical data (2), including the inverse metric \(\overline g^{-1}\), is precisely the obstruction.

## Sequential extraction of one three-point constant

There is a common linear extraction procedure \(\mathcal E_\alpha\) which removes three selected insertions and returns

\[
\mathcal E_\alpha G_t(a,b,c^\dagger,S)
=C_\alpha(t)G_t(S).
\tag{3}
\]

Here \(S\) is any fixed finite spectator word, including the empty word. Both limits defining this procedure are single-pair limits. They are taken successively, and the first limit has a finite local-field output before the second begins.

Place the three selected fields at

\[
a(x+\varepsilon u),\qquad b(x),\qquad
c^\dagger(x+rv),
\qquad 0<\varepsilon\ll r,
\tag{4}
\]

with every point of \(S\) a fixed positive distance from \(x\). Let \(\sigma=\Delta_a+\Delta_b\), and hold \(r>0\) fixed during the first limit. The source's exact primary-and-level grouping gives

\[
\varepsilon^\sigma
G_t(a(x+\varepsilon u),b(x),c^\dagger(x+rv),S)
=\sum_E\varepsilon^E F_{t,E}(r;u,v,S).
\tag{5}
\]

Every exact-energy block contains only finitely many primary/descendant contributions. The sum of the absolute values of these aggregated blocks converges at every sufficiently small fixed \(\varepsilon_0>0\), because the source sum is absolutely convergent before aggregation. In particular, the coefficient at \(E_0=\Delta_c\) can be extracted by subtracting the finitely many lower-energy terms and taking

\[
F_{t,E_0}
=\lim_{\varepsilon\downarrow0}
\varepsilon^{-E_0}
\left[\varepsilon^\sigma G_t-
\sum_{E<E_0}\varepsilon^E F_{t,E}\right].
\tag{6}
\]

The lower coefficients are themselves obtained successively by the same operation. Thus (6) defines a linear procedure depending on the common spectrum, rather than on component-specific subtraction constants chosen in advance. Absolute convergence at \(\varepsilon_0\) controls the remainder by dominated convergence: each higher-energy summand acquires a factor \((\varepsilon/\varepsilon_0)^{E-E_0}\), which tends to zero and is bounded by one. Local finiteness ensures that there are finitely many energies below \(E_0\); no uniform high-energy gap is used.

The resulting coefficient is a finite sum

\[
F_{t,E_0}(r;u,v,S)
=\sum_{j=1}^{m(E_0)}d_j(t;u)
G_t(A_j(x),c^\dagger(x+rv),S),
\tag{7}
\]

where each \(A_j\) is a homogeneous local primary or descendant of energy \(E_0\). Each coefficient \(d_j\) is a finite contraction of physical three-point coordinates with an inverse primary metric block and fixed conformal coefficients. Only finitely many common field vectors occur, regardless of the component-specific canonical bases.

Now take the second single-pair OPE, between \(A_j(x)\) and \(c^\dagger(x+rv)\), and multiply by \(r^{2E_0}\). All positive-energy outputs vanish as \(r\downarrow0\), by the same absolute-series argument. The unique zero-energy output is the identity. Its coefficient is the corresponding physical two-point contraction. This contraction vanishes for descendants of lower-dimensional primaries and for primaries of a different spin, even if the total energy of \(A_j\) is \(E_0\). For the representation of \(c\) itself, only primary level can occur at energy \(E_0=\Delta_c\). The full finite multiplicity block of primaries with the dimension and spin of \(c\) remains.

On that block, suppressing the fixed tensor contractions, the result is

\[
\sum_{i,j}C_{ab,j}(t)\,[g(t)^{-1}]^{ji}\,g_{ic}(t)
=C_{ab,c}(t).
\tag{7a}
\]

Thus the variable inverse two-point metric in the first OPE cancels against the variable metric in the second contraction. No common normalization or orthogonality between the fixed basis vectors is needed.

For scalar fields this already gives (3), with the chosen physical three-point tensor normalization. For spinning fields, vary the finitely many external components and a finite set of directions \(u,v\). The allowed three-point tensor structures form a finite-dimensional space, and their leading primary OPE coefficients, contracted with the nondegenerate two-point tensor of \(c\), recover the original three-point function. Consequently a finite linear combination of these evaluations isolates any chosen complex three-point coefficient. To obtain its real and imaginary parts while leaving \(G_t(S)\) unchanged, combine this extraction with the extraction from the conjugate field triple, whose coefficient is the complex conjugate by the common three-point Hermiticity convention. No conjugation of the spectator correlator is involved. The common conformal null-descendant quotient does not alter this argument.

The identity (3) is thus valid under the weak axioms themselves. It does not assume positivity for the spectators, simultaneous cluster convergence, or a resummed repeated OPE. The unique-vacuum hypothesis is used in the second limit: additional dimension-zero fields would leave a finite zero-energy spectator correlator instead of the scalar factor \(G_t(S)\).

The physical two-point coordinates have a still simpler extraction. Fuse \(a\) with \(b^\dagger\), multiply by the power which extracts the identity, and take the single-pair limit with \(S\) fixed. The result is \(g_{ab}(t)G_t(S)\), after a fixed finite component contraction. Exchange the conjugate labels to obtain the complex-conjugate coefficient, and combine the two extractions to obtain its real and imaginary parts without conjugating \(G_t(S)\). Consequently every coordinate \(Z_\xi\), of either two- or three-point type, admits an extraction which multiplies the unchanged spectator correlator by that coordinate.

## Finite-mixture rigidity

Take any finite collection of physical data coordinates \(\xi_1,\ldots,\xi_m\). Insert the corresponding pairs or triples into disjoint small balls. Apply the extraction to the first cluster while keeping all other insertion points fixed, then repeat for the second, and so forth. Every stage has only finitely many intermediate local fields. For the proposed hierarchy \(G\), the result is

\[
\prod_{j=1}^m\overline Z_{\xi_j}.
\tag{8}
\]

For the finite linear combination (1), each limit and finite subtraction commutes with the finite component sum. Applying the same extraction to each component instead gives

\[
\sum_s w_s\prod_{j=1}^m Z_{\xi_j}(s).
\tag{9}
\]

Thus

\[
\boxed{\qquad
\sum_s w_s p(Z(s))=p(\overline Z)
\quad\text{for every polynomial in finitely many physical data coordinates.}
\qquad}
\tag{10}
\]

This is stronger than the four-point condition that a few quadratic moments vanish. The arbitrary insertion number in the input supplies every polynomial moment.

Combine components having identical full data vectors \(Z(s)\). Finitely many coordinates distinguish the finitely many remaining vectors and, if different from all of them, \(\overline Z\). Polynomial interpolation on this finite set first shows that \(\overline Z\) must be one of the component vectors: otherwise a polynomial zero on all component vectors and one at \(\overline Z\) contradicts (10). Interpolating the indicator of each remaining data vector then shows that the total weight of the \(\overline Z\) class is one and the total weight of every other class is zero.

Finally, complete hierarchies with identical nondegenerate physical two- and three-point data coincide. Those data determine the OPE coefficients by raising the output index with their common inverse metric. Induct on insertion number. With the lower-point functions already equal, one single-pair OPE uses identical coefficients and identical lower-point functions, so its absolutely convergent sum is identical on an open OPE region. Real-analytic uniqueness gives equality on all separated configurations. Descendants follow by differentiation. If the original source bases differ, compare the finite exact-energy blocks; their absolute sums are basis independent under this finite aggregation.

It follows that

\[
\boxed{\quad G=G_{s_0}\text{ for a component with }Z(s_0)=\overline Z.\quad}
\tag{11}
\]

In particular, \(G\) is reflection positive. The conclusion allows cancellation between positive and negative weights assigned to components with identical complete OPE data. It does not require each original weight to be nonnegative.

The finite-support collapse argument itself used only the weak axioms in the components. Their full reflection positivity is needed to infer positivity from (11), and will also be used in the integral domination estimate below.

## Integral mixture and explicit domination

Let \(\nu\) be a finite signed Borel measure with \(\nu(T)=1\), and replace (1) by

\[
G=\int_T G_t\,d\nu(t).
\tag{12}
\]

The preceding proof remains valid if every finite sequence of the extraction limits has a common integrable majorant and the signed moment problem for the OPE data is determinate. Neither condition is being inferred merely from the weak axioms for the integrated hierarchy.

For the principal integral theorem, impose a common fixed positive two-point metric \(g(t)=g_*\). It need not be the identity matrix in the chosen physical basis. Here is an explicit sufficient package:

* Every separated component correlator is absolutely integrable against \(|\nu|\), including all reflected finite-word diagonal correlators.
* Each individual real physical three-point coordinate is bounded on the parameter support: \(|C_\alpha(t)|\leq M_\alpha<\infty\). Since \(g_*\) is fixed, the corresponding OPE coefficients in any fixed finite energy block are bounded as well. The bound may depend arbitrarily on \(\alpha\); no bound uniform in the field labels is required.
* The integrated hierarchy satisfies the exact weak axioms on the common field list, with unique dimension-zero field as above.

The required majorant can be written explicitly using positivity in the component theories. Put the fusion center at the origin and choose a radial sphere separating the active pair from its fixed spectators \(S\). In component \(t\), the normalized pair vector is

\[
\Psi_t(\varepsilon)
=\varepsilon^\sigma|a(\varepsilon u)b(0)\rangle
=\sum_E\varepsilon^E A_E(t),
\tag{13}
\]

with orthogonal exact-energy vectors \(A_E(t)\). The positive pair Hilbert space and this expansion are already supplied by the low-point theory. Let \(V_t(S)\) be the reflected spectator word vector in the component's positive finite-word completion. No density of local fields in that larger completion is required.

For \(0<\varepsilon\leq\varepsilon_0\), orthogonality gives

\[
\begin{aligned}
\left\|\varepsilon^{-E_0}P_{\geq E_0}\Psi_t(\varepsilon)\right\|^2
&=\sum_{E\geq E_0}\varepsilon^{2(E-E_0)}\|A_E(t)\|^2\\
&\leq\varepsilon_0^{-2E_0}\|\Psi_t(\varepsilon_0)\|^2.
\end{aligned}
\tag{14}
\]

Consequently the lower-subtracted scalar expression in (6) is bounded by

\[
\boxed{\quad
\varepsilon_0^{-E_0}
\|\Psi_t(\varepsilon_0)\|\,\|V_t(S)\|.
\quad}
\tag{15}
\]

Its \(|\nu|\)-integral is finite by Cauchy–Schwarz: the two squared norms are fixed reflected four-point and reflected spectator-diagonal correlators covered by the first hypothesis. A conjugate insertion at infinity, arising when the pair contains the center, can be moved to a finite point by a fixed conformal map; its Jacobian factors depend only on the common field dimensions and spins.

After the first extraction, (7) has only finitely many terms. Its prefactors \(d_j(t;u)\) are bounded because they are finite contractions of bounded physical three-point coordinates with the fixed inverse metric. For the second identity extraction, apply (14)–(15) to the pair \(A_j,c^\dagger\), with target output energy zero. Homogeneous descendant insertions are allowed, and the pair norm is again a fixed reflected four-point correlator. Following earlier triple extractions, only a finite product of bounded physical data coordinates multiplies these majorants. Hence dominated convergence justifies every finite sequence of extractions needed for (10).

All data values lie in the compact countable product

\[
K=\prod_\alpha[-M_\alpha,M_\alpha],
\tag{16}
\]

enlarging each interval to include \(\overline C_\alpha\) if necessary. Cylinder polynomials are uniformly dense in \(C(K)\), since they contain constants and separate points. Equation (10), now with an integral, therefore gives

\[
\boxed{\quad C_*\nu=\delta_{\overline C}.\quad}
\tag{17}
\]

This is concentration of the signed pushforward, not \(|\nu|\)-almost-everywhere concentration of the original data. Positive and negative weights may cancel on any data fiber. With \(g_*\) fixed, every correlator is a function of the full three-point data by the preceding uniqueness argument; it is a measurable function there, since its OPE construction uses countable limits of finite sums and finite derivatives. Thus its signed integral equals the correlator of a component with data \(\overline C\). Such a data fiber is nonempty because (17) assigns it signed mass one. The resulting hierarchy is again positive.

There is also a variable-metric sufficient variant. Assume that every physical coordinate of \(Z=(g,C)\) is bounded and, for each finite primary multiplicity block \(b\), assume separately that

\[
\sup_{t\in\operatorname{supp}\nu}\|g_b(t)^{-1}\|<\infty.
\tag{18}
\]

The bound may depend on \(b\). These hypotheses again bound every finite set of prefactors \(d_j\) in (7), so (15) supplies the same domination argument. Compact moment determinacy now applies to the full physical data vector \(Z\), giving \(Z_*\nu=\delta_{\overline Z}\). A common metric is the special case in which (18) is automatic. Without (18), bounded physical two- and three-point coordinates alone do not supply the claimed domination: small eigenvalues of \(g_b(t)\) can make the intermediate coefficients \(g_b(t)^{-1}C(t)\) unbounded. The finite-mixture theorem has no such extra restriction because every finite collection of nondegenerate metrics and their inverses is automatically bounded.

An immediate application is a signed average over isospectral unitary basis changes of a fixed positive theory. Each primary multiplicity space is finite dimensional. Each fixed external correlator is a finite multilinear combination of the original fixed correlators, and each fixed three-point coordinate is bounded under the corresponding compact unitary rotations. A finite signed measure over these rotations satisfies the explicit integrability and boundedness conditions. It cannot create an admissible negative hierarchy on the same canonically normalized field list.

## Remaining negative route

The obstruction rules out a finite signed superposition of complete positive non-Gaussian theories as a conformal lift of [the static common-algebra defect](canonical-algebra-model.md). It also excludes absolutely integrable signed superpositions with coordinatewise bounded physical three-point data and a common metric, or with the additional variable-metric control (18). The static model does not contradict this: its evaluation components do not have nondegenerate two-point forms on a common locally finite graded field space, and its field space has infinite zero-energy multiplicity.

A signed-mixture construction outside the result would need at least one unaddressed feature:

* Unbounded OPE coordinates, with failure of the repeated extraction majorants or a nontrivial indeterminate signed moment problem.
* Variable two-point metrics with no usable inverse-metric bound, even when their physical two- and three-point coordinates are bounded.
* A component integral which is not absolutely convergent for some separated all-point correlator, despite a well-defined final hierarchy and the required absolute source OPE grouping.
* A varying spectrum or varying field identification, for which the common finite exact-energy extraction above is unavailable.
* Additional dimension-zero fields, requiring a separate finite central-algebra analysis instead of the unique-vacuum contraction in (3).

The first alternative is the most directly connected to [the arbitrary-amplitude crossing ray](crossing-realization.md). That ray supplies selected positive four-point functions with unbounded coefficients, but it does not supply complete positive component hierarchies with a common full spectrum and unbounded OPE data. Even obtaining such a component family would therefore be a new step. An unbounded signed moment construction alone would still have to satisfy all mixed OPE identities, rather than only the moments of a selected four-point amplitude.

Finally, a pointwise limit of positive hierarchies on common finite words remains positive: every finite point Gram matrix is a limit of positive matrices. If the limiting correlators are continuous on the separated configurations required here, their compactly smeared Gram form is positive by finite Riemann approximation. Thus a limit of positive systems cannot itself create the requested finite negative test. A signed limit must retain an actual negative contribution and satisfy the remaining mixture conditions explicitly.

The present result supplies a concrete new obstruction, not a counterexample. The non-Gaussian, locally finite conformal lift of the common-algebra model remains missing.
