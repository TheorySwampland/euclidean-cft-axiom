# Conserved-current flux and local charge action

Status: the locked weak axioms imply an exact finite local sphere-flux action and all-point charge Ward identities for conserved symmetric traceless currents. This closes the integration gap identified in [the crossing-ray construction](crossing-realization.md). It does not close the charge action on the selected heavy scalar or classify completions of the ray. Complete Gaussian realizations of its dimension-four version exist for every \(0\leq\lambda\leq1\); the analysis below does not decide whether \(\lambda>1\) has a complete weak-CFT realization. Recorded 2026-11-15; not independently reviewed.

The subsequent [charge-algebra note](charge-algebra.md) derives exact radial adjoints, essential self-adjointness of Hermitian zero-grade charges, and mixed-current inequalities on scalar-primary spaces with \(0<h\leq d\). The separate [pair-cover theorem](pair-cover-positivity.md) enforces positive \(H\)-only words through length four in any full completion of the integer-spectrum ray.

The later [Gaussian spectral restriction](gaussian-spectral-restriction.md) gives an additional special case: a conserved vector whose full tensor self-four-point function is Gaussian has zero charge on every local field in \(d\geq3\). The proof uses the resulting full-field cone momentum support and a rotation-averaged current profile. It does not apply to a general current with non-Gaussian self-four-point data.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and [input guide](../input/README.md) govern this argument. The inputs beyond the literal source axioms are previously derived consequences, namely [all-point null decoupling](cft-specific-route.md) and [source-local uniform single-pair convergence](descendant-convergence.md). No positivity of higher words, local stress tensor, uniqueness of a spin-two current, or simultaneous cluster expansion is assumed.

## Flux theorem

Let \(J_{\mu_1\ldots\mu_s}\) be a symmetric traceless primary of integer spin \(s\geq1\) and dimension

\[
\Delta_J=d+s-2.
\tag{1}
\]

Its divergence descendant is null in the positive one-field conformal module. The already established null-decoupling result therefore gives

\[
\partial^{\mu_1}\langle J_{\mu_1\ldots\mu_s}(x)\,W\rangle=0
\tag{2}
\]

for every finite separated spectator word \(W\), including descendants.

First take a constant symmetric traceless tensor \(\xi^{\mu_2\ldots\mu_s}\). For a homogeneous local field \(A(y)\), of dimension \(\Delta_A\), and spectators outside \(B(y,R)\), define

\[
\mathcal F_r(A;W)=\int_{|x-y|=r}dS^\mu\,
\xi^{\mu_2\ldots\mu_s}
\langle J_{\mu\mu_2\ldots\mu_s}(x)A(y)W\rangle,
\qquad 0<r<R.
\tag{3}
\]

There is a finite local field \(Q_{J,\xi}A(y)\), of exact dimension \(\Delta_A+s-1\), such that

\[
\boxed{\quad
\mathcal F_r(A;W)=\langle(Q_{J,\xi}A)(y)W\rangle
\quad(0<r<R).
\quad}
\tag{4}
\]

The finite field is defined modulo the already decoupled one-field null relations. Its coefficients depend only on the \(J\times A\) OPE and \(\xi\), not on the spectator word.

### Single-pair integration

Expand the pair \(J(y+r\omega)A(y)\) about the independent fixed center \(y\). In the literal primary-and-level grouping, let \(C_{k,n}(\omega)\) be the finite local output combination before its contraction with spectators, with energy \(E_{k,n}=\Delta_k+n\). Homogeneity gives

\[
J(y+r\omega)A(y)
\sim\sum_{k,n}r^{E_{k,n}-\Delta_J-\Delta_A}
C_{k,n}(\omega;y).
\tag{5}
\]

Equation (5) is used only inside its single-pair convergence domain. For every fixed ordinary spectator tuple, the source convergence theorem gives uniform tails on the compact sphere \(x=y+r\omega\), including the finite components of the current. Therefore the sphere integral commutes with this one sum. To be explicit, the integral of the summed absolute tail is bounded by the sphere area times the supremum of that summed tail; no sum of separate component suprema is needed. After the finite angular contraction, write the output as \(B_{k,n}\). Then

