# Counterexample with both fusion orders and spectral synthesis

Status: complete abstract construction from this exploration, 2026-11-15; not independently reviewed. This refutes the strengthened abstract implication formulated below. It is not an admissible CFT counterexample: no conformal representation, common three-point tensor, four-point crossing system, or complete correlator hierarchy is supplied.

The construction was developed jointly with the root research agent. It strengthens [the radial semigroup counterexample](semigroup-seed.md), whose ground-state coordinate synthesis fails, and [the fixed-source construction](fusion-order-fixed-source.md), which does not itself have an open source-parameter family.

The subsequent [operator-extension construction](pair-operator-extension.md) preserves this complete open family while realizing the reduced vectors with one real symmetric field and one selfadjoint extension containing every radial Hilbert source. The remaining defect is exactly a Green form with the damped output probe. Thus common Hermiticity and source-domain selfadjointness do not repair this abstract implication either; the actual conformal and crossing requirements are still absent.

## Statement

There exist a real Hilbert space, subsequently complexified,

\[
H=\ell^2(\mathcal A),\qquad De_A=E_Ae_A,
\]

with positive, simple, locally finite spectrum, a strictly increasing locally finite positive source spectrum \((\lambda_i)\), and finite-support vectors \(v_i\in H\), satisfying all the following properties for every \(0<r,s<1\) and \(\tau>0\).

* Coordinate synthesis

    \[
    c_A(r)=\sum_i r^{\lambda_i}v_{iA}
    \tag{1}
    \]

    is finite for every \(A\). In fact \(c(r)\in H\), locally analytically in \(r\).
* Both reduced fusion orders agree:

    \[
    h_i(r;\tau)
    =\sum_j r^{\lambda_j}\langle v_i,e^{-\tau D}v_j\rangle
    =\sum_A\overline{v_{iA}}e^{-\tau E_A}c_A(r).
    \tag{2}
    \]

    Both sums are finite for each \(i\).
* The outer source sum

    \[
    K(s,r;\tau)=\sum_i s^{\lambda_i}h_i(r;\tau)
    \tag{3}
    \]

    is absolutely and locally uniformly convergent, is jointly real analytic, and equals its reverse Hermitian iterated sum.
* Nevertheless,

    \[
    K(e^{-1},e^{-1};1)<0.
    \tag{4}
    \]

Thus these hypotheses do not force positivity, even when the synthesized vector already belongs to \(H\) without any spectral damping. The missing assertion is identification of (3) with the Hilbert-space pairing of the synthesized vectors.

## Approximation input

Write \(\mathbb H=\{z:\operatorname{Re}z>0\}\), and use the compact exhaustion

\[
C_n=\{z:\operatorname{Re}z\geq \sigma_n,\ |z|\leq n+1\},
\qquad \sigma_n=\frac1{n+1}.
\]

Every \(C_n\) contains \(1\), and every compact subset of \(\mathbb H\) lies in some \(C_n\).

We use the relative high-exponent approximation lemma proved in [the general seed note](general-seed.md). Given a real exponential polynomial \(P\), a compact \(C\subset\mathbb H\), a lower bound on the new exponents, and a fixed coefficient-norm parameter \(a>0\), a new real polynomial \(Q\), supported above that lower bound, can be chosen so that

\[
E=\sup_C|P-Q|\longrightarrow0,
\qquad
E B_Q(a)\longrightarrow0,
\qquad
B_Q(a)=\sum_\nu|q_\nu|e^{-a\nu}.
\tag{5}
\]

In particular, if \(M\) and \(B_P(a)\) are fixed, then \(E M(1+B_P(a)+B_Q(a))\) can be made arbitrarily small. The source and output spectra constructed below are independent; each successive finite block is placed at least one unit above its predecessor.

## Inductive construction

Use logarithmic source coordinates \(r=e^{-w}\), \(s=e^{-z}\). Fix

\[
\eta=\frac{e^{-2}}{100},\qquad p_1(z)=e^{-z}.
\]

The source polynomial \(p_n\), its finite source block \(I_n\), and its norm

\[
p_n(z)=\sum_{i\in I_n}\alpha_i e^{-\lambda_i z},
\qquad B_n=B_{p_n}(\sigma_n)
\tag{6}
\]

are known at the start of stage \(n\).

First choose a real output polynomial \(t_n\), with finite output block \(J_n\):

\[
t_n(\tau)=\sum_{A\in J_n}\beta_Ae^{-E_A\tau}.
\tag{7}
\]

Set \(t_1(\tau)=-e^{-2\tau}\). For \(n\geq2\), use (5) to approximate the already chosen \(t_{n-1}\) on \(C_n\), with all new output energies above the preceding block, and require

