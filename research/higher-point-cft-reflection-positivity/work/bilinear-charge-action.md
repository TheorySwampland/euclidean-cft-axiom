# Charge action on a dimension-two scalar

Status: a new unconditional specialization of the finite charge theorem in four dimensions. Every spin-two charge acts on a dimension-two scalar by a scalar derivative plus a conserved vector; its intrinsic rotation action vanishes. The remainder current's action is an explicit commutator between finite scalar matrices, and that commutator must be a derivation of the cubic scalar algebra. The selected free-bilinear self-four-point function does not yet force the remainder to vanish. A complete positive generalized-free dilution example also shows that a classification restricted to weighted ordinary-free bilinears would be too narrow. Recorded 2026-11-15; not independently reviewed.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), [input guide](../input/README.md), [finite flux theorem](current-charge.md), and [charge adjoint theorem](charge-algebra.md) fix the assumptions. The selected bilinear datum and its extracted symmetric biharmonic coefficient \(V\), with diagonal \(v=V(x,x)\), are those of [the bilinear route](bilinear-rigidity-route.md). No mixed four-point function is assumed free.

## Universal finite action

Let \(A\) be any real scalar primary of dimension two in \(d=4\), and let \(T\) be any real conserved spin-two primary. Use the charge notation of [the charge-algebra note](charge-algebra.md), with geometric conformal generators carrying no \(T\) subscript. Then

\[
K_{T,\mu}A=0,\qquad D_TA\in\mathcal S_2,
\tag{1}
\]

where \(\mathcal S_2\) is the finite-dimensional dimension-two scalar-primary space. These are the earlier scalar-lowering theorem. There is a further vanishing:

\[
\boxed{\qquad M_{T,\mu\nu}A=0.\qquad}
\tag{2}
\]

To prove it, put \(B_{\mu\nu}=M_{T,\mu\nu}A\). It is an antisymmetric two-tensor of dimension two. The covariance commutator \([K_\rho,M_{T,\mu\nu}]\) is a linear combination of \(K_{T,\mu}\), so (1) makes \(B\) primary. A positive four-dimensional two-form module at dimension two has the Maxwell null relation

\[
\sum_\nu P_\nu B_{\nu\mu}=0.
\tag{3}
\]

This is the level-one divergence relation at the two-form unitarity bound; it holds separately in the two chiral components and therefore for their sum. It can also be checked directly from the geometric \([K,P]\) commutator in the one-field form.

Now use

\[
K_\nu P_{T,\mu}A
=2\delta_{\mu\nu}D_TA-2B_{\nu\mu}.
\tag{4}
\]

Pair (4) with \(B_{\nu\mu}\) and sum its indices. The scalar term drops out by antisymmetry, and the remaining left side is

\[
\sum_{\nu,\mu}\langle B_{\nu\mu},K_\nu P_{T,\mu}A\rangle
=\sum_\mu\left\langle
\sum_\nu P_\nu B_{\nu\mu},P_{T,\mu}A
\right\rangle=0.
\]

Thus \(\sum_{\nu,\mu}\|B_{\nu\mu}\|^2=0\), proving (2) in the one-field null quotient and hence in all prescribed correlators by null decoupling.

Define

\[
S_T(A)=D_TA,\qquad
R_{T,\mu}(A)=P_{T,\mu}A-\frac12P_\mu S_T(A).
\tag{5}
\]

Equations (2)–(4) make \(K_\nu R_{T,\mu}(A)=0\). Its energy is three and it transforms as a vector. It is therefore a conserved-vector primary:

\[
\boxed{
P_{T,\mu}A=\frac12\partial_\mu S_T(A)+R_{T,\mu}(A),
\quad
S_T(A)\in\mathcal S_2,
\quad
R_T(A)\in\mathcal J_1,
\quad
\partial^\mu R_{T,\mu}(A)=0.
}
\tag{6}
\]

Here \(\mathcal J_1\) is the finite-dimensional space of dimension-three conserved-vector multiplets. In contrast with a scalar of dimension four, no nonconserved primary-vector remainder occurs in (6). The proof applies to an arbitrary current direction \(T\), without using the selected self-four-point data.

