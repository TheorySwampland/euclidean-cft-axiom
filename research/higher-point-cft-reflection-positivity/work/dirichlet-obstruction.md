# Dirichlet obstruction route

Status: restrictions from the initial exploration, updated 2026-11-15. The general candidate lemma is now refuted by [a block pullback construction](general-seed.md). The restrictions below remain valid: that construction leaves the excluded graph class by an unbounded map which sends vanishing exponential sequences to sequences with nonzero limits.

## Setting

Let \(A=(A_{ij})\) have positive semidefinite finite submatrices, and let the nonnegative real exponents \(\lambda_i\) be locally finite. Suppose

\[
h_i(t)=\sum_j A_{ij}t^{\lambda_j},\qquad
K(s,t)=\sum_i s^{\lambda_i}h_i(t)
\]

converge absolutely at each indicated stage for every \(0<s,t<1\), and that \(K\) is Hermitian and jointly real analytic. The desired conclusion is positivity of every finite Gram matrix of \(K\).

For a finite list \(t_a\in(0,1)\) and coefficients \(z_a\), put

\[
x_i=\sum_a z_a t_a^{\lambda_i}.
\]

Local finiteness implies \(\lambda_i\to\infty\) along any enumeration without repetition outside finite sets, so \(x\in c_0\). The stagewise absolute assumptions imply absolute convergence of the row-pair series

\[
\sum_i\overline{x_i}(Ax)_i
=\sum_{a,b}\overline{z_a}z_b K(t_a,t_b).
\]

Indeed, expand the finite sums over \(a,b\) and bound each resulting outer series by the corresponding assumed absolute sum. The Hermitian-kernel assumption makes this final value real. This reformulation is useful for excluding candidate matrices.

## Finite rank and finite block

If \(A\) has finite rank, write \(A_{ij}=\langle v_i,v_j\rangle\) in a finite-dimensional Hilbert space. Choose finitely many \(v_i\)'s spanning it. Absolute convergence of the inner series for those rows implies absolute convergence of every coordinate series of \(\sum_j t^{\lambda_j}v_j\); finite-dimensional norm equivalence then gives absolute vector convergence. Consequently

\[
K(s,t)=\left\langle\sum_i s^{\lambda_i}v_i,\sum_j t^{\lambda_j}v_j\right\rangle
\]

is positive.

Likewise, a block-diagonal matrix whose blocks are finite cannot be a counterexample. The outer absolute convergence permits regrouping by finite blocks, and each block contributes a positive kernel. Their pointwise sum is positive because each finite Gram matrix is the entrywise limit of sums of positive matrices.

This includes the paired-frequency example independently found by the analytic and obstruction routes. The canonical derivation is in [analytic route](analytic-route.md): exponentially close exponents permit an analytic positive kernel while the ungrouped Hilbert series and simultaneous absolute scalar series diverge everywhere. Thus the candidate positivity lemma must not be replaced by either of those stronger convergence claims. A negative example would need interactions across an infinite component, not merely cancellation inside independent finite blocks.

## Weighted path

Consider

\[
q(u)=\sum_{n\ge1}c_n|u_n-u_{n+1}|^2-\alpha|u_1|^2,
\qquad c_n>0,\qquad R=\sum_{n\ge1}c_n^{-1}<\infty,
\qquad 0\le\alpha\le R^{-1}.
\]

This form is nonnegative on finitely supported sequences by telescoping and weighted Cauchy–Schwarz. Let \(A\) be its tridiagonal matrix. The negative numerical iterated-sum example in [counterexample route](counterexample-route.md) is the special case \(c_n=2^n\), \(\alpha=1\), evaluated on the constant sequence; that sequence is not in \(c_0\).

For an arbitrary complex sequence \(x_n\to0\), summation by parts gives

\[
S_N:=\sum_{n\le N}\overline{x_n}(Ax)_n
=E_{N-1}-\alpha|x_1|^2+c_N\overline{x_N}(x_N-x_{N+1}),
\qquad
E_{N-1}=\sum_{n<N}c_n|x_n-x_{n+1}|^2.
\]

