# Unbounded signed mixtures and polynomial closure

Status: new restrictions on the unbounded signed-mixture route, obtained on 2026-11-15; not independently reviewed. For positive component hierarchies with common spectrum and a common fixed two-point metric, absolute integrability of every reflected finite-word norm removes the bounded-coordinate assumption from the sequential extraction argument. It also makes every actual correlator an \(L^p\) limit of polynomials in the complete three-point data. Consequently a zero-moment signed perturbation cannot change higher correlators, and a mixture whose averaged data are realized by any positive component is positive without a Carleman assumption. The remaining possibility is evaluation at a data point with no positive realization available. An explicit signed interpolation measure shows that this last possibility is not excluded by moment theory alone. No complete conformal counterexample family has been constructed.

This continues [the finite-mixture obstruction](conformal-negative-extension.md). It does not change the hypotheses of the [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), and it does not assume that an arbitrary weak hierarchy admits a signed-mixture representation.

## Component assumption

Let \(G_t\) be complete positive CFT hierarchies with one common locally finite graded field space, dimensions, spins, adjoint, identity, and a common fixed nondegenerate two-point metric. The identity is the only dimension-zero primary. A fixed finite change of basis within each primary multiplicity block may normalize that metric; all arguments involving the source series can instead use finite exact-energy blocks, so no infinite regrouping under a basis change is required.

Let \(\nu\) be a finite signed measure with \(\nu(T)=1\), and put \(\mu=|\nu|\). Assume

\[
\int_T N_W(t)\,d\mu(t)<\infty
\quad\text{for every fixed finite reflected word norm}
\quad N_W(t)=B_t(W,W).
\tag{1}
\]

Primary components and descendants are included. Fixed finite linear combinations of words may be included as well; their norms are bounded by a finite sum of ordinary word norms. All component quantities are assumed measurable in \(t\).

Write \(C_\alpha(t)\) for real coordinates of the complete physical three-point data in this common metric. Thus an OPE coefficient is a fixed finite linear combination of the \(C_\alpha\). We will separately specify when the integrated correlators

\[
G=\int_TG_t\,d\nu(t)
\tag{2}
\]

are assumed to satisfy the weak axioms. The moment and polynomial-closure estimates below apply to the component family before that additional assumption.

## Reflection doubling supplies every parameter moment

For every fixed separated configuration \(S\),

\[
\boxed{\quad G_t(S)\in\bigcap_{1\leq p<\infty}L^p(\mu).\quad}
\tag{3}
\]

Translate the entire finite configuration into one open half-space. Translation invariance does not change its correlator. In each positive component, regard the translated configuration as a word \(W\). Vacuum Cauchy–Schwarz gives

\[
|G_t(S)|^2=|B_t(\varnothing,W)|^2
\leq B_t(W,W)=N_W(t).
\tag{4}
\]

The doubled reflected configuration defining \(N_W\) is itself a fixed separated finite configuration. Translate that entire configuration into a half-space and apply (4) again. Repetition gives fixed reflected word norms \(N_{W_j}\) with

\[
|G_t(S)|^{2^j}\leq N_{W_j}(t).
\tag{5}
\]

Every right side is integrable by (1), proving (3). The translations at successive stages are fixed independently of \(t\). They preserve all separations; each new reflected copy lies in the opposite half-space. Point kernels with coincident time coordinates follow from separated configurations by continuity, so no extra ordering restriction is needed in this estimate.

Every \(C_\alpha\) is a finite linear combination of fixed three-point tensor components. A finite set of separated position/component evaluations distinguishes the finite tensor-structure space. Hence (3) implies

\[
C_\alpha\in\bigcap_{p<\infty}L^p(\mu),
\qquad
P(C)\in\bigcap_{p<\infty}L^p(\mu)
\tag{6}
\]