\[
\mathcal F_r(A;W)=
\sum_{k,n}r^{E_{k,n}-b}\langle B_{k,n}(y)W\rangle,
\qquad b=\Delta_A+s-1,
\tag{6}
\]

with absolute convergence at every \(0<r<R\). The \(B_{k,n}\) are universal finite OPE coefficient combinations, obtained by angular integration of (5). The factor \(r^{d-1}\) from the surface measure is the reason that the exponent is \(E_{k,n}-b\).

The all-point divergence equation and the ordinary divergence theorem on a puncture-free annulus imply that \(\mathcal F_r\) is independent of \(r\). Local finiteness of the spectrum allows terms of the same exact output energy in (6) to be combined by finite sums. The exponents form a locally finite set bounded below.

An elementary uniqueness argument now applies. Fix any permissible \(r_0>0\). There are only finitely many negative exponents. If the smallest had a nonzero coefficient, multiplying (6) by the opposite power of \(r\) and sending \(r\downarrow0\) would contradict radius independence. Absolute convergence at \(r_0\) supplies a dominating sequence for the remaining terms. Remove the finitely many negative exponents in this way. The strictly positive exponents then vanish in the same dominated limit, leaving precisely the exponent-zero coefficient. Consequently

\[
Q_{J,\xi}A=
\sum_{\Delta_k+n=\Delta_A+s-1}B_{k,n}.
\tag{7}
\]

This is a finite sum. The argument does not require a gap uniform over all dimensions, an estimate on spectral density, or the interchange of two infinite OPE sums. Possible cancellations between different primaries at the same energy are harmless because that grouping is finite.

The proof first establishes (4) for ordinary spectators. Differentiating this already established finite-field identity supplies arbitrary descendant spectators. Descendant source fields are covered directly by the source-descendant convergence theorem; their homogeneous dimensions replace \(\Delta_A\) in the same calculation. Thus no unrestricted spectator-differentiation theorem for an infinite OPE is required.

### Polynomial conformal Killing tensor

The same construction applies to a symmetric traceless polynomial tensor \(\xi(x)\) of rank \(s-1\) satisfying

\[
\bigl[\partial_{(\mu_1}\xi_{\mu_2\ldots\mu_s)}\bigr]_{\mathrm{STF}}=0.
\tag{8}
\]

The vector \(j_\mu=J_{\mu\mu_2\ldots\mu_s}\xi^{\mu_2\ldots\mu_s}\) is conserved away from insertions: current conservation eliminates the derivative of \(J\), and the remaining term vanishes by symmetry, tracelessness and (8). This is a direct tensor contraction, independent of a Noether or stress-tensor interpretation.

Expand the polynomial about the insertion point,

\[
\xi(y+r\omega)=\sum_{p=0}^{L}r^p\xi_{p,y}(\omega).
\tag{9}
\]

Each homogeneous term separately satisfies (8), since that equation has constant coefficients and lowers polynomial degree by one. The degree-\(p\) part of the flux therefore selects only

\[
\boxed{\qquad E_{\rm out}=\Delta_A+s-1-p.\qquad}
\tag{10}
\]

The resulting \(Q_{J,\xi}A(y)\) is again a finite local combination, with polynomial position-dependent coefficients and finitely many energy grades. Terms for which the right side of (10) is negative give zero. It is sufficient here to consider polynomial solutions with \(L\leq2(s-1)\); constant tensors and symmetric traceless products of ordinary conformal Killing vectors provide such examples. No classification of all conformal Killing tensors is needed for the result.

## Global Ward identity

For any polynomial tensor in the preceding class and any finite separated fields \(A_i(x_i)\), integrate its conserved current over a large ball with disjoint small balls around all insertions removed. The inner boundaries have the opposite orientation from (3), hence

\[
\int_{|x|=R}dS^\mu\,
\xi^{\mu_2\ldots\mu_s}(x)
\langle J_{\mu\mu_2\ldots\mu_s}(x)\prod_iA_i(x_i)\rangle
=\sum_i\langle A_1\cdots(Q_{J,\xi}A_i)(x_i)\cdots A_N\rangle.
\tag{11}
\]