Consequently the intrinsic action at the origin is encoded by two finite maps

\[
S_T:\mathcal S_2\longrightarrow\mathcal S_2,
\qquad
R_T:\mathcal S_2\longrightarrow\mathcal J_1.
\tag{7}
\]

The first is Hermitian. The adjoint and norm identity specialize to

\[
\langle A,[K_{T,\mu},P_{T,\mu}]A\rangle
=\|S_T(A)\|^2+\|R_{T,\mu}(A)\|^2
\tag{8}
\]

for a fixed component. Polarization gives the positive mixed Gram matrix from the earlier note. Orthogonality of the scalar descendant and conserved-vector primary makes this an exact orthogonal decomposition.

For one fixed \(T\), its finite Hermitian matrix on \(\mathcal S_2\) can be diagonalized. In particular, the sequence

\[
J,\ S_T(J),\ S_T^2(J),\ldots
\tag{9}
\]

obeys a finite linear recurrence, and decomposes into finitely many scalar eigenfields with real eigenvalues. These are exact finite local-field relations. This is a finite matrix statement; it does not identify an OPE multiplication, prove a Jordan identity, make the eigenvalues nonnegative, or force the maps \(R_T\) on those eigenfields to vanish.

## Selected current in a weighted model

The free calculation identifies precisely the additional identity one would need. For a column of independent ordinary free scalars and real symmetric matrices \(A,M\), set

\[
\Phi_M=:\phi^{\mathsf T}M\phi:,
\qquad
j_{C,\mu}=:\phi^{\mathsf T}C\partial_\mu\phi:
\quad(C^{\mathsf T}=-C).
\tag{10}
\]

Normalize the spin-two charge labeled by \(A\) so that it acts on an elementary scalar by the corresponding partial conformal transformation. Finite Wick-polynomial differentiation gives

\[
S_A(\Phi_M)=2\Phi_{A\circ M},
\qquad
P_{A,\mu}\Phi_M
=\partial_\mu\Phi_{A\circ M}+j_{[M,A],\mu},
\qquad
A\circ M=\frac12(AM+MA).
\tag{11}
\]

Thus the remainder in (6) is exactly

\[
R_{A,\mu}(\Phi_M)=j_{[M,A],\mu}.
\tag{12}
\]

For the current direction selected by \(\Phi_M\times\Phi_M\), the matrix is proportional to \(M^2\). Consequently

\[
R_{T,\mu}(\Phi_M)=0,\qquad
S_T(\Phi_M)\ \text{is proportional to }\Phi_{M^3}.
\tag{13}
\]

The reason is \([M^2,M]=0\). In an abstract completion this would require a relation connecting the selected spin-two coefficient, the scalar action, and the current-valued remainder. Neither Hermiticity of (7) nor the norm identity (8) alone supplies that relation.

## Finite mixed commutator

There is an exact algebraic relation between the two maps in (7). Define the finite commutative scalar product \(m\) by its symmetric cubic form,

\[
\langle C,m(A,B)\rangle=C_{ABC},
\qquad L_A B=m(A,B),
\qquad A,B,C\in\mathcal S_2.
\tag{14}
\]

Each real \(L_A\) is Hermitian. It is not assumed to satisfy an associative or Jordan identity. Let \(q_r\) be the outward constant flux of a conserved-vector field \(r\). With \(\omega_3=|S^3|=2\pi^2\), the exact relation is

\[
\boxed{\qquad
q_{R_T(A)}\big|_{\mathcal S_2}
=\omega_3[S_T,L_A].
\qquad}
\tag{15}
\]

This equality concerns the action of the remainder current on the scalar space, rather than an identification of current fields from that action.

For a direct derivation, put \(\rho_{ij}=|x_i-x_j|^2\), \(v_{ij}=(x_i-x_j)/\rho_{ij}\), and \(F=(\rho_{12}\rho_{23}\rho_{31})^{-1}\). Define the conserved-vector three-point coefficient by