There are infinitely many \(N\) with \(|x_N|\ge|x_{N+1}|\); otherwise the magnitudes would eventually increase strictly and could not tend to zero. At those indices the real part of the boundary term is nonnegative. If \(S_N\) has a finite limit, this subsequence forces \(E_\infty<\infty\). Telescoping to infinity and Cauchy–Schwarz give

\[
E_\infty\ge |x_1|^2/R\ge\alpha|x_1|^2.
\]

Taking the same subsequence shows \(\operatorname{Re}\lim_NS_N\ge0\). Therefore every Hermitian kernel produced by this matrix under the candidate lemma's convergence assumptions is positive on all finite exponential mixtures.

No monotonicity or lower spacing bound on the exponents is used. Scrambling them, making them grow slowly, or arranging arbitrarily close pairs does not evade this restriction.

## Graph extension

The same obstruction has a more general form.

**Claim.** Let \(L\) be the weighted Laplacian of a countable locally finite graph with nonnegative edge weights \(c_{ij}\), and let \(B\) be a Hermitian matrix supported on a finite set of vertices. Suppose \(A=L-B\) has a nonnegative quadratic form on finitely supported sequences. If \(x\in c_0\) and \(\sum_i\overline{x_i}(Ax)_i\) converges absolutely, then its real part is nonnegative.

**Proof.** Enumerate the vertices by positive integers and use the increasing finite exhaustion

\[
\Omega_N=\{i:|x_i|>1/N\}\cup\{i\le N:x_i=0\}.
\]

For an edge crossing from \(i\in\Omega_N\) to \(j\notin\Omega_N\), either \(x_i=0\), or \(|x_i|>|x_j|\). Hence

\[
\operatorname{Re}\bigl[\overline{x_i}(x_i-x_j)\bigr]\ge0.
\]

The finite row sum over \(\Omega_N\) therefore has real part at least the energy of edges entirely inside \(\Omega_N\), minus the contribution of \(B\). The latter contribution equals \(\langle x,Bx\rangle\) once the finite support of \(B\) is contained in \(\Omega_N\). Absolute row-pair convergence and monotone convergence of the internal edge energy show that

\[
E(x):=\sum_{\{i,j\}}c_{ij}|x_i-x_j|^2<\infty,
\qquad
\operatorname{Re}\sum_i\overline{x_i}(Ax)_i\ge E(x)-\langle x,Bx\rangle.
\]

To bound the right-hand side, use the finitely supported radial soft truncation

\[
T_\varepsilon(z)=
\begin{cases}
(|z|-\varepsilon)z/|z|,& |z|>\varepsilon,\\
0,& |z|\le\varepsilon.
\end{cases}
\]

This map is 1-Lipschitz on \(\mathbb C\): if \(r,s>\varepsilon\), the squared distance between the truncated points is \((r-s)^2+2(r-\varepsilon)(s-\varepsilon)(1-\cos\theta)\), no larger than the original squared distance; if one radius is at most \(\varepsilon\), the claim follows from the reverse triangle inequality. Thus the edge energies of \(T_\varepsilon(x)\) are bounded by the summable edge energies of \(x\), and converge to them as \(\varepsilon\downarrow0\). Since \(T_\varepsilon(x)\) has finite support and \(A\) is positive there,

\[
0\le q_A(T_\varepsilon(x))\longrightarrow E(x)-\langle x,Bx\rangle.
\]

Combining the inequalities proves the claim. \(\square\)

Applying the claim to every finite exponential mixture excludes all matrices of this graph form from being counterexamples to the seed lemma. It also excludes bounded diagonal similarities of this class, because a bounded diagonal multiplier preserves \(c_0\).

## Remaining mechanism

An unbounded diagonal similarity can move \(t^{\lambda_i}\) out of \(c_0\) in the graph's energy coordinates, so the preceding proof does not cover it. Simple weighted-path choices of this kind develop a convergence threshold inside the required rectangle: some small radial parameters are positive and convergent, while larger ones make the outer absolute series diverge. No choice preserving absolute stagewise convergence on the full rectangle and producing negativity was found.

A successful negative construction must therefore go beyond finite rank, independent finite blocks, and graph Laplacian forms with a finite boundary perturbation acting on vanishing exponential sequences. This narrows the search but leaves arbitrary PSD matrices and highly nonlocal infinite interactions open.