Conformal covariance and regularity at a current insertion at infinity give a uniform bound \(O(R^{-2\Delta_J})\) for the current correlator on the outer sphere. One can see the uniformity by applying an inversion centered away from the finitely many other insertion points; the transformed current approaches a regular finite point, and its index rotation is bounded. The polynomial and surface measure therefore bound the outer integral by

\[
O\!\left(R^{d-1+L-2(d+s-2)}\right)
=O\!\left(R^{L-d-2s+3}\right).
\tag{12}
\]

For \(L\leq2s-2\), the exponent is at most \(1-d<0\). The outer flux vanishes. This proves the exact all-point identity

\[
\boxed{\qquad
\sum_i\langle A_1\cdots(Q_{J,\xi}A_i)(x_i)\cdots A_N\rangle=0.
\qquad}
\tag{13}
\]

The same punctured-domain argument works for a finite contour enclosing a subset of the insertions. Thus these finite local actions act as derivations on separated products inside correlators. They annihilate the identity. For constant \(\xi\), they map each finite one-field energy space into the finite space at energy \(\Delta+s-1\), so they are algebraic operators on the finite-energy one-field domain. None of these statements identifies a higher-word correlator with a norm in that Hilbert space.

In particular, the theorem does not assert that a conserved spin-two field generates geometric translations on every local field. That stronger identification remains extra information. This distinction matches the source's explicit separation of its weak axioms from additional stress-tensor and current Ward data at the end of [Section 2.3](https://arxiv.org/abs/2104.02090v2).

## Exact realization of part of the crossing ray

In \(d=4\), write

\[
G_a(u,v)=1+u^a+(u/v)^a,
\qquad
R=G_1G_3-G_4,
\qquad
F_\lambda=G_4+\lambda R.
\tag{14}
\]

Take independent normalized real Gaussian fields \(\phi,\chi,\eta\) of dimensions \(1,3,4\). The first is an ordinary free scalar, while the latter two are generalized free. Their finite tensor-product Gaussian hierarchy, with its Wick composite fields and descendants, gives a complete locally finite positive CFT system. The dimension-four primary \(X=\phi\chi\) has normalized four-point function \(F_X=G_1G_3\).

For \(0\leq t\leq1\), set

\[
H=\sqrt t\,\phi\chi+\sqrt{1-t}\,\eta.
\tag{15}
\]

Independence and the normalized two-point functions give

\[
F_H=t^2G_1G_3+(1-t)^2G_4+2t(1-t)G_4
=G_4+t^2R.
\tag{16}
\]

Thus every \(0\leq\lambda\leq1\) has a complete realization, with \(t=\sqrt\lambda\). The normalized scalar \(\psi=:\!\phi^2\!:/\sqrt2\), of dimension two, has \(C_{HH\psi}=\sqrt2\,t\), as required by the ray's coefficient \(C_{HH\psi}^2=2\lambda\). This gives all mixed correlators and all exchanged fields for each of these models. It does not realize the arbitrarily large parameters or the growing-dimension rays in the crossing note.

There is also an exact bound in a larger explicit Gaussian class. With independent dimension-one fields \(\phi_i\), dimension-three fields \(\chi_j\), and dimension-four fields \(\eta_a\), take a real normalized combination

\[
H=\sum_{ij}M_{ij}\phi_i\chi_j+\sum_ac_a\eta_a,
\qquad
\operatorname{tr}(MM^{\mathsf T})+\sum_ac_a^2=1.
\tag{17}
\]

The common Wick pairings give \(G_4\), and the six unequal \(\phi\)- and \(\chi\)-pairings give \(R\) with coefficient

\[
\lambda=\operatorname{tr}[(MM^{\mathsf T})^2]
\leq[\operatorname{tr}(MM^{\mathsf T})]^2\leq1.
\tag{18}
\]

Finite positive sector sums do not increase this bound while preserving the ray's constant coefficient. If sector \(\alpha\) has weight \(p_\alpha\), heavy-field squared norm \(q_\alpha\), and normalized parameter \(\lambda_\alpha\leq1\), the required two-point normalization and constant coefficient give