\[
\sup_{C_n}|t_n-t_{n-1}|
\leq\frac{\eta2^{-n}}{(1+B_n)^2}.
\tag{8}
\]

The output support is finite; omit zero coefficients. Choose a vector \(b_n\), supported on \(J_n\), with every coordinate nonzero, so small that

\[
(1+B_n)\|b_n\|\leq\eta2^{-n}.
\tag{9}
\]

Set \(a_{nA}=\beta_A/b_{nA}\). Then \(a_n\) also has finite support and

\[
\langle a_n,e^{-\tau D}b_n\rangle=t_n(\tau).
\]

There is no restriction on how large \(a_n\) becomes. Define the now fixed number

\[
M_n=1+\|a_n\|+\|a_n\|^2+\|a_n\|\|b_n\|.
\tag{10}
\]

Finally choose \(p_{n+1}\), supported on a new source block, approximating \(p_n\) on \(C_n\). With

\[
\delta_n=p_n-p_{n+1},\qquad E_n=\sup_{C_n}|\delta_n|,
\]

require

\[
E_n M_n\bigl(1+B_n+B_{p_{n+1}}(\sigma_n)\bigr)
\leq\eta2^{-n}.
\tag{11}
\]

This is possible by (5). All quantities other than the new polynomial and its coefficient norm are fixed before that application. No bound on its future-stage norm \(B_{n+1}=B_{p_{n+1}}(\sigma_{n+1})\) is required at this step.

The source polynomials converge locally uniformly to a holomorphic function \(g\), and the output polynomials converge locally uniformly to a holomorphic function \(t\). They are real on the positive axis. At the chosen point,

\[
g(1)\geq e^{-1}-\eta\geq\frac{e^{-1}}2,
\qquad
t(1)\leq-e^{-2}+\frac\eta2\leq-\frac{e^{-2}}2.
\tag{12}
\]

The first inequality uses \(E_n\leq\eta2^{-n}\); the second uses (8) summed from \(n=2\).

## Source vector and spectral synthesis

The output Hilbert space is the orthogonal sum of the finite coordinate blocks \(J_n\). Define

\[
u_1=a_1+b_1,
\qquad
u_n=(a_n+b_n)-a_{n-1}\quad(n\geq2),
\tag{13}
\]

where the two terms in the second expression lie in distinct output blocks. For \(i\in I_n\), set

\[
v_i=\alpha_i u_n.
\tag{14}
\]

Every vector has finite support. Each output coordinate occurs only in the two adjacent finite source blocks. In output block \(J_n\), the source synthesis is therefore the finite identity

\[
c_n(z)=p_n(z)(a_n+b_n)-p_{n+1}(z)a_n
=\delta_n(z)a_n+p_n(z)b_n.
\tag{15}
\]

For \(z\in C_n\), (9) and (11) imply

\[
\|c_n(z)\|\leq E_n\|a_n\|+B_n\|b_n\|
\leq2\eta2^{-n}.
\tag{16}
\]

On each fixed compact subset of \(\mathbb H\), (16) applies to all sufficiently large \(n\). Hence \(c(z)=\bigoplus_nc_n(z)\) is an \(H\)-valued holomorphic function. In particular,

\[
\|c(1)\|^2\leq4\eta^2\sum_{n\geq1}4^{-n}
=\frac43\eta^2.
\tag{17}
\]

A fixed \(v_i\) overlaps only its own source block and its two neighbors. Thus the inner source Gram sum in (2) is finite. Its equality with the finite spectral pairing follows by direct finite summation, proving both prescribed fusion orders without any interchange of infinite sums.

## Absolute outer convergence

Use bilinear pairings for the holomorphic extension; on real parameters all vectors are real and these coincide with the Hermitian pairings. Write

\[
Q_n(\tau)=\langle a_n,e^{-\tau D}a_n\rangle,
\qquad d_n(\tau)=\langle b_n,e^{-\tau D}b_n\rangle,
\qquad F_n=Q_n+t_n.
\]

For \(\operatorname{Re}\tau>0\),

\[
|F_n(\tau)|\leq\|a_n\|^2+\|a_n\|\|b_n\|\leq M_n,
\qquad |d_n(\tau)|\leq\|b_n\|^2.
\tag{18}
\]

Let \(H_n(w;\tau)=\langle u_n,e^{-\tau D}c(w)\rangle\). Direct substitution of (13) and (15) gives, for \(n\geq2\),

\[
H_n
=p_n(w)(t_n-t_{n-1})
+p_n(w)d_n
+\delta_n(w)F_n
-\delta_{n-1}(w)F_{n-1}.
\tag{19}
\]

The first row is finite and causes no convergence issue. The absolute source contribution from block \(I_n\) is exactly

