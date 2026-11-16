# Four-dimensional spin-two self-charge closure

Status: a real conserved spin-two current in \(d=4\) has exact self-charge closure onto another conserved spin-two current. Define \(S=\tfrac14D_TT\). Then its entire intrinsic action on itself is the geometric conformal action on \(S\), and

\[
\boxed{\quad
[Q_T(X),Q_T(Y)]=Q_S([X,Y])
\quad}
\]

on the finite one-field domain. The bracket convention is the geometric conformal Lie-algebra convention, rather than an independently chosen sign for vector-field brackets. No improvement term remains in the local identity proved below. This is a self-label statement: mixed current labels can still produce additional sectors. Recorded 2026-11-15; not independently reviewed.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and [input guide](../input/README.md) fix the weak axioms. The proof uses the [finite flux and Ward theorem](current-charge.md), the [finite charge covariance and adjoint](charge-algebra.md), and the already established [lowering antisymmetry](spin-two-self-action.md). It uses positivity only on the original one-field conformal modules. Neither stress-tensor uniqueness nor full reflection positivity is added.

## Definition

Let \(T_{\mu\nu}\) be a real symmetric traceless primary current of dimension four. Write \(P_{T,\lambda},D_T,M_{T,\rho\sigma},K_{T,\lambda}\) for its finite conformal-Killing-vector charges. Unsubscripted \(P,D,M,K\) denote the geometric conformal action.

The preceding self-action theorem gives

\[
K_{T,\lambda}T=0,
\qquad
S:=\frac14D_TT\in\mathcal J_2.
\tag{1}
\]

Here \(\mathcal J_2\) is the finite conserved-spin-two primary space. Thus \(S\) has dimension four, is traceless and conserved, and satisfies \(K_\lambda S=0\). It can vanish or differ from \(T\).

The remaining claims at the radial origin are

\[
\boxed{
M_{T,\rho\sigma}T_{\mu\nu}
=M_{\rho\sigma}S_{\mu\nu},
\qquad
P_{T,\lambda}T_{\mu\nu}
=P_\lambda S_{\mu\nu}.
}
\tag{2}
\]

Together with (1), these identify every generator's local action.

## Rotation

Put

\[
B_{\rho\sigma;\mu\nu}
=M_{T,\rho\sigma}T_{\mu\nu}
-M_{\rho\sigma}S_{\mu\nu}.
\tag{3}
\]

This is antisymmetric in \(\rho,\sigma\), symmetric and traceless in \(\mu,\nu\), and has energy four. It is primary: the commutator of geometric \(K\) with \(M_T\) is a linear combination of \(K_T\), which annihilates \(T\); geometric \(M\) preserves primarity of \(S\).

Apply \(K_{T,\rho}\) to the conserved-vector descendant \(P^\mu T_{\mu\nu}=0\). The geometric covariance commutator gives

\[
0
=P^\mu K_{T,\rho}T_{\mu\nu}
+2D_TT_{\rho\nu}
-2M_{T,\rho\mu}T_{\mu\nu}.
\]

Using (1),

\[
M_{T,\rho\mu}T_{\mu\nu}=4S_{\rho\nu}.
\tag{4}
\]

The geometric spin-two action obeys \(M_{\rho\mu}S_{\mu\nu}=4S_{\rho\nu}\). Therefore

\[
B_{\rho\mu;\mu\nu}=0.
\tag{5}
\]

The four-dimensional rotation decomposition is explicit. In \(SU(2)\times SU(2)\) notation,

\[
\begin{aligned}
\bigl[(1,0)\oplus(0,1)\bigr]\otimes(1,1)
={}&(2,1)\oplus(1,2)\\
&\oplus2(1,1)\oplus(1,0)\oplus(0,1).
\end{aligned}
\tag{6}
\]

The representations \((2,1),(1,2)\) have conformal unitarity bound five and cannot occur as primaries at energy four. Contraction (5) removes the two-form representations and one spin-two copy. For example, a two-form \(F\) embeds through

\[
\begin{aligned}
\mathcal B(F)_{\rho\sigma;\mu\nu}
={}&\delta_{\rho\mu}F_{\sigma\nu}
+\delta_{\rho\nu}F_{\sigma\mu}
-\delta_{\sigma\mu}F_{\rho\nu}
-\delta_{\sigma\nu}F_{\rho\mu}
+\delta_{\mu\nu}F_{\rho\sigma},
\end{aligned}
\]

whose contraction is \(-3F_{\rho\nu}\). The ordinary spin-two embedding \(M_{\rho\sigma}U_{\mu\nu}\) has contraction \(4U_{\rho\nu}\).

The only remaining possibility is the other spin-two copy,