\[
\langle r_\mu(x_1)B(x_2)C(x_3)\rangle
=\kappa_r(B,C)F(v_{12}-v_{13})_\mu.
\]

The spin-two translation Ward identity on three dimension-two scalars, together with (6), gives

\[
\boxed{\quad
\kappa_{R_T(A)}(B,C)
=C_{A,B,S_T(C)}-C_{A,S_T(B),C}
=\langle C,[S_T,L_A]B\rangle.
\quad}
\tag{16}
\]

Indeed, if the three derivative-term cubic coefficients are
\(c_1=C_{S_T(A),B,C}\), \(c_2=C_{A,S_T(B),C}\), and \(c_3=C_{A,B,S_T(C)}\), then \(\tfrac12\partial_iF=-F\sum_{j\ne i}v_{ij}\). Writing the three current coefficients as \(\kappa_1,\kappa_2,\kappa_3\), with the other scalar arguments in increasing label order, the coefficients of \(v_{12},v_{13},v_{23}\) give

\[
\kappa_1-\kappa_2=c_1-c_2,\qquad
-\kappa_1-\kappa_3=c_1-c_3,\qquad
-\kappa_2+\kappa_3=c_2-c_3.
\]

These imply \(\kappa_1=c_3-c_2\). The coefficient comparisons can equivalently be made at the three separate pair collisions, so they do not assume three geometrically independent vectors at a fixed configuration. Integrating the displayed current three-point function around \(x_2\) gives
\(\langle C,q_rB\rangle=\omega_3\kappa_r(B,C)\), proving (15).

Every internal-current charge is a derivation of \(m\). This follows directly from its three-scalar Ward identity and skew-adjointness, or by finite exact-energy extraction of its OPE Ward identity. Consequently (15) gives the additional finite constraint

\[
\boxed{\qquad
[S_T,L_A]\,m(B,C)
=m([S_T,L_A]B,C)+m(B,[S_T,L_A]C).
\qquad}
\tag{17}
\]

In operator notation, \([[S_T,L_A],L_B]=L_{[S_T,L_A]B}\). Thus the commutators of the Hermitian charge matrices with scalar multiplication matrices must be skew derivations of the cubic algebra. This is a nontrivial mixed condition beyond positivity of each matrix separately.

For the selected current and scalar \(J\), vanishing of \(R_T(J)\) would imply \([S_T,L_J]=0\). The converse needs faithfulness of internal currents on \(\mathcal S_2\), which is not established: a nonzero current can act trivially on this particular scalar space. Also, the selected four-point function has not supplied the free-model identification \(S_T\propto L_v\). Even an established commutator \([S_T,L_J]=0\) would therefore not, by itself, be a proof of the Jordan identity \([L_{m(J,J)},L_J]=0\).

## Internal-current orthogonality

There is one exact relation involving the scalar diagonal \(v\). Every conserved spin-one charge \(q\) has energy grade zero, commutes with the geometric conformal action, and is skew-adjoint in the real convention. It therefore preserves \(\mathcal S_2\).

Let \(m(A,B)\in\mathcal S_2\) be the dimension-two scalar coefficient in the \(A\times B\) OPE. Its two-point pairing with \(C\in\mathcal S_2\) is the symmetric three-point coefficient \(C_{ABC}\). In particular,

\[
v=m(J,J).
\tag{18}
\]

The all-point charge Ward identity applied to three copies of \(J\) gives

\[
0=3C_{qJ,J,J}=3\langle v,qJ\rangle,
\qquad
\boxed{\quad\langle v,qJ\rangle=0.\quad}
\tag{19}
\]

Equivalently, the mixed scalar-scalar-current coefficient \(C_{vJj}\) vanishes for the current \(j\) defining \(q\). This statement uses the unique conserved-current three-point structure for two equal-dimension scalars. It is independent of the selected self-four-point function beyond its identification of \(v\).

Equation (19) eliminates the scalar diagonal coefficient of the local mixed function \(\langle V(x_1,x_2)J(x_3)j(x_4)\rangle\). The desired remainder is instead a spin-two coefficient of this unknown function:

\[
\langle j_\mu,R_{T,\nu}(J)\rangle
\ \text{is a fixed charge contraction of }\ C_{jTJ}.
\tag{20}
\]

The scalar and spin-two terms belong to different twist-two conformal modules. Each module's OPE block can separately satisfy the bilocal harmonic equations, so local symmetry and biharmonicity alone do not transport the diagonal zero in (19) to (20). Permutation and mixed crossing could impose further constraints, but the required relation has not been proved here.

Since \(R_T(J)\) lies entirely in the finite positive conserved-vector space, proving all the contractions in (20) zero would suffice to prove \(R_T(J)=0\). The remaining target is therefore a finite family of mixed three-point coefficients. The selected \(J^4\) determines \(T\) and its norm; it does not directly specify those coefficients or the mixed norm in (8).

## Generalized-free dilution

There is a complete positive family that any eventual classification must include. Let \(S\) be a normalized equal-weight ordinary-free square with color number \(N_0\), let \(\eta\) be an independent normalized generalized-free scalar of dimension two, and set

\[
J=\sqrt t\,S+\sqrt{1-t}\,\eta,\qquad 0<t\leq1.
\tag{21}
\]

Write the selected four-point function as the dimension-two generalized-free disconnected part plus the connected cycle sum with coefficient \(4/N_0\). Independence and vanishing one-point functions give

\[
G_{J^4}=G_{\mathrm{disc}}+
t^2\bigl(G_{S^4}-G_{\mathrm{disc}}\bigr).
\tag{22}
\]

It is exactly the prescribed bilinear self-four-point function at

\[
\boxed{\quad N_{\mathrm{eff}}=\frac{N_0}{t^2}.\quad}
\tag{23}
\]

The cubic and extracted diagonal are

\[
C_{JJJ}=t^{3/2}\frac{2\sqrt2}{\sqrt{N_0}},
\qquad
v=t\,\frac{2\sqrt2}{\sqrt{N_0}}\,S,
\qquad
\|v\|^2=\frac8{N_{\mathrm{eff}}}.
\tag{24}
\]

The selected spin-two direction lies in the ordinary-free sector, since a generalized-free scalar of dimension two has no spin-two dimension-four current in its self-OPE, and the mixed independent-sector terms begin at dimension four with spin zero. Hence its remainder \(R_T(J)\) vanishes. With the partial free stress charge normalized by \(D_{\mathrm{free}}S=2S\),

\[
D_{\mathrm{free}}J=2\sqrt t\,S,\qquad
S=\frac{D_{\mathrm{free}}J}{2\sqrt t},
\qquad
\eta=\frac{J-\frac12D_{\mathrm{free}}J}{\sqrt{1-t}}
\quad(0<t<1).
\tag{25}
\]

Thus the local algebra generated by \(J\) contains a nonzero charge-inert generalized-free dimension-two scalar, recoverable by finite charge combinations; it is not merely an unused ambient spectator. Its own fourth cumulant is zero. A nonzero finite weighted ordinary-free square has strictly positive fourth cumulant, proportional to \(\operatorname{tr}M^4\), so this component cannot be replaced by another finite weighted ordinary-free bilinear.

Taking \(N_0=1\) gives this completion for every \(N_{\mathrm{eff}}>1\). It does not change the existence range already supplied by weighted bilinears, but changes the possible generated algebra. A proposed classification must allow at least such charge-inert generalized-free components. Even a future proof of \(R_T(J)=0\) would not by itself remove them.

## Remaining algebra question

The unconditional conclusion is the finite action (6), the Hermitian scalar recurrence (9), the mixed commutator and derivation constraints (15)–(17), and the internal-current orthogonality (19). The selected-current statement \(R_T(J)=0\) remains open under the locked weak axioms. No counterexample to that statement has been constructed.

The next concrete target is a mixed identity that relates the contractions \(C_{jTJ}\) to the diagonal Ward identity (19), or otherwise forces their norm in (8) to vanish. A successful power-algebra theorem must retain the scalar and current spaces long enough to justify that identity, and must permit the generalized-free component in (21)–(25). No all-point reflection-positivity conclusion is asserted.
