# Fixed low-point data and a large mixed coefficient

Status: an exact family of positive, crossing-compatible complete systems excludes a universal mixed transition estimate depending only on the fixed field's correlators through four points and the external dimensions. A separate ordered one-dimensional crossing family shows that genuine conformal descendants and a fixed positive gap can coexist with arbitrary identity-asymptotic onset. Neither construction excludes a theory-dependent exponential shell estimate or supplies a counterexample to the [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md). Recorded 2026-11-15.

The construction uses extra finite dimension-zero sectors. These satisfy the explicit positive two-point-form conditions; the qualification concerning uniqueness of the dimension-zero identity is discussed in [the CFT consistency note](cft-specific-route.md). This is not a unique-vacuum construction. It isolates one limitation of a mixed-channel Cauchy–Schwarz argument, but leaves the normalized single-vacuum problem open.

## Base system

Fix any integer \(d\geq3\), and write \(a=(d-2)/2\). In the ordinary free scalar CFT, normalize

\[
\langle\phi(x)\phi(y)\rangle=|x-y|^{-2a},\qquad
\psi_0=\frac{{:}\phi^2{:}}{\sqrt2},\qquad
H_0=\frac{{:}\phi^n{:}}{\sqrt{n!}},\quad n\geq1.
\]

These scalar primaries have dimensions

\[
\delta=2a=d-2,\qquad h=na.
\]

Their two-point functions have unit normalization. A Wick contraction gives

\[
f_{H_0\psi_0H_0}=\sqrt2\,n.
\tag{1}
\]

Indeed, one of the two fields in \(\psi_0\) contracts with each \(H_0\), and the remaining \(n-1\) fields contract between the two \(H_0\)'s. The number of contractions is \(2n^2(n-1)!=2n\,n!\), which gives (1) after division by \(\sqrt2\,n!\).

The complete free-field system, including its normal products and descendants, supplies all conformal relations, crossing equations, positive norms, and convergent single-pair OPEs. The following operation is only a finite direct sum, so these properties persist term by term.

## Moment choice

Fix \(M>1\). For an arbitrary \(L>\sqrt M\), define

\[
p=\frac{M-1}{(L^2-1)^2+M-1},\qquad
x=1-\frac{M-1}{L^2-1}>0.
\tag{2}
\]

Then

\[
pL^2+(1-p)x=1,\qquad
pL^4+(1-p)x^2=M.
\tag{3}
\]

Take four copies of the base CFT with positive vacuum weights

\[
(w_1,w_2,w_3,w_4)
=\left(\frac p2,\frac p2,\frac{1-p}2,\frac{1-p}2\right).
\]

The field algebra is the direct sum with componentwise products, derivatives, and adjoint. For tuples \(A^{(j)}=(A^{(j)}_1,\ldots,A^{(j)}_4)\), set

\[
\left\langle\prod_j A^{(j)}\right\rangle_L
=\sum_{s=1}^4w_s\left\langle\prod_j A^{(j)}_s\right\rangle_0.
\tag{4}
\]

The primary spectrum is the free spectrum with finite multiplicities multiplied by four. In the dimension-zero space choose a basis consisting of the unit \((1,1,1,1)\) and three weighted-orthogonal zero-mean combinations of the sector idempotents. In this basis only the unit has nonzero one-point function, as required by the source's convention. Every primary and every descendant representation retains its ordinary free-field positivity.

Define the normalized scalar field

\[
\psi_L=(L\psi_0,-L\psi_0,\sqrt x\,\psi_0,-\sqrt x\,\psi_0).
\tag{5}
\]

The symmetry between the signs sets its odd correlators to zero. Equations (3) give the following **exact functions**, independent of \(L\), at every separated configuration:

\[
G^{(2)}_{\psi_L}=G^{(2)}_{\psi_0},\qquad
G^{(3)}_{\psi_L}=0,\qquad
G^{(4)}_{\psi_L}=M\,G^{(4)}_{\psi_0}.
\tag{6}
\]

All of their descendant derivatives are likewise independent of \(L\). Thus even fixing the complete self-correlators through four points does not eliminate the parameter below.

## Mixed coefficient

Place a normalized copy of \(H_0\) in the first sector:

