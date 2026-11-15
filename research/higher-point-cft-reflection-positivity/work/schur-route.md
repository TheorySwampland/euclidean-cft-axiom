# Schur route

Date: 2026-11-15. Status: exact algebraic reduction and explanation of its failure as a general positivity proof. The governing [ENTRY](../ENTRY.md) was reread in full on resumption. This note concerns the abstract generalized-series lemma; it does not assert a CFT counterexample.

## Exact finite subtraction

Let \(A\) be positive semidefinite on finite sequences, and use a Gram representation \(A_{ij}=\langle v_i,v_j\rangle\). Gram–Schmidt, omitting null pivots, gives an orthonormal family \(e_p\) whose finite span is the algebraic span of the \(v_i\). Each \(e_p\) is a finite linear combination of original Gram vectors. Consequently

\[
f_p(t)=\sum_j\langle e_p,v_j\rangle e^{-E_jt}
\]

is an absolutely convergent scalar Dirichlet series for every real \(t>0\): its coefficients are a finite linear combination of original rows of \(A\), for which absolute convergence is assumed. It extends holomorphically to \(\operatorname{Re}t>0\).

Let \(P_P\) denote projection onto the first \(P\) Gram–Schmidt vectors. The finite-rank subtraction

\[
A^{[P]}_{ij}=\langle (1-P_P)v_i,(1-P_P)v_j\rangle
\]

is again positive semidefinite on finite sequences. Its scalar iterated kernel is exactly

\[
F^{[P]}(s,t)=F(s,t)-\sum_{p\leq P}\overline{f_p(s)}f_p(t)
\]

on the real domain, with the usual conjugate convention for a complex Hermitian coefficient matrix. Every original assumption of the candidate lemma survives this finite subtraction. In particular the row series converge absolutely, the outer series converge absolutely, the two orders agree, and the kernel remains Hermitian and jointly real analytic. Each subtracted term is justified separately by an absolutely convergent scalar Dirichlet series, so no infinite interchange is used here.

This gives a clean formulation of the hoped-for estimate:

\[
\sum_p|f_p(t)|^2\leq F(t,t).
\]

It is not an available Bessel inequality. The left-hand side describes coordinates of an algebraic functional on the positive one-field Gram space, whereas the right-hand side is the prescribed iterated value. To use Bessel's inequality one would first need to show that this functional is bounded and that its Hilbert norm is controlled by the iterated kernel. That is the missing implication itself.

## The path factorization

The weighted path from [the operator route](operator-route.md) makes the obstruction explicit. Let

\[
q_L(y)=\sum_{n\geq1}2^n|y_n-y_{n+1}|^2-|y_1|^2
\]

for finitely supported \(y\). Its positive matrix has the exact lower-bidiagonal Cholesky factorization \(L=CC^*\), with

\[
C_{nn}=2^{(n-1)/2},\qquad
C_{n+1,n}=-2^{(n+1)/2}.
\]

Equivalently, on finite sequences,

\[
q_L(y)=\sum_{n\geq1}2^{n-1}|y_n-2y_{n+1}|^2.
\]

The map \(y\mapsto C^*y\) takes the finite sequence space bijectively onto itself. Therefore the Hilbert completion of this path form is \(\ell^2\), and every standard coordinate vector there comes from a finite combination of the original path basis vectors.

Now pull the form back through disjoint finite spectral blocks,

\[
p_n(t)=\sum_{i\in I_n}a_i e^{-E_it},\qquad A=T^*LT,
\]

where \((Tx)_n=\sum_{i\in I_n}a_ix_i\). Assume each block is nonzero. Then \(T\) maps finite raw sequences onto finite path sequences, so quotienting its finite-dimensional block null spaces leaves exactly the path Gram space. The scalar coordinates extracted by finite row combinations are

\[
f_n(t)=2^{(n-1)/2}\bigl(p_n(t)-2p_{n+1}(t)\bigr).
\]

If \(p_n(t)\to g(t)\neq0\), then

\[
|f_n(t)|^2\sim2^{n-1}|g(t)|^2,
\qquad
\sum_n|f_n(t)|^2=\infty.
\]

Thus a nonzero boundary limit produces an unbounded functional on the positive Gram Hilbert space, even though every individual coordinate is obtained by a legitimate absolutely convergent scalar series. This is precisely the type of behavior required to defeat the proposed Schur estimate.

The construction being recorded in [the general seed route](general-seed.md) realizes this behavior while controlling the scalar outer series and Hermiticity. Its fast convergence of \(p_n\) makes the difference-energy series finite, whereas the Cholesky coordinate series above diverges. Therefore finite Schur subtraction does not force nonnegative remainders: at any point with \(g(t)\neq0\), the residual diagonal \(F^{[P]}(t,t)\) tends to \(-\infty\). Every fixed \(P\) still has a positive coefficient Schur complement and satisfies the scalar analytic assumptions. There is no uniform-in-\(P\) estimate available from those assumptions.

## Boundary flux in an attempted alternative

A tempting alternative construction was to choose \(p_{n+1}\) recursively to make the residual \((Lp)_n\) very small compared with the already known coefficient norm of \(p_n\). This avoids the apparent circularity that better approximation may require larger coefficients. However, that recursion alone does not establish Hermiticity of the iterated kernel.

For real coefficient functions, write

\[
\delta_n(t)=p_n(t)-p_{n+1}(t),\qquad
J_n(t)=2^n\delta_n(t).
\]

Discrete summation by parts gives

\[
\sum_{n\leq N}p_n(s)(Lp(t))_n
=\sum_{n<N}2^n\delta_n(s)\delta_n(t)
-p_1(s)p_1(t)+p_N(s)J_N(t).
\]

If \(p_N\to g\), \(J_N\to D\), and the difference-energy sum converges, then the first iterated value is

\[
F(s,t)=\sum_n2^n\delta_n(s)\delta_n(t)
-p_1(s)p_1(t)+g(s)D(t).
\]

The reverse order has boundary term \(D(s)g(t)\). Thus the two values need not agree. On a connected interval where \(g\) is nonzero, symmetry of this real boundary term requires \(D=\beta g\) with a constant real \(\beta\). The stronger and simpler choice is zero flux \(D=0\).

Indeed, for \(n\geq2\),

\[
(Lp(t))_n=J_n(t)-J_{n-1}(t).
\]

Small summable residuals make the flux converge but do not force its limit to vanish. The approximate harmonic recursion alone was therefore abandoned as a complete counterexample. The direct fast-approximation construction controls \(2^n\delta_n\to0\), eliminating this boundary term and proving agreement of the two orders.

## Outcome

Finite Cholesky extraction is rigorous and useful: it identifies the missing boundedness assertion without introducing an assumed Hilbert vector. It cannot prove the general abstract positivity lemma, because the boundary construction yields divergent extracted coordinate norms while keeping the scalar kernels finite and analytic. A CFT proof must use additional structure beyond that abstract lemma; a CFT counterexample still requires conformal covariance and the complete hierarchy of OPE identities.