\[
B_{p_n}(\operatorname{Re}z)|H_n(w;\tau)|.
\tag{20}
\]

Fix compact subsets of the three open half-planes. For all sufficiently large \(n\), their source coordinates lie in \(C_n\), and (8) bounds the contribution of the first term of (19) by \(\eta2^{-n}\), because both source polynomial factors are bounded by \(B_n\). Equation (9) bounds the second contribution by \(\eta^24^{-n}\).

For the last two terms, collect the two appearances of each \(\delta_nF_n\), in rows \(n\) and \(n+1\). Their sum is at most

\[
E_nM_n\bigl(B_{p_n}(\sigma_n)+B_{p_{n+1}}(\sigma_n)\bigr)
\leq\eta2^{-n}
\tag{21}
\]

by (11). For a fixed source compact this bound is applicable for all sufficiently large \(n\), since its minimum real part exceeds \(\sigma_n\). This distinction is why the same parameter \(\sigma_n\), rather than the future parameter \(\sigma_{n+1}\), occurs in (11).

These geometric majorants prove absolute, locally uniform convergence of the outer source series on \(\mathbb H_z\times\mathbb H_w\times\mathbb H_\tau\).

## Kernel evaluation

Sum the source series through complete block \(I_N\). Finite regrouping over the output blocks gives

\[
\begin{aligned}
K_N(z,w;\tau)
={}&\sum_{n<N}\langle c_n(z),e^{-\tau D}c_n(w)\rangle\\
&+p_N(z)\langle a_N+b_N,e^{-\tau D}c_N(w)\rangle.
\end{aligned}
\tag{22}
\]

Subtract the partial Hilbert pairing through block \(N\). By (15), the remaining boundary is

\[
p_{N+1}(z)\langle a_N,e^{-\tau D}c_N(w)\rangle
=p_{N+1}(z)\bigl(\delta_N(w)Q_N(\tau)+p_N(w)t_N(\tau)\bigr).
\tag{23}
\]

The first term tends to zero locally uniformly by (11), since \(|p_{N+1}(z)|\leq B_{p_{N+1}}(\sigma_N)\) eventually on each compact. The second converges to \(g(z)g(w)t(\tau)\). The Hilbert pairing converges by (16). Therefore

\[
\boxed{
K(z,w;\tau)
=\langle c(z),e^{-\tau D}c(w)\rangle
+g(z)g(w)t(\tau).
}
\tag{24}
\]

The formula is holomorphic and symmetric in \(z,w\). Since the reversed source expansion has the same absolute convergence estimates, this symmetry proves the required equality of the two iterated source orders. Returning to real \(r=e^{-w},s=e^{-z}\) gives joint real analyticity and Hermiticity in the original variables.

At \(z=w=\tau=1\), contractivity of the positive semigroup, (12), and (17) give

\[
K(1,1;1)
\leq\frac43\eta^2-\frac{e^{-4}}8
=e^{-4}\left(\frac{4}{30000}-\frac18\right)<0.
\tag{25}
\]

This proves the assertion. The notation in (25) uses logarithmic source variables, so its original source point is \((s,r,\tau)=(e^{-1},e^{-1},1)\).

## Interpretation and boundary

Every individual source-to-spectrum calculation is finite. The only infinite operations are the synthesized source family and the final outer source sum. Their mismatch is the boundary term in (23), which survives even though \(c(z)\) belongs to the Hilbert space and even though every finite spectral-coordinate projection is correct.

The source partial sum through block \(N\) has a large final output block \(p_N(a_N+b_N)\), while the synthesized vector has the much smaller block \(\delta_Na_N+p_Nb_N\). Scalar pairing with the synthesized vector detects a nonzero finite boundary limit. Coordinatewise convergence, Hilbert membership of the coordinate limit, and the stated absolute scalar pairings therefore do not supply weak convergence of the source partial sums.

This norm failure is quantitative. Equation (12), applied before the limit with the same geometric error estimate, gives \(|t_N(1)|\geq e^{-2}/2\). Hence \(\|a_N\|\|b_N\|\geq e^{-2}/2\), while (9) forces \(\|b_N\|\leq\eta2^{-N}\). Thus \(\|a_N\|\geq e^{-2}2^{N-1}/\eta\). Since \(p_N(1)\to g(1)>0\), the norms of the source partial sums diverge, even though all their fixed-coordinate limits form the small Hilbert vector \(c(1)\).

This is a counterexample only to the strengthened abstract fusion-order lemma. Whether these finite-band coefficients can arise from actual conformal primary-descendant intertwiners and a crossing-consistent all-point hierarchy remains unanswered. In particular, the construction makes no claim about the relation between source exponents and actual field dimensions, and it supplies no conformal transformation law for the independent output blocks.