\[
H_L=\sqrt{\frac2p}\,(H_0,0,0,0).
\tag{7}
\]

It has dimension \(h\), unit two-point normalization, and

\[
f_{H_L\psi_LH_L}
=L f_{H_0\psi_0H_0}
=\sqrt2\,nL.
\tag{8}
\]

The mixed four-point function satisfies, including all channels and descendants,

\[
\langle H_L^\dagger\psi_L\psi_LH_L\rangle_L
=L^2\langle H_0^\dagger\psi_0\psi_0H_0\rangle_0.
\tag{9}
\]

At fixed \(a_*>0\), the incoming energy shell containing \(h\) therefore obeys the lower bound

\[
\left\|e^{-a_*D}\psi_L(e)P_{[m,m+1)}\right\|
\geq e^{-a_*h}\sqrt2\,nL,
\qquad m=\lfloor h\rfloor.
\tag{10}
\]

This follows already by taking the matrix element between the normalized incoming and outgoing state \(H_L\). The dimension \(h\), the field dimension \(\delta\), the dimension-zero multiplicity, and every self-correlator in (6) stay fixed while the right-hand side diverges. Consequently no finite upper bound on this shell norm can be a function only of those data. A proposed mixed crossing estimate must retain some additional theory-dependent information.

## Central action and the limitation

The leading dimension-zero coefficient in the \(\psi_L\psi_L\) OPE is

\[
a_{\psi_L}=(L^2,L^2,x,x).
\tag{11}
\]

Its vacuum moments are fixed:

\[
\langle a_{\psi_L}\rangle_L=1,\qquad
\langle a_{\psi_L}^2\rangle_L=M.
\]

Its operator norm is \(L^2\), and its action on \(H_L\) is multiplication by \(L^2\). Thus the matrix \(Q\) in [the fixed-input transition estimate](conformal-bound.md) is already large on this input. The growing mixed coefficient is consistent with that estimate at its leading order; this family says nothing about the unknown onset after normalizing \(Q\).

Similarly, the crossed Cauchy–Schwarz estimate can place the uncontrolled dependence in the heavy self-correlator:

\[
G^{(4)}_{H_L}=\frac2pG^{(4)}_{H_0},\qquad
p^{-1}\asymp L^4.
\tag{12}
\]

Its square root has exactly the \(L^2\) size needed to allow (9). Full crossing therefore does not repair a Cauchy–Schwarz argument which drops this heavy dependence.

Every fixed member of the family is a finite sum of ordinary free theories and has good field bounds. The requested constants \(C_{a_*}\) and \(\kappa\) may depend on the member, and hence on \(L\). Equations (8)–(10) do not contradict such constants. An infinite direct sum with \(L\to\infty\) would have infinitely many dimension-zero primaries, violating the locally finite spectrum assumption; it cannot turn this construction into a single admissible counterexample.

The construction also does not address the condition \(a_\psi=1\), or a bound allowed to depend on \(\|a_\psi\|\). In that case the rare-sector amplitude used here is bounded. The substantive remaining question is whether mixed crossing controls the growing-input estimate inside each fixed central sector once this finite central action is taken into account.

## Ordered one-dimensional crossing

Here is a different example, which has a normalized identity coefficient and actual positive \(SL(2,\mathbb R)\) blocks. Its scope is precisely the standard ordered identical-scalar four-point crossing equation in one dimension. It does not supply a complete one-dimensional correlator hierarchy, a mixed-field crossing system, or a lift to the \(d\geq3\) fixed proposition.

Fix an external dimension \(h>0\). Write

\[
k_{2q}(z)=z^q\,{}_2F_1(q,q;2q;z),\qquad 0<z<1,
\]

for the positive-energy global conformal block. Define

\[
R_h(z)=\left(\frac z{1-z}\right)^h.
\tag{13}
\]

It solves the homogeneous ordered crossing equation

\[
R_h(z)=\left(\frac z{1-z}\right)^{2h}R_h(1-z).
\tag{14}
\]

More strongly, it has the exact conformal-block expansion

\[
\boxed{\quad
R_h(z)=\sum_{n=0}^\infty
\frac{(h)_n^2}{n!(2h+n-1)_n}\,
k_{2(h+n)}(z).
\quad}
\tag{15}
\]

