# Fixed-source fusion-order counterexample

Status: complete abstract construction from this exploration, 2026-11-15; not independently reviewed. This proves that the strengthened fusion-order conditions at **one fixed source parameter**, even at every positive semigroup time, do not force positivity. The construction here is a preliminary result; [the full fusion-order note](fusion-order-lemma.md) additionally supplies an open source-parameter power-series family. Neither construction is a CFT counterexample.

## Statement

There exist a Hilbert space \(H=\ell^2(\mathcal A)\), a diagonal nonnegative self-adjoint operator \(D\) with locally finite simple spectrum \(E_A\), and vectors \(u_i\in H\), with these properties.

* Every \(u_i\) has finite support, and every coordinate occurs in only finitely many \(u_i\).
* The coordinatewise sum \(c_A=\sum_i u_{iA}\) is absolutely convergent for every \(A\), and \(c\in H\).
* For every \(i\) and \(\tau>0\),

    \[
    h_i(\tau)=\sum_j\langle u_i,e^{-\tau D}u_j\rangle
    =\sum_A\overline{u_{iA}}e^{-\tau E_A}c_A.
    \tag{1}
    \]

    Both sums in (1) are finite.
* The outer sum \(K(\tau)=\sum_i h_i(\tau)\) converges absolutely and locally uniformly, is real analytic for \(\tau>0\), and agrees with its reverse Hermitian iterated sum.
* Nevertheless, \(K(1)<0\).

In particular, even membership of the synthesized vector \(c\) in the Hilbert space does not identify the iterated source sum with \(\langle c,e^{-\tau D}c\rangle\). An arbitrary prescribed family of positive fixed source weights \(a_i\) can be included by taking \(v_i=u_i/a_i\).

## Polynomial input

Let \(H_+=\{\tau:\operatorname{Re}\tau>0\}\). The high-exponent approximation lemma in [the general seed construction](general-seed.md) supplies real exponential polynomials

\[
p_n(\tau)=\sum_{A\in I_n}a_Ae^{-E_A\tau},
\qquad p_1(\tau)=e^{-\tau},
\]

whose finite nonempty spectral blocks \(I_n\) are disjoint and ordered, with a gap of at least one between successive blocks, and such that

\[
p_n\longrightarrow g
\]

locally uniformly on \(H_+\), where \(g\) is holomorphic, real on the positive axis, and \(g(1)>e^{-1}/2\). The approximation errors may be chosen so that

\[
\sum_{n\geq1}|p_n(\tau)-p_{n+1}(\tau)|
\tag{2}
\]

converges locally uniformly on \(H_+\). For example, use the compact exhaustion \(C_n=\{\operatorname{Re}\tau\geq1/n,\ |\tau|\leq n\}\) and impose \(\sup_{C_n}|p_n-p_{n+1}|\leq e^{-1}2^{-n-3}\). The relative coefficient-norm control used elsewhere is unnecessary here. Omit zero coefficients and merge coincident exponents within each block. The resulting union spectrum is simple and locally finite.

Choose numbers \(d_A>0\) with

\[
\sum_A d_A<e^{-1}/4.
\tag{3}
\]

They define the holomorphic positive Laplace series

\[
Q(\tau)=\sum_A d_Ae^{-E_A\tau},\qquad \operatorname{Re}\tau>0.
\]

## Row construction

Construct a real matrix \(b_{iA}\) with the following rows, specified through their exponential polynomials:

\[
\begin{aligned}
\sum_A b_{0A}e^{-E_A\tau}&=-p_1(\tau),\\
\sum_A b_{nA}e^{-E_A\tau}&=p_n(\tau)-p_{n+1}(\tau),\qquad n\geq1,\\
b_{\widehat A,B}&=d_A\delta_{AB}.
\end{aligned}
\tag{4}
\]

The last line introduces one additional singleton row \(\widehat A\) per spectral coordinate. Every row has finite support. Every coordinate lies in exactly two of the polynomial rows and one singleton row. Its two polynomial coefficients cancel, so

\[
\sum_i b_{iA}=d_A.
\tag{5}
\]

Define

\[
u_{iA}=\frac{b_{iA}}{\sqrt{d_A}},\qquad c_A=\sqrt{d_A},\qquad De_A=E_Ae_A.
\tag{6}
\]

The finite support proves \(u_i\in H\). Equation (5) proves coordinatewise absolute synthesis, and (3) proves \(c\in H\).

For a fixed row \(i\), only finitely many rows \(j\) share any coordinate with it. Consequently the inner Gram sum is finite and

\[
\sum_j\langle u_i,e^{-\tau D}u_j\rangle
=\sum_Au_{iA}e^{-\tau E_A}\sum_ju_{jA}
=\sum_A b_{iA}e^{-\tau E_A}.
\tag{7}
\]

This is also the finite spectral pairing with \(c\), as required in (1).

## Summation and sign

Equation (2), the finite initial row, and absolute convergence of \(Q\) prove absolute, locally uniform convergence of the outer row sum. Telescoping yields

\[
\begin{aligned}
K(\tau)
&=-p_1(\tau)+\sum_{n\geq1}(p_n(\tau)-p_{n+1}(\tau))+Q(\tau)\\
&=Q(\tau)-g(\tau).
\end{aligned}
\tag{8}
\]

It is holomorphic on \(H_+\), hence real analytic on the positive axis. Every coefficient Gram matrix is real symmetric, so the reverse iterated sum consists of the same finite row values and has the same absolute convergence and value. At \(\tau=1\), (3) and the choice of \(g\) give

\[
K(1)<e^{-1}/4-e^{-1}/2=-e^{-1}/4<0.
\]

By contrast,

\[
\langle c,e^{-\tau D}c\rangle=Q(\tau)>0.
\]

The discrepancy is the nonzero high-energy limit \(g\). The source series is coordinatewise convergent but not weakly convergent to \(c\), despite absolute convergence when paired with the particular vector \(e^{-\tau D}c\). Its latter scalar sum is \(Q(\tau)-g(\tau)\).

## Scope

This construction retains the correct finite-coordinate synthesis and both prescribed reduced fusion orders for every positive semigroup time. Thus no argument using only a fixed source configuration and these semigroup-time properties can establish positivity. The subsequent [full construction](fusion-order-lemma.md) retains locally finite distinct source exponents and weights \(r^{\lambda_i}\) on an open interval, together with the two-variable Hermitian kernel. That stronger abstract implication is therefore refuted as well; compatibility with the complete CFT axiom system remains open.