for every polynomial in finitely many coordinates. The second assertion follows from Hölder. The same argument applies to every fixed reflected pair or spectator norm, since its squared norm is an actual correlator. This is stronger than merely assuming all moments of the three-point constants separately: it gives the mixed integrability needed when they multiply spectator functions.

## Extraction without a bounded-coordinate hypothesis

Use the exact-energy coefficient extraction from [the previous note](conformal-negative-extension.md). In component \(t\), its lower-subtracted first-pair expression is bounded by

\[
A\,\|\Psi_t(\varepsilon_0)\|\,\|V_t\|,
\tag{7}
\]

where \(A\) depends on the fixed target energy and geometry, \(\Psi_t(\varepsilon_0)\) is a fixed positive pair state, and \(V_t\) is a fixed reflected spectator word. Earlier extractions contribute only a polynomial \(P(C(t))\). Equations (3)–(6) give

\[
\begin{aligned}
\int |P(C)|\,\|\Psi_t(\varepsilon_0)\|\,\|V_t\|\,d\mu
&\leq \|P(C)\|_{L^2(\mu)}
\bigl\|\|\Psi_t(\varepsilon_0)\|\bigr\|_{L^4(\mu)}
\bigl\|\|V_t\|\bigr\|_{L^4(\mu)}\\
&<\infty.
\end{aligned}
\tag{8}
\]

After the first extraction, local finiteness leaves a finite list of primary/descendant output fields. Their coefficients are linear combinations of \(C_\alpha\), because the metric is fixed. The second, identity extraction is controlled by (8) with these additional polynomial factors. Thus every finite sequence of the pair/triple extractions commutes with the signed integral.

If the integrated hierarchy (2) satisfies the weak axioms on the common field space, its averaged three-point coordinates \(\overline C\) therefore obey

\[
\boxed{\quad
\int_T P(C(t))\,d\nu(t)=P(\overline C)
\quad\text{for every finite-coordinate polynomial }P.
\quad}
\tag{9}
\]

No boundedness, exponential moment, Carleman condition, simultaneous OPE, or uniform high-energy gap was used. Real and imaginary coordinates are extracted by finite combinations of conjugate-labelled triples, keeping the spectator word unchanged.

## Actual correlators belong to the polynomial closure

Let \(\mathcal P\) be the complex algebra of polynomials in finitely many real coordinates \(C_\alpha\). Then, for every fixed finite configuration \(S\), including descendant labels,

\[
\boxed{\quad
G_t(S)\in\overline{\mathcal P}^{\,L^p(\mu)}
\qquad(1\leq p<\infty).
\quad}
\tag{10}
\]

This conclusion does not require the signed integral (2) to be admissible.

Choose a sphere containing a selected source pair and no spectators. Such a sphere exists, for example, around the midpoint of a closest pair in any finite separated configuration. In each positive component let \(\Psi_t\) be its pair state and \(V_t\) the radially reflected spectator word in the positive finite-word completion. Let \(\Pi_E\) be the orthogonal projection onto the finite one-field space of exact energy \(E\). If necessary, extend it by zero on the orthogonal complement of the one-field Hilbert space. The original absolute primary-and-level series may be aggregated into these finite blocks, whose scalar terms are

\[
g_E(t)=\langle V_t,\Pi_E\Psi_t\rangle.
\tag{11}
\]

Orthogonality and Cauchy–Schwarz give

\[
\sum_E|g_E(t)|
\leq
\left(\sum_E\|\Pi_EV_t\|^2\right)^{1/2}
\left(\sum_E\|\Pi_E\Psi_t\|^2\right)^{1/2}
\leq\|V_t\|\,\|\Psi_t\|.
\tag{12}
\]

The last majorant belongs to every finite \(L^p(\mu)\), by reflection doubling and Hölder. The source OPE identifies the sum with the actual component correlator. Therefore its finite exact-energy partial sums converge to that correlator in every finite \(L^p(\mu)\), by dominated convergence. The same bound holds without energy aggregation, for the literal orthogonal primary-and-level groups; aggregation is used only to avoid a basis issue.