The \(n=0\) denominator is the empty Pochhammer product, equal to one. Every coefficient in (15) is strictly positive for \(h>0\), and the exchanged dimensions \(h+n\) form a locally finite positive spectrum. Thus (15) incorporates the full global descendant relations, not just positive scaling monomials.

The normalized generalized free boson solution is

\[
G_{\mathrm B,h}(z)=1+z^{2h}+\left(\frac z{1-z}\right)^{2h}.
\]

It has the explicit positive block expansion

\[
G_{\mathrm B,h}(z)
=1+2\sum_{j=0}^{\infty}
\frac{(2h)_{2j}^2}{(2j)!(4h+2j-1)_{2j}}\,
k_{2(2h+2j)}(z).
\]

One can obtain this from (15) with parameter \(2h\): Pfaff's hypergeometric transformation gives the expansion of \(z^{2h}\) with the same coefficients multiplied by \((-1)^n\), so the sum retains exactly even \(n\). Therefore

\[
G_{h,\lambda}(z)=G_{\mathrm B,h}(z)+\lambda R_h(z),\qquad\lambda\geq0,
\tag{16}
\]

has a unit identity coefficient, positive block coefficients, and exact ordered crossing for every \(\lambda\). The coefficient of the lowest new block \(k_{2h}\) is exactly \(\lambda\), because the generalized free part starts at exchanged dimension \(2h\).

The leading identity singularity is unchanged:

\[
\lim_{\varepsilon\downarrow0}
\varepsilon^{2h}G_{h,\lambda}(1-\varepsilon)=1.
\]

Yet the correction contains

\[
\varepsilon^{2h}\lambda R_h(1-\varepsilon)
=\lambda(1-\varepsilon)^h\varepsilon^h.
\tag{17}
\]

Thus there is no uniform small-separation onset as \(\lambda\to\infty\), despite the fixed positive gap \(h\), fixed external dimension, and exact \(SL(2)\) descendants. At a prescribed error size, the onset from this term is of order \(\lambda^{-1/h}\). This is a crossing-compatible subproblem obstruction to inferring uniform onset from a gap and descendant positivity alone. It does not decide whether the additional \(d\geq3\) mixed crossing equations provide the missing control.

## Block identity derivation

Expanding the right-hand side of (15), its coefficient at \(z^{h+m}\) is

\[
(h)_m^2\sum_{n=0}^m
\frac{1}{n!(m-n)!(2h+n-1)_n(2h+2n)_{m-n}}.
\]

It suffices to prove the finite identity

\[
S_m(h):=
\sum_{n=0}^m\binom mn
\frac{1}{(2h+n-1)_n(2h+2n)_{m-n}}
=\frac1{(h)_m}.
\tag{18}
\]

The case \(m=0\) is immediate. For \(m\geq1\), initially take \(h>1/2\). The beta integral gives

\[
\frac{1}{(2h+n-1)_n(2h+2n)_{m-n}}
=\frac{2h+2n-1}{m!}
\int_0^1t^{2h+n-2}(1-t)^m\,dt.
\]

Summing the finite binomial series yields

\[
S_m(h)=\frac1{m!}\int_0^1
t^{2h-2}(1-t)^m
\bigl[(2h-1)(1+t)^m+2mt(1+t)^{m-1}\bigr]dt.
\]

The integrand is

\[
\frac d{dt}\bigl[t^{2h-1}(1-t^2)^m\bigr]
+2m t^{2h-1}(1-t^2)^{m-1}.
\]

The derivative has zero boundary contribution. Substituting \(u=t^2\) in the remaining term gives

\[
S_m(h)=\frac m{m!}B(h,m)=\frac1{(h)_m}.
\]

Both sides of (18) are rational functions of \(h\) without poles on \(h>0\), so the identity extends to that entire interval. It identifies the coefficient above as \((h)_m/m!\), which is the binomial coefficient of \(R_h(z)=z^h(1-z)^{-h}\).

All terms in the double Taylor sum are positive for real \(0<z<1\). Tonelli's theorem and the finite binomial sum then prove convergence and equality in (15). Absolute convergence for complex \(|z|<1\), after choosing the branch of \(z^h\), follows by majorization with the corresponding positive series at \(|z|\).