\[
B_{\rho\sigma;\mu\nu}
=(*M)_{\rho\sigma}U_{\mu\nu},
\qquad
(*M)_{\rho\sigma}
=\frac12\epsilon_{\rho\sigma}{}^{\alpha\beta}M_{\alpha\beta},
\tag{7}
\]

for a finite conserved-spin-two primary combination \(U\). Its contraction vanishes. Equation (7) is an orientation-odd intertwiner. The flux kernel defining \(M_T\) contains no epsilon tensor, so its coefficient can only come from the orientation-odd part of the three-point function \(\langle TTU\rangle\).

### Odd three-point structure

That part vanishes by a direct finite calculation. Put \(U\) at infinity and contract the two finite \(T\)'s with complex null polarizations \(a,b\), and \(U\) with a null polarization \(c\). Write \(T(x,a)=a^\mu a^\nu T_{\mu\nu}(x)\).

The correlator has scaling degree \(-4\) in \(x\) and polarization degrees \((2,2,2)\). Every orientation-odd rotational invariant contains

\[
E=\epsilon(x,a,b,c).
\]

After extracting \(E\), the remaining polarization degrees are \((1,1,1)\). There are four possible parity-even monomials, built from three factors of \(x\) or one factor of \(x\) and one polarization contraction. Interchanging the identical \(T\)'s acts by \((x,a,b)\mapsto(-x,b,a)\). The term with three \(x\)-contractions and the term proportional to \((a\cdot b)(c\cdot x)\) are odd under this interchange. The other two give one symmetric combination. Thus the sole candidate is a constant multiple of

\[
H(x,a,b,c)
=\frac{E\bigl[(a\cdot c)(b\cdot x)
-(b\cdot c)(a\cdot x)\bigr]}{(x^2)^3}.
\tag{8}
\]

This polynomial is harmonic in \(a\): contracting the epsilon tensor with the derivative of either linear factor produces a repeated argument. Hence the spin-two Thomas divergence reduces to \(2\partial_x\cdot\partial_a H\). Direct differentiation gives

\[
\boxed{
\partial_x\cdot D_aH
=\frac{2E\bigl[(b\cdot c)x^2
-6(b\cdot x)(c\cdot x)\bigr]}{(x^2)^4}.
}
\tag{9}
\]

It is not zero on the null-polarization locus. For example, take

\[
x=(1,0,0,0),\qquad
b=(1,i,0,0),\qquad
c=(1,0,i,0).
\]

The right side of (9) is \(10a_3\), which is nonzero for the null choice \(a=(1,0,0,i)\). Separated conservation of the first \(T\) therefore forces the coefficient of (8) to vanish.

Consequently every projection in (7) vanishes. The positive one-field form gives \(B=0\), proving the rotation identity in (2). This argument uses no parity symmetry of the theory.

## Translation

Define

\[
A_{\lambda;\mu\nu}
=P_{T,\lambda}T_{\mu\nu}-P_\lambda S_{\mu\nu}.
\tag{10}
\]

The two terms have energy five and are symmetric traceless in \(\mu,\nu\). The conformal commutator

\[
[K_\rho,P_{T,\lambda}]
=2\delta_{\rho\lambda}D_T-2M_{T,\rho\lambda}
\]

and the proved rotation identity give

\[
K_\rho A_{\lambda;\mu\nu}=0.
\tag{11}
\]

Thus \(A\) is primary. It also obeys

\[
P^\mu A_{\lambda;\mu\nu}=0:
\tag{12}
\]

the constant-vector charge \(P_T\) commutes with geometric translations, while both \(T\) and \(S\) are conserved.

Its possible rotation types are

\[
(\tfrac12,\tfrac12)\otimes(1,1)
=(\tfrac32,\tfrac32)
\oplus(\tfrac32,\tfrac12)
\oplus(\tfrac12,\tfrac32)
\oplus(\tfrac12,\tfrac12).
\tag{13}
\]

At dimension five the hook and vector representations are strictly above their unitarity bounds. Their level-one forms are positive definite, so a nontrivial divergence relation such as (12) is impossible in these components. Orthogonal conformal modules cannot cancel each other's divergence states. Only the symmetric traceless spin-three representation can remain; at dimension five its divergence is null. Thus \(A\) is a conserved spin-three primary combination.

