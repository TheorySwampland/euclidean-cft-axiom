# Dirichlet-series seed route

Status: partial mathematical result, 2026-11-15. The general CFT spectrum remains unresolved. Two restricted seed theorems below cover a lattice spectrum and a uniformly separated spectrum. This note uses the exact problem in [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md); no stronger OPE axiom is being adopted.

Subsequent result: [the general seed note](general-seed.md) constructs a counterexample to the unrestricted abstract implication, even with locally normal iterated convergence on a full complex product. Thus the general CFT theorem must use information beyond this abstraction. The restricted results below are unaffected.

## Abstract question

Let \(A=(A_{ij})_{i,j\geq0}\) be a Hermitian matrix whose finite principal submatrices are positive semidefinite, and let \(\lambda_i\geq0\) be locally finite real exponents. Suppose

\[
h_i(t)=\sum_j A_{ij}t^{\lambda_j},\qquad
F(s,t)=\sum_i s^{\lambda_i}h_i(t)
\]

converge absolutely in each displayed sum for every real \(s,t\in(0,1)\). Require also equality with the reverse iterated sum, equivalently the Hermitian identity \(F(s,t)=\overline{F(t,s)}\), and joint real analyticity of \(F\) on this square. The desired implication is that \(F\) is a positive semidefinite kernel, or at least has a nonempty open positive region.

The assumptions do not include absolute convergence of the ungrouped double sum. The tridiagonal example in [the operator route](operator-route.md) shows why convergence at a single parameter value is insufficient. An entire open rectangle is the additional resource in the question here.

## A result for lattice exponents

**Proposition.** The abstract implication holds if all exponents belong to one lattice \(\lambda_0+h\mathbb Z_{\geq0}\), with \(h>0\). This is a restricted theorem, not a conclusion for the source's arbitrary discrete real spectrum.

Divide \(F(s,t)\) by the positive separable factor \(s^{\lambda_0}t^{\lambda_0}\), change variables \(s^h\mapsto s\), \(t^h\mapsto t\), and aggregate any finite degeneracy at each lattice level. It therefore suffices to treat \(\lambda_i=i\in\mathbb Z_{\geq0}\), inserting zero rows and columns for absent levels. Aggregation preserves positive semidefiniteness because it is a finite congruence at each level.

Let \(D=\{z:|z|<1\}\) and \(I=(0,1)\). For \(t\in I\), the absolutely convergent power series

\[
F(z,t)=\sum_{i=0}^\infty z^i h_i(t)
\]

is holomorphic on \(D\). Indeed, convergence at every positive real radius less than one gives normal convergence on every smaller closed disk. The reverse iterated sum similarly gives a holomorphic function \(F(s,w)\) on \(D\) for every \(s\in I\). These definitions agree on \(I\times I\). Thus they define a separately holomorphic function on the cross

\[
X=(D\times I)\cup(I\times D).
\]

The classical cross theorem extends this function holomorphically to

\[
\widehat X=\{(z,w)\in D^2:h_{I,D}^*(z)+h_{I,D}^*(w)<1\},
\]