Induct on insertion number, simultaneously for every finite \(p\) and every primary/descendant field tuple. The vacuum, one- and two-point functions are constants in \(t\), and the three-point functions are finite linear combinations of \(C_\alpha\). A finite OPE partial sum at the next insertion number has finitely many terms of the form

\[
k\,C_\alpha(t)G_t(S'),
\tag{13}
\]

with \(S'\) a reduced configuration and \(k\) fixed. By induction choose polynomials approximating \(G_t(S')\) in \(L^{2p}(\mu)\). Then

\[
\|C_\alpha(G_t(S')-P)\|_{L^p}
\leq\|C_\alpha\|_{L^{2p}}
\|G_t(S')-P\|_{L^{2p}},
\tag{14}
\]

so that finite sum is approximable by polynomials in \(L^p\). Combine this with the \(L^p\) convergence of its OPE cutoffs to prove (10).

Descendants require no differentiation of a parameter-space \(L^p\) limit. The induction already includes them as external labels. In each positive component, the positive analytic four-point kernel makes the pair-state map strongly real analytic; its derivatives are the descendant pair states. Bounded orthogonal energy projections commute with these derivatives, so (11)–(12) remain valid for their finite grouped OPE coefficients. All conformal derivative coefficients are fixed by the common representation data.

The proof uses full positivity only inside the already positive components. It does not prove a Hilbert norm identification for the possibly indefinite integrated hierarchy.

## Equal moments imply equal actual mixtures

Let \(\nu_1,\nu_2\) be two finite signed measures on positive component hierarchies with the common spectrum and fixed metric. Suppose all reflected word norms are integrable against \(|\nu_1|+|\nu_2|\), and

\[
\int P(C)\,d\nu_1=\int P(C)\,d\nu_2
\quad(P\in\mathcal P).
\tag{15}
\]

Apply (10) with the positive domination measure \(|\nu_1|+|\nu_2|\). For any fixed correlator choose polynomials converging in \(L^1\). Integrating their difference against either signed measure is continuous in that norm. Thus

\[
\boxed{\quad
\int G_t(S)\,d\nu_1(t)=\int G_t(S)\,d\nu_2(t)
\quad\text{for every finite configuration }S.
\quad}
\tag{16}
\]

In particular, an all-moment-zero signed perturbation cannot change any actual correlator, even when the coordinate moment problem is indeterminate. Nonpolynomial dependence of a correlator on the OPE constants does not evade (16): its \(L^1\) polynomial approximation, not pointwise polynomial dependence, is sufficient.

Suppose now that (2) is weak-admissible and that its averaged data \(\overline C\) are realized by some positive hierarchy \(G_0\) with the common spectrum and metric. That hierarchy need not lie in the original parameter support. Adjoin it as one point to the component family and compare \(\nu\) with \(\delta_0\), using the domination measure \(|\nu|+\delta_0\). Its reflected norms are integrable, and (9) gives equality of polynomial moments. Hence

\[
\boxed{\quad G=G_0.\quad}
\tag{17}
\]

No moment-determinacy hypothesis is required. In particular, adding a lognormal zero-moment perturbation around an existing positive CFT cannot hide a higher-point defect under (1).

The remaining possibility is more specific: \(\overline C\) must be a moment character at a point for which no positive hierarchy with the common spectrum and metric is available. Neither (9) nor (10) by itself proves that this point has a positive realization.

## Carleman exclusion of an unrealized data point

A sufficient condition eliminating the remaining possibility is the coordinatewise Carleman condition

\[
\sum_{n=1}^{\infty}
\left(\int |C_\alpha(t)|^{2n}\,d\mu(t)\right)^{-1/(2n)}
=\infty
\qquad\text{for every }\alpha.
\tag{18}
\]

Zero moments in this expression cause no difficulty. For each finite coordinate projection \(\pi\), let

\[
\lambda=\pi_*\nu-\delta_{\pi\overline C},
\qquad
\eta=\pi_*\mu+\delta_{\pi\overline C}.
\]

Then \(|\lambda|\leq\eta\) and every polynomial moment of \(\lambda\) vanishes by (9). Adding the one finite atom preserves each Carleman divergence. The extended Carleman theorem gives density of polynomials in \(L^1(\eta)\); the version with coordinatewise moment conditions is [de Jeu, Theorem 2.3](https://arxiv.org/pdf/math/0111019). The bounded functional \(f\mapsto\int f\,d\lambda\) therefore vanishes identically. Every finite-dimensional signed pushforward is the corresponding point mass, and cylinder-set uniqueness gives

\[
C_*\nu=\delta_{\overline C}.
\tag{19}
\]

Its data fiber has signed mass one and is nonempty. A component in that fiber supplies the positive hierarchy required in (17).

For example, it is sufficient that each individual coordinate have some exponential absolute moment,

\[
\int e^{a_\alpha|C_\alpha|}\,d\mu<\infty,
\qquad a_\alpha>0.
\tag{20}
\]

The elementary bound \(x^{2n}\leq(2n)!a_\alpha^{-2n}e^{a_\alpha x}\) makes the terms in (18) bounded below by a constant multiple of \(1/n\). The scales \(a_\alpha\) need not be uniform over the field list. Condition (18) is strictly a sufficient additional integrability condition; reflection doubling supplies all finite moments but not their Carleman growth bound.

## Explicit signed evaluation outside the component parameter set

There is an elementary signed measure showing why the final realization issue cannot be dismissed by the existence of all moments. Fix \(q>1\) and \(s<0\), and put \(x_n=q^n\), \(n\geq0\). For the finite node set \(x_0,\ldots,x_N\), define the Lagrange weights

\[
w_n^{(N)}(s)=
\prod_{\substack{0\leq m\leq N\\m\ne n}}
\frac{s-q^m}{q^n-q^m}
\qquad(0\leq n\leq N).
\tag{21}
\]

For every polynomial \(p\) of degree at most \(N\), finite interpolation gives

\[
p(s)=\sum_{n=0}^Nw_n^{(N)}(s)p(q^n).
\tag{22}
\]

Let

\[
M_s=\prod_{m=0}^{\infty}(1+|s|q^{-m})<\infty,
\qquad
P_q=\prod_{k=1}^{\infty}(1-q^{-k})>0.
\]

Separating the factors with \(m<n\) and \(m>n\) gives the uniform bound

\[
|w_n^{(N)}(s)|
\leq \frac{M_s}{P_q^2}\,q^{-n(n+1)/2}.
\tag{23}
\]

For \(m<n\), the powers of \(q\) contribute \(q^{n(n-1)/2-n^2}\); each of the two remaining denominator products is at least \(P_q\). The numerator product is at most \(M_s\). For fixed \(n\), the weights have the nonzero limit

\[
w_n(s)=
\prod_{m<n}\frac{s-q^m}{q^n-q^m}
\prod_{m>n}\frac{1-sq^{-m}}{1-q^{n-m}},
\qquad \operatorname{sgn}w_n(s)=(-1)^n.
\tag{24}
\]

The bound (23), multiplied by any fixed power of \(q^n\), is summable. Dominated convergence in (22) therefore proves

\[
\boxed{\quad
\nu_s:=\sum_{n=0}^{\infty}w_n(s)\delta_{q^n},
\qquad
\int x^k\,d\nu_s(x)=s^k
\quad(k\geq0).
\quad}
\tag{25}
\]

This is a finite signed measure with every absolute polynomial moment finite, supported on \([1,\infty)\), representing evaluation at the negative point \(s\). In particular, total mass is one and its first moment is negative. It is stronger for the present diagnostic than a zero-moment perturbation of a point mass already in the support.

Equation (25) is not a CFT construction. To use it, one would still need complete positive common-spectrum hierarchies at the node parameters, integrability of every reflected word norm, physical OPE data whose polynomial moments produce an admissible target, and the target hierarchy's literal all-point OPE. No such family has been supplied. A selected four-point crossing ray does not supply these ingredients.

## Complete families from field reidentification

Unbounded physical data are easy to obtain from one complete positive CFT by unbounded changes of field coordinates. This does not give the required mechanism.

Let \(G_0\) be a fixed complete positive hierarchy and let \(R_b(t)\) be invertible adjoint-compatible changes of basis in its finite primary multiplicity blocks, fixing the identity. Define \(G_t\) by applying \(R(t)\) to every external field. Each component is complete and positive, has the same spectrum, and may have unbounded physical metrics and three-point entries. For each fixed external tuple its entire spacetime dependence lies in a finite-dimensional span

\[
G_t(X)=\sum_{j=1}^M a_j(t)f_j(X)
\tag{26}
\]

of fixed correlators of \(G_0\). Choose an independent basis of this span and finitely many separated configurations whose evaluation matrix is invertible. Each \(a_j(t)\) is then a finite linear combination of integrable component correlators. Every linear sequential coefficient extraction commutes with the integral on this finite-dimensional space. Thus the full physical data \(Z=(g,C)\) satisfy the moment identities of [the variable-metric finite-mixture proof](conformal-negative-extension.md), even without bounds on \(R_b\) or \(R_b^{-1}\).

One can then recover the field-coordinate orbit algebraically. For real orthogonal multiplicity blocks, and likewise for complex unitary blocks with their adjoint partners, every complete contraction of \(C,\overline C\) with inverse metrics is constant along this orbit. Such a contraction is a rational function of the physical data with denominator a product of powers of the finite determinants \(\det g_b\). Clearing denominators gives a polynomial identity. The moment identity transfers it to \((\overline g,\overline C)\); nondegeneracy of the candidate metric permits division again.

Normalize \(\overline g\). The normalized averaged tensors have all the same complete contractions as the base tensors. Pair contractions generate the invariant polynomials for the finite orthogonal or unitary tensor representation; see [Deligne–Lehrer–Zhang, Section 1.1](https://publications.ias.edu/sites/default/files/2015-06-ortho.pdf) for the orthogonal statement and [Schrijver](https://arxiv.org/abs/math/0604240) for mixed unitary tensor invariants. These invariants separate compact orbits: if two compact orbits are disjoint, approximate a continuous separating function by a polynomial on their union and average that polynomial over the compact group. Hence every finite collection of averaged normalized tensors belongs to the base orbit. The finite-intersection property in the compact product of block groups gives one simultaneous blockwise isometry matching all tensors. Undo the metric normalization and use full-data uniqueness. The integrated weak-admissible hierarchy is another field reidentification of \(G_0\), and is positive.

Thus noncompact normalization changes and ill-conditioned finite-block basis changes cannot supply a counterexample, despite providing complete families with unbounded physical coordinates. No complete common-spectrum family with unbounded normalized OPE data and varying normalized algebra was constructed in this exploration.

## Remaining boundary

Under the common-metric hypothesis and (1), the single-pair OPE and positive component kernels now control every finite extraction and every actual correlator's parameter-space polynomial approximation. A proposed construction cannot retain the same polynomial moments as a positive hierarchy while changing only its higher correlators.

The remaining signed-mixture possibility is an unrealized moment character, as illustrated algebraically by (25), whose data still admit a complete weak hierarchy and a negative finite Gram test. Establishing such a family is substantially more than selecting an unbounded four-point amplitude. Conversely, a theorem that every such character is positively realizable would exclude this route completely. The original weak axioms do not presently supply that realization theorem or the Carleman growth estimate.

General variable-metric component families remain a separate case: reflection doubling controls physical correlator coordinates but need not control inverse metrics. The field-reidentification result handles one complete such family by finite spacetime dependence; it is not a proof for every varying-metric family. The fixed CFT proposition remains unresolved.
