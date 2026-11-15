# Charge action and the crossing ray

Recorded 2026-11-15. This note supplies an exact completion of the crossing ray for \(0\leq\lambda\leq1\), and an explicit reason why the conserved-current Ward identity cannot be closed on the selected heavy scalar alone. It does not exclude a complete weak-CFT extension for \(\lambda>1\).

## Exact completion

In four dimensions take independent real Gaussian fields \(\phi,\chi,\eta\) of dimensions \(1,3,4\), respectively. Here \(\phi\) is the ordinary free scalar and the other fields are generalized free. Normalize their two-point functions to one. The finite tensor product of their ordinary Gaussian hierarchies is a complete locally finite positive system; the composite \(X=\phi\chi\) is a dimension-four primary with normalized two-point function and reduced four-point function

\[
F_X=G_1G_3=G_4+R.
\]

For \(0\leq t\leq1\), set

\[
H=\sqrt{t}\,X+\sqrt{1-t}\,\eta.
\]

The two-point function of \(H\) is normalized. Gaussian independence gives

\[
F_H=t^2F_X+(1-t)^2G_4+2t(1-t)G_4
=G_4+t^2R.
\]

Thus every \(\lambda\in[0,1]\) has a complete Gaussian mixed/hierarchy extension, with \(t=\sqrt\lambda\). This assertion concerns the entire tensor-product field theory, including all ordinary Wick composite fields, rather than an independent assignment of the selected four-point function.

More generally, for independent dimension-one fields \(\phi_i\), dimension-three fields \(\chi_j\), and dimension-four fields \(\eta_a\), take the real normalized bilinear combination

\[
H=\sum_{ij}M_{ij}\phi_i\chi_j+\sum_a c_a\eta_a,
\qquad
\operatorname{tr}(MM^{\mathsf T})+\sum_a c_a^2=1.
\]

Wick contraction gives exactly

\[
F_H=G_4+\lambda R,
\qquad
\lambda=\operatorname{tr}[(MM^{\mathsf T})^2]
\leq[\operatorname{tr}(MM^{\mathsf T})]^2\leq1.
\]

The middle coefficient comes from the six contractions in which the \(\phi\) pairing differs from the \(\chi\) pairing. The three common pairings, and the independent \(\eta\) contributions, give the normalized \(G_4\) part. This is a precise obstruction only inside this bilinear Gaussian class.

Finite direct sums of these realizations do not raise the bound while preserving the ray's constant coefficient. If sector \(\alpha\) has positive probability \(p_\alpha\), heavy-field squared norm \(q_\alpha\geq0\), and ray parameter \(\lambda_\alpha\leq1\), normalization and the required constant term give

\[
\sum_\alpha p_\alpha q_\alpha=1,
\qquad
\sum_\alpha p_\alpha q_\alpha^2=1.
\]

Consequently \(q_\alpha=1\) in every positive-probability sector, by vanishing variance, and \(\lambda=\sum_\alpha p_\alpha\lambda_\alpha\leq1\). Extra dimension-zero fields cannot hide the surplus constant coefficient in this explicit construction.

## Nonclosed spin-two action

Already the exact \(\lambda=1\) realization shows the limitation of a Ward identity containing only \(H\). Let \(T^{\phi}_{\mu\nu}\) be the free scalar's stress tensor and normalize its constant-vector charge \(Q_\mu\) so that \(Q_\mu\phi=\partial_\mu\phi\), while \(Q_\mu\chi=0\). Then

\[
Q_\mu H=A_\mu:=(\partial_\mu\phi)\chi.
\]

Define \(B_\mu=\phi\partial_\mu\chi\). At the origin the conformal commutator on scalar primaries gives

\[
K_\nu A_\mu=2\delta_{\mu\nu}H,
\qquad
K_\nu B_\mu=6\delta_{\mu\nu}H.
\]

Therefore

\[
V_\mu:=3A_\mu-B_\mu
\]

is a dimension-five vector primary. Since \(\partial_\mu H=A_\mu+B_\mu\), the exact local charge action is

\[
\boxed{\quad Q_\mu H=\frac14\partial_\mu H+\frac14V_\mu.\quad}
\]

The extra primary is nonzero. For a fixed Euclidean component, the tensor-product radial norms are

\[
\|A_\mu\|^2=2,
\quad\|B_\mu\|^2=6,
\quad\langle A_\mu,B_\mu\rangle=0,
\quad\|V_\mu\|^2=24.
\]

Hence \(V_\mu\) is orthogonal to the descendant \(\partial_\mu H\), and its normalized coefficient in the charge action is \(\sqrt{3/2}\). This field is absent from the identical-scalar \(H\times H\) OPE because it has odd spin; it is required in \(T^\phi\times H\).

The charge Ward identity on four heavy insertions reads

\[
0=\sum_{i=1}^4\langle H_1\cdots (Q_\mu H)_i\cdots H_4\rangle
=\frac14\sum_{i=1}^4\partial_{x_i^\mu}\langle H_1H_2H_3H_4\rangle
+\frac14\sum_{i=1}^4\langle H_1\cdots V_\mu(x_i)\cdots H_4\rangle.
\]

The first sum vanishes by ordinary translation covariance. The Ward identity thus relates mixed correlators with \(V\); it supplies no new differential equation for the heavy self-correlator. A conserved spin-two field need not generate the entire geometric translation on every field. The locked assumptions do not identify an arbitrary conserved spin-two primary with a universal stress tensor.

For the higher even-spin currents of the \(\phi\) sector the same mechanism gives, with a fixed polarization \(e\),

\[
Q_sH=((e\cdot\partial)^{s-1}\phi)\chi.
\]

The right side lies at dimension \(s+3\) and decomposes into derivatives of several local primaries. It is not generally \((e\cdot\partial)^{s-1}H\). The spin-two example proves this issue without any classification theorem or high-spin formula.

## Consequence

* Deriving a finite local sphere-flux action is meaningful progress: it turns the crossing ray's conserved representations into compulsory identities in any proposed completion.
* The coefficients \(C_{HHJ_s}\) determine only selected projections of the action. The full \(J_s\times H\) OPE, the other charge images, and their mixed correlators remain essential unknown data.
* A proof excluding \(\lambda>1\) must control those extra fields or derive a stronger current algebra. The displayed bound \(\lambda\leq1\) applies to the explicit bilinear Gaussian class, not to every weak-CFT extension.
* Existing high-spin rigidity theorems cannot simply be imported. For example, [Alba–Diab, *Constraining conformal field theories with a higher spin symmetry in d>3 dimensions*](https://arxiv.org/abs/1510.02535) explicitly assumes a unitary CFT with a unique stress tensor. The locked proposition supplies neither a unique local stress tensor nor all-point reflection positivity. This source is cited only to identify the scope of its hypothesis, not as an input to the calculations above.
