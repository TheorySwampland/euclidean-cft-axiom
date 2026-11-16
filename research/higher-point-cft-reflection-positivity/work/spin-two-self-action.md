# Spin-two lowering antisymmetry and self-action

Status: the finite lowering actions of conserved spin-two currents are antisymmetric in their current labels under the locked weak axioms, in every integer dimension \(d\geq3\). In particular, \(K_{T,\lambda}T_{\mu\nu}=0\), and \(D_TT\) is another conserved spin-two primary, possibly zero or independent of \(T\). The argument uses finite three-point tensor kinematics, the established flux theorem, and positive one-field conformal modules. It does not assume a universal stress tensor or full reflection positivity. Recorded 2026-11-15; not independently reviewed.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), [input guide](../input/README.md), [finite flux theorem](current-charge.md), and [charge-adjoint convention](charge-algebra.md) govern the argument. The only external calculation used below is a finite conservation calculation for conformal three-point tensor structures; its low-spin specialization is displayed explicitly.

## Statement

Let \(T_a,T_b\) be real symmetric traceless primary currents of dimension \(d\) and spin two. Write \(K_{a,\lambda}\) for the finite sphere charge of \(T_a\) with conformal Killing vector

\[
\xi_{K_\lambda}^{\rho}(x)
=2x_\lambda x^\rho-|x|^2\delta_\lambda{}^\rho.
\]

Then, as finite local fields in the one-field null quotient and inside every separated prescribed correlator,

\[
\boxed{
K_{a,\lambda}T_{b,\mu\nu}
+K_{b,\lambda}T_{a,\mu\nu}=0.
}
\tag{1}
\]

Consequently

\[
\boxed{
K_{T,\lambda}T_{\mu\nu}=0,
\qquad
D_TT\in\mathcal J_2,
}
\tag{2}
\]

where \(\mathcal J_2\) is the finite-dimensional space of conserved spin-two primary multiplets. Neither \(D_TT\propto T\) nor closure of \(D_T\) on all of \(\mathcal J_2\) is asserted.

## Allowed lowering output

The energy selection rule gives \(K_{a,\lambda}T_{b,\mu\nu}\) energy \(d-1\). The geometric conformal commutator

\[
[K_\rho,K_{a,\lambda}]=0
\tag{3}
\]

makes every nonzero output a primary. Its rotation type occurs in the product of a vector with a symmetric traceless rank-two tensor.

For \(d\geq4\), this product contains the symmetric rank-three representation, the traceless hook representation, and the vector. Their positive conformal-module lower bounds are respectively \(d+1,d,d-1\). In four dimensions the hook splits into the two representations with spins \((3/2,1/2)\) and \((1/2,3/2)\); both still have lower bound four. In three dimensions the product has spins three, two, and one, whose lower bounds are four, three, and two. Thus in every case only the vector can occur at the selected energy.

The output is therefore entirely a finite combination of dimension-\(d-1\) vector primaries. These are conserved by their level-one null relation. In particular, it suffices to test (1) against all conserved-vector primary states \(j_\rho\): their finite positive two-point form detects every allowed output.

## Symmetric three-point coefficient

For any such \(j\), form

\[
\mathcal G_{ab}
=\langle T_a(x_1)T_b(x_2)j(x_3)\rangle
+\langle T_b(x_1)T_a(x_2)j(x_3)\rangle.
\tag{4}
\]

Bosonic permutation symmetry makes (4) invariant under exchanging the first two points together with their spin-two indices. Each spin-two divergence vanishes at separated points. These are precisely the kinematic conditions needed here; a stress-tensor Ward normalization plays no role.