Its pairing with any conserved spin-three primary is a constant-vector flux of the self-label three-point function \(\langle TTJ_3\rangle\). The exchange-symmetric parity-even part vanishes. More explicitly, for the four odd-spin coefficients \(\gamma_1,\ldots,\gamma_4\) in [Costa–Penedones–Poland–Rychkov, Appendix A](https://arxiv.org/html/1107.3554v3), setting \(d=4,l=3,\Delta=5\) gives the independent conservation coefficients

\[
\delta_1=-12\gamma_1,\quad
\delta_3=-12\gamma_2,\quad
\delta_2=\gamma_1+10\gamma_2-24\gamma_3,\quad
\delta_5=2\gamma_1-8\gamma_3+16\gamma_4.
\tag{14}
\]

Their vanishing sets all four coefficients to zero.

An orientation-odd contribution has zero flux to the spin-three representation. Such an intertwiner would need an epsilon tensor with four indices distributed among three symmetric index groups: the charge vector, the input rank-two tensor, and the tested rank-three tensor. Two epsilon indices must lie in one symmetric group, giving zero. Equivalently, the spin-three representation occurs once in (13), with the ordinary orientation-even symmetric-traceless embedding.

Every spin-three pairing of \(A\) therefore vanishes. Positivity gives \(A=0\), proving the translation identity in (2). The conclusions are finite local-field identities, so the established null-decoupling result makes them valid inside all prescribed separated correlators.

## Self bracket

Equations (1)–(2) give, at the origin, equality with the geometric action on \(S\) for every conformal generator. Geometric translation covariance transports these identities to arbitrary insertion points, including the polynomial position dependence of \(D,M,K\). Consequently

\[
\boxed{\qquad
Q_T(X)T(x)=G(X)S(x)
\qquad(X\in\mathfrak{so}(4,2)),
\qquad S=\frac14D_TT.
\qquad}
\tag{15}
\]

Here \(G(X)\) acts on a local field by the geometric conformal Ward differential operator.

To pass from (15) to a bracket on arbitrary finite one-field states, use the nested-flux representation. Put the \(X\)-sphere outside a \(Y\)-sphere and a finite source field. Deforming the outer sphere gives the charge on the source plus the charge on the inner current insertion. Subtracting the reversed nesting leaves the flux of \(Q_T(X)T\), contracted with the \(Y\) conformal Killing vector. The actions at each puncture are already finite local fields; compact angular integration uses the established source-local convergence theorem. This is the finite contour commutator construction in [the charge-algebra note](charge-algebra.md), and requires no repeated infinite OPE.

Replacing that current variation by (15) yields precisely the geometric transformation of the \(S\)-flux. The already established covariance of that flux is

\[
[G(X),Q_S(Y)]=Q_S([X,Y]).
\]

Therefore

\[
\boxed{\qquad
[Q_T(X),Q_T(Y)]=Q_{T^2}([X,Y]),
\qquad T^2:=\frac14D_TT.
\qquad}
\tag{16}
\]

This equality holds on the full finite one-field domain. The same local Ward derivation gives its action inside each prescribed separated correlator. There is no unfixed central term in this contour identity. All constituent finite fluxes annihilate the identity.

For example, in the conventions of the charge-adjoint note,

\[
[P_{T,\mu},P_{T,\nu}]=[K_{T,\mu},K_{T,\nu}]=0,
\]

\[
[D_T,P_{T,\mu}]=P_{T^2,\mu},
\qquad
[K_{T,\mu},P_{T,\nu}]
=2\delta_{\mu\nu}D_{T^2}-2M_{T^2,\mu\nu}.
\tag{17}
\]

## Scope

The self bracket is compatible with the free symmetric-matrix example: \(T=T_A\) has \(T^2=T_{A^2}\). It does not imply that all distinct current directions close in the conformal Lie-algebra slot. Polarization gives only

\[
\begin{aligned}
&[Q_a(X),Q_b(Y)]+[Q_b(X),Q_a(Y)]\\
&\hspace{2em}=2Q_{a\circ b}([X,Y]),
\qquad
a\circ b=\frac{D_aT_b+D_bT_a}{8}.
\end{aligned}
\tag{18}
\]

The antisymmetric-current-label part remains free to contain the additional sectors seen in that example. No associative algebra or finite sector decomposition follows from (18) alone.

If the stronger eigen-current condition \(T^2=\kappa T\) holds modulo zero-flux current directions with \(\kappa\ne0\), then \(Q_T/\kappa\) is a normalized conformal copy. The [partial conformal energy theorem](partial-conformal-energy.md) consequently applies and gives \(0\leq D_T/\kappa\leq D\) on the one-field domain. The subsequent [eigen-current theorem](spin-two-eigen-current.md) proves existence of an exact \(T^2=T\) whenever the charge map is nonzero, without a mixed closure assumption.

The local self-action proof above is specifically four-dimensional. The earlier lowering antisymmetry remains valid for all \(d\geq3\), but the rotation obstruction in higher dimensions has a genuine mixed-symmetry type and has not been eliminated here. Neither result establishes the general higher-point reflection-positivity proposition.