where \(h^*_{I,D}\) is the regularized relative extremal function. No common bound for all slices is required by this theorem. A primary statement is Jarnicki–Pflug, [*A remark on the identity principle for analytic sets*, Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/87626), *Colloquium Mathematicum* 123 (2011), 21–26, DOI 10.4064/cm123-1-2. The earlier [*Cross theorem*, Theorem 4 and Lemma 2](https://www.impan.pl/shop/publication/transaction/download/product/84570), *Annales Polonici Mathematici* 77 (2001), 295–302, gives the classical theorem and the invariance of the extremal function under deletion of a polar set.

Crucially, \(h^*_{I,D}(0)=0\). One way to see this is to add the point \(0\) to the interval. A closed interval endpoint is locally regular, and deleting the polar singleton \(\{0\}\) does not change the regularized relative extremal function. Hence \(\widehat X\) contains a bidisk centered at \((0,0)\).

Write the Taylor series of the resulting holomorphic extension there. For fixed small positive \(t\), its \(z^i\) coefficient is \(h_i(t)\), by uniqueness of the ordinary power series in \(z\). Each \(h_i\) is itself holomorphic on \(D\), with Taylor coefficient \(A_{ij}\) at order \(j\). The identity theorem therefore identifies the joint Taylor expansion as

\[
\widehat F(z,w)=\sum_{i,j\geq0}A_{ij}z^i w^j
\]

on a sufficiently small bidisk. This is now a genuinely absolutely convergent double Taylor series, derived rather than assumed. For positive real \(s,t\) in that bidisk, its square partial sums are positive kernels because \(A\) is positive semidefinite. Their limit is positive semidefinite as well. Thus \(F\) has a nonempty open positive region.

The real-analytic positive-kernel continuation lemma in [the analytic route](analytic-route.md) then gives positivity throughout \((0,1)\). Alternatively, Neeb–Ólafsson's analytic-kernel theorem supplies this final propagation step after the appropriate local complexification.

The proof also works for a finite-dimensional matrix-valued \(F\), using block coefficient matrices. This is the form relevant to finitely many different word types and pair shapes. One must keep the block positivity; positivity of each individual scalar diagonal sector alone would not prove mixed-word positivity.

## Why the same proof does not yet cover general exponents

For arbitrary real \(\lambda_i\), the change \(s=e^{-z}\), \(t=e^{-w}\) gives Dirichlet series holomorphic in the right half-plane \(H=\{\operatorname{Re}z>0\}\), on the cross

\[
(H\times\mathbb R_{>0})\cup(\mathbb R_{>0}\times H).
\]

The cross theorem still gives a joint extension. However, the collision endpoint \(s=t=0\) has become \(\operatorname{Re}z=\operatorname{Re}w=+\infty\), not an interior point of the complex domain. There is no ordinary Taylor expansion at this endpoint. Thus the decisive coefficient-identification and double-convergence step above no longer follows.

Geometrically, the natural relative extremal function for the positive ray in the right half-plane is proportional to the absolute polar angle, giving an envelope of the form

\[
|\arg z|+|\arg w|<\frac\pi2.
\]

This observation is a guide, not a needed input to the proved lattice case. The envelope permits a finite amount of independent imaginary displacement at fixed real parts; it does not provide two entire vertical lines simultaneously. Standard coefficient extraction for arbitrary Dirichlet spectra uses long imaginary averages, and arbitrarily small energy gaps can worsen the required averaging scale. Discreteness in the source means local finiteness only; it supplies no uniform lower bound on spectral gaps and no lattice structure.

The remaining candidate lemma was a genuinely generalized-series statement: can positive semidefiniteness of \(A\), together with the full open-rectangle iterated convergence, force a positive kernel even when no joint absolute coefficient sum exists? The subsequent [counterexample](general-seed.md) answers this abstract question negatively.

## A result for uniformly separated exponents

**Proposition.** Suppose the distinct exponents obey \(\inf_{i\ne j}|\lambda_i-\lambda_j|=\delta>0\), after aggregating any finite exact degeneracy. Then the abstract implication holds. In fact, absolute convergence of the joint double sum follows in a sufficiently small positive square.

Put \(\mathcal F(z,w)=F(e^{-z},e^{-w})\), and \(b_i(w)=\sum_j A_{ij}e^{-\lambda_jw}\). The assumptions give the separately holomorphic cross on \((H\times\mathbb R_{>0})\cup(\mathbb R_{>0}\times H)\) discussed above. Its cross-theorem extension contains

\[
\{R+i\tau:|\tau|\leq T\}\times
\{R+i\sigma:|\sigma|\leq T\}
\]

for every prescribed finite \(T\), provided \(R\) is large enough. No explicit extremal-function formula is needed: positive real dilations preserve both \(H\) and the positive ray, the extremal function vanishes at \(1\), and upper semicontinuity makes it smaller than \(1/2\) near \(1\). Scale such a neighborhood by a sufficiently large \(R\).

Choose \(2T>2\pi/\delta\). Ingham's inequality makes \(e^{-i\lambda_j\tau}\) a Riesz sequence in \(L^2([-T,T])\). Consequently there are bounded linear coefficient extractors

\[
L_i(f)=\int_{-T}^T f(\tau)\psi_i(\tau)\,d\tau,
\qquad
L_i(e^{-i\lambda_j\tau})=\delta_{ij},
\qquad \sup_i\|\psi_i\|_2<\infty.
\]

The inequality originates in A. E. Ingham, [*Some trigonometrical inequalities with applications to the theory of series*](https://doi.org/10.1007/BF01180426), *Mathematische Zeitschrift* 41 (1936), 367–379. A proof with explicit normalization is available in Jaming–Saba, [arXiv:2311.17714v1, Theorem A and Section 2.1](https://arxiv.org/pdf/2311.17714v1). The latter uses \(e^{2\pi i\lambda t}\), so its threshold is rescaled here.

For positive real \(w\), uniform convergence of the outer Dirichlet series on the finite vertical segment gives

\[
L_i\bigl(\tau\mapsto\mathcal F(R+i\tau,w)\bigr)
=e^{-R\lambda_i}b_i(w).
\]

The left side has a holomorphic continuation to an open connected neighborhood of the second vertical segment, by the joint cross extension and integration over a compact first segment. The identity theorem extends the displayed equality to \(w=R+i\sigma\), \(|\sigma|\leq T\). Apply \(L_j\) in \(\sigma\), using the absolutely convergent row series for \(b_i\). This yields

\[
e^{-R(\lambda_i+\lambda_j)}A_{ij}
=\int_{-T}^T\!\int_{-T}^T
\mathcal F(R+i\tau,R+i\sigma)
\psi_i(\tau)\psi_j(\sigma)\,d\tau\,d\sigma.
\]

The compact integration set lies inside the extension domain. Its supremum norm and the uniform \(L^1\) bounds on the extractors therefore imply

\[
|A_{ij}|\leq C e^{R(\lambda_i+\lambda_j)}
\]

with one constant \(C\). Since uniform separation gives \(\sum_i e^{-\varepsilon\lambda_i}<\infty\) for every \(\varepsilon>0\), the double series converges absolutely for \(s,t<e^{-R}\). It equals the iterated sum there, so finite positive coefficient matrices give a positive kernel seed. Analytic continuation of positive kernels finishes the proof.

This argument is also valid for a fixed finite block of external labels. It proves more than positivity only under the extra uniform-gap assumption. Arbitrarily near-degenerate exponents are explicitly allowed in the source and cannot be silently replaced by this assumption.

## Constraint on the general strategy

The paired near-degenerate example in [the analytic route](analytic-route.md) satisfies the full open-rectangle iterated hypotheses with a positive kernel, while the ungrouped double absolute sum diverges everywhere. Thus joint absolute convergence is not the correct general target. Its use in the two restricted propositions is justified by their extra spectral conditions. A proof for the exact problem must permit cancellations within suitable finite groups or transfer positivity without normal convergence of the natural energy-cutoff sums.

## Relation to the CFT OPE

Contract a selected pair about a fixed center, leaving the other insertions fixed and separated. After removing the known external scaling factors, the OPE groups scale as \(s^{\Delta_k+n}\), with the source's finite sum over tensor structures, components and level-\(n\) derivatives retained inside each group. Reflect and contract the paired bra cluster with a second parameter \(t\). Under an induction hypothesis giving positivity for the shorter words, the matrix of pair-reduced words is positive semidefinite on finite subsets. The single-pair OPE supplies the two iterated sums.

This is the intended origin of the abstract kernel. A full application must specify the common contraction rectangle for all finitely many word shapes, account for descendant insertions, and show all grouping and differentiation operations respect the literal source axiom. The restricted propositions do not by themselves settle these implementation details, and neither a lattice assumption nor a uniform spectral gap can be added to the fixed problem. They give nontrivial restricted models of the missing analytic step. See [the OPE kernel reduction](ope-kernel-reduction.md) for the grouped finite-label formulation.