Use the embedding blocks \(H_{ij},V_i,P_{ij}\) of [Costa–Penedones–Poland–Rychkov](https://arxiv.org/html/1107.3554v3), with cyclic \(V_i=V_{i,jk}\). Its exchange-symmetric parity-even spin-\((2,2,1)\) basis gives

\[
\mathcal G_{ab}^{\mathrm{even}}
=\frac{\gamma_1G_1+\gamma_2G_2}
{P_{12}^{d/2+2}P_{13}^{d/2}P_{23}^{d/2}},
\tag{5}
\]

\[
G_1=H_{13}V_2^2V_1-H_{23}V_1^2V_2,
\qquad
G_2=(H_{13}V_2-H_{23}V_1)H_{12}.
\tag{6}
\]

In the first-point divergence, the coefficients of \(V_1V_2^2V_3\) and \(H_{13}V_2^2\) are

\[
\delta_1=-\frac{d(d+2)}2\gamma_1,
\qquad
\delta_2=\frac{d+2}2\gamma_1
+\frac{d^2-4}2\gamma_2.
\tag{7}
\]

This substitutes \(l=1,\Delta_j=d-1\) into that paper's (A.18)–(A.19); nonpolynomial terms are absent at spin one. Conservation therefore gives

\[
\gamma_1=\gamma_2=0
\qquad(d\geq3).
\tag{8}
\]

The divergence basis consists of five monomials,

\[
V_1V_2^2V_3,\quad H_{13}V_2^2,\quad
H_{23}V_1V_2,\quad H_{12}V_2V_3,\quad H_{12}H_{23}.
\]

They remain independent in \(d=3\): equations (4.43) and (4.48)–(4.49) give five parity-even structures at spins \((1,2,1)\). The three-dimensional Gram relation requires degree two in every polarization. Thus (8) includes \(d=3\).

## Parity-odd flux

The vanishing in (8) is not a claim that (4) vanishes as a full three-point function. In four dimensions an exchange-symmetric parity-odd \(TTj\) structure is allowed; for example it is displayed explicitly in [Córdova–Maldacena–Turiaci, Appendix E](https://arxiv.org/html/1710.03199v1#A5). No parity symmetry of the theory is assumed.

Instead, every parity-odd contribution is killed by the particular finite flux under consideration. Put the tested current state at infinity. Its matrix element is

\[
\begin{aligned}
\mathcal I_{a b;\lambda\mu\nu\rho}
&:=\langle j_\rho,K_{a,\lambda}T_{b,\mu\nu}\rangle\\
&=\int_{|x|=1}dS^{\alpha}
\bigl(2x_\lambda x^{\beta}-\delta_\lambda{}^{\beta}\bigr)
\langle j_\rho(\infty)T_{a,\alpha\beta}(x)T_{b,\mu\nu}(0)\rangle.
\end{aligned}
\tag{9}
\]

The established flux theorem justifies this equality. Angular integration leaves a constant rotation-invariant tensor with four free indices, symmetric and traceless in \(\mu,\nu\). The integration measure and the displayed conformal Killing vector use no orientation tensor. A parity-odd input must therefore yield an invariant rank-four tensor constructed with one epsilon tensor and metrics.

Such a tensor vanishes. For \(d=4\), its only possible form is proportional to \(\epsilon_{\lambda\mu\nu\rho}\), killed by symmetry in \(\mu,\nu\). For \(d=3\), one epsilon tensor and any number of metrics cannot have four free indices after pair contractions. For \(d>4\), contracting an epsilon tensor down to four indices with metrics either is impossible or contracts two of its antisymmetric indices and gives zero. Products of two epsilon tensors belong to the parity-even sector already treated.

This is a statement about the angular integral itself. It does not assume that an orientation-reversing map is a symmetry of the CFT, and it is unaffected by the nonzero separated parity-odd anomaly structure in four dimensions. No coincident contact-term distribution is used.

Applying (8) and this angular argument to (4) gives

\[
\langle j_\rho,
K_{a,\lambda}T_{b,\mu\nu}
+K_{b,\lambda}T_{a,\mu\nu}\rangle=0
\tag{10}
\]

for every allowed \(j\). The positive one-field form and the output classification prove (1). Local-null decoupling promotes it to all prescribed separated correlators.

## Primary self-action

At the origin the geometric covariance identity is

\[
[K_\lambda,D_a]=K_{a,\lambda}.
\tag{11}
\]

Since \(K_\lambda T_b=0\), equations (1) and (11) imply

\[
K_\lambda(D_aT_b+D_bT_a)=0.
\tag{12}
\]

The field in parentheses has dimension \(d\) and spin two. It is therefore a conserved primary, or zero. In particular \(D_TT\) is primary and conserved. A convenient commutative bilinear operation on the finite current space is consequently

\[
T_a\circ T_b:=\frac{D_aT_b+D_bT_a}{2d}
\in\mathcal J_2.
\tag{13}
\]

This only establishes closure of the symmetrized operation. The unsymmetrized \(D_aT_b\) can contain a derivative of a conserved vector; the explicit free matrix example in [the charge-algebra note](charge-algebra.md) does so. Its induced product is already nonassociative. Equation (13) therefore supplies no associative algebra, no universal translation action, and no automatic identification of \(D_TT\) with a multiple of \(T\).

The result removes the previously open vector obstruction to a single current's primary self-action. Further iteration requires control of mixed current directions created by that self-action. The selected-scalar remainder question in [the dimension-two charge note](bilinear-charge-action.md) is also distinct: (1) does not assert that \(R_T(J)\) vanishes.