\[
\sum_\alpha p_\alpha q_\alpha=1,
\qquad
\sum_\alpha p_\alpha q_\alpha^2=1.
\tag{19}
\]

Zero variance forces \(q_\alpha=1\) in every positive-weight sector, so \(\lambda=\sum_\alpha p_\alpha\lambda_\alpha\leq1\). Otherwise the extra dimension-zero exchange produces a surplus constant coefficient. Equations (18)–(19) are bounds only for the specified Gaussian and finite-sector constructions, not for arbitrary weak CFTs.

## Charge action does not close on the heavy scalar

The exact \(\lambda=1\) model already exposes the missing information in a proposed closed Ward equation. Let \(T^\phi_{\mu\nu}\) be the free scalar's stress tensor, with its constant-vector flux normalized to act by \(Q_\mu\phi=\partial_\mu\phi\) and \(Q_\mu\chi=0\). Then

\[
Q_\mu H=A_\mu:=(\partial_\mu\phi)\chi.
\tag{20}
\]

Put \(B_\mu=\phi\partial_\mu\chi\). At the origin, the conformal commutator on scalar primaries gives

\[
K_\nu A_\mu=2\delta_{\mu\nu}H,
\qquad
K_\nu B_\mu=6\delta_{\mu\nu}H.
\tag{21}
\]

Consequently \(V_\mu=3A_\mu-B_\mu\) is a dimension-five vector primary, and

\[
\boxed{\qquad Q_\mu H=\tfrac14\partial_\mu H+\tfrac14V_\mu.\qquad}
\tag{22}
\]

For a fixed component, the tensor-product radial norms are \(\|A_\mu\|^2=2\), \(\|B_\mu\|^2=6\), and \(\langle A_\mu,B_\mu\rangle=0\). Hence \(\|V_\mu\|^2=24\), while \(V_\mu\) is orthogonal to \(\partial_\mu H\). The additional primary is nonzero. It is absent from the identical-scalar \(H\times H\) OPE because its spin is odd, but it occurs in the charge action extracted from \(T^\phi\times H\).

The four-heavy Ward identity is therefore

\[
0=\frac14\sum_i\partial_{x_i^\mu}\langle H_1H_2H_3H_4\rangle
+\frac14\sum_i\langle H_1\cdots V_\mu(x_i)\cdots H_4\rangle.
\tag{23}
\]

The first term vanishes by ordinary translation covariance. The identity concerns new mixed correlators and imposes no additional closed differential equation on \(F_1\). The higher-spin charges likewise can have several finite local outputs at the energy selected by (10). Finiteness alone does not reduce their action to a derivative of \(H\).

This also explains why the nonzero \(HHJ_s\) block coefficient determines only selected projections of the charge action. It does not determine the entire \(J_s\times H\) OPE, and an identical-scalar four-point function cannot reveal every field required in that OPE. Current degeneracy is another possible source of missing mixed data.

## Remaining completion problem

The integration and shrinking-sphere steps are now consequences of the weak axioms: all-point conservation, source-local convergence, homogeneity, and local finiteness suffice. Any proposed completion of the ray must obey the finite flux formula (7), its polynomial version (10), and the all-point Ward identity (13).

The next step must control the other finite charge images or their algebra using mixed current and scalar OPEs. Neither their values nor a uniform bound on their growth is supplied by the selected \(HHHH\) function. The explicit example (22) rules out silently replacing each conserved spin-two flux by the full translation generator. The range \(0\leq\lambda\leq1\) is realizable; no general obstruction to \(\lambda>1\), and no bound for an arbitrarily growing heavy tower coupled to one fixed light field, is proved here.

Existing higher-spin rigidity theorems cannot be inserted at this point without further work. The statements of [Alba–Diab in four dimensions](https://arxiv.org/abs/1307.8092) and [in dimensions greater than three](https://arxiv.org/abs/1510.02535) explicitly assume a unitary CFT with a unique stress tensor. Those hypotheses are not established by the flux theorem, and the locked problem does not grant full reflection positivity. These sources identify a scope boundary; they are not used to infer rigidity of the weak-CFT hierarchy.
