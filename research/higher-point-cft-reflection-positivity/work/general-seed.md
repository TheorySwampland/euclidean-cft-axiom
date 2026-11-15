# Counterexample to the general Dirichlet seed lemma

Status: complete mathematical construction from this exploration, 2026-11-15; not independently reviewed. It refutes the abstract seed lemma proposed in [the OPE kernel reduction](ope-kernel-reduction.md). It is **not** a counterexample to the fixed CFT proposition: no conformal correlator hierarchy or OPE coefficient system has been constructed from it.

The subsequent [fixed-spectrum interpolation theorem](fixed-spectrum-approximation.md) permits the construction on every prescribed locally finite spectrum containing infinitely many integer tails with distinct fractional parts. The freedom to choose specially spaced exponents is therefore unnecessary within that spectral class; the missing CFT coefficient and hierarchy constraints remain essential.

## Result

There exist a strictly increasing, locally finite sequence of positive real numbers \((\lambda_i)\), a real symmetric matrix \(A=(A_{ij})\), and a real symmetric kernel \(K\) on \(\mathbb R_{>0}^2\), with all of the following properties.

1. Every finite principal submatrix of \(A\) is positive semidefinite.
2. Every row of \(A\) has finite support. In particular,

    \[
    h_i(w)=\sum_j A_{ij}e^{-\lambda_jw}
    \]

    is an entire exponential polynomial.
3. The iterated series

    \[
    K(z,w)=\sum_i e^{-\lambda_i z}h_i(w)
    \]

    converges absolutely, locally uniformly on the full product \(H\times H\), where \(H=\{z:\operatorname{Re}z>0\}\). Its reverse iterated series has the same value.
4. Nevertheless, \(K(1,1)<0\).

The substitution \(s=e^{-z}\), \(t=e^{-w}\) gives a counterexample to the generalized-power version on \((0,1)^2\). Thus even joint holomorphy on a full complex product, and local uniform absolute convergence of the iterated outer series, do not make coefficient positivity pass to the kernel. The two restricted theorems in [the earlier seed note](dirichlet-seed.md) remain valid; the spectrum built here has increasingly fine finite clusters and no uniform separation.

## Relative approximation lemma

Let

\[
P(z)=\sum_{\ell=1}^L a_\ell e^{-\mu_\ell z}
\]

be a real-coefficient exponential polynomial with positive exponents. Let \(C\subset H\) be compact, let \(a=\inf_{z\in C}\operatorname{Re}z>0\), and choose a new base \(M>\max_\ell\mu_\ell\). For every \(\eta>0\), there is a real-coefficient exponential polynomial \(Q\), with every exponent at least \(M\), such that

\[
E:=\sup_{z\in C}|P(z)-Q(z)|<\eta,
\qquad
E\,B_Q(a)<\eta,
\]

where \(B_Q(a)=\sum_\nu |q_\nu|e^{-\nu a}\) for the coefficient representation \(Q(z)=\sum_\nu q_\nu e^{-\nu z}\). The support of \(Q\) is finite. One can additionally impose \(E B_P(a)<\eta\), since \(B_P(a)\) is fixed.

**Proof.** Choose a sufficiently small positive \(\epsilon\) that

\[
r:=\sup_{z\in C}|1-e^{-\epsilon z}|<\frac13.
\]

For each \(\ell\), set \(q_\ell=(M-\mu_\ell)/\epsilon>0\). Define

\[
Q_m(z)=e^{-Mz}
\sum_{\ell=1}^L a_\ell
\sum_{k=0}^m\frac{(q_\ell)_k}{k!}
(1-e^{-\epsilon z})^k.
\]

For this fixed \(\epsilon\), the binomial expansion gives \(Q_m\to P\) uniformly on \(C\). The branch is unambiguous: \(\epsilon C\) can be chosen small, so the logarithm of \(e^{-\epsilon z}\) there is \(-\epsilon z\). Expanding each power shows that all exponents of \(Q_m\) belong to the finite set

\[
\{M,M+\epsilon,\ldots,M+m\epsilon\}.
\]

There are constants \(C_1,C_2,p\), independent of \(m\), such that

\[
E_m:=\sup_C|P-Q_m|\leq C_1(m+1)^p r^{m+1},
\qquad
B_{Q_m}(a)\leq C_2(m+1)^{p+1}R^m,
\]

where \(R=1+e^{-\epsilon a}<2\). The first estimate is the tail bound for the binomial series, using \((q_\ell)_k/k!=O((k+1)^{q_\ell-1})\). The second follows by expanding \((1-e^{-\epsilon z})^k\): its weighted coefficient sum is at most \(R^k\).

Consequently,

\[
E_m B_{Q_m}(a)
\leq C_1C_2(m+1)^{2p+1}r(rR)^m\longrightarrow0,
\]

because \(rR<2/3\). Also \(E_m\to0\). Taking \(m\) sufficiently large gives all required inequalities. The potentially huge numbers \(q_\ell\) are fixed before \(m\to\infty\), so the polynomial factor in \(m\) does not obstruct the limit. This last order of choices is essential. \(\square\)

## Construction of the block polynomial

Use the compact exhaustion

\[
C_n=\{z\in H:\operatorname{Re}z\geq 1/n,\ |z|\leq n\}.
\]

Set \(p_1(z)=e^{-z}\). Inductively construct \(p_{n+1}\) by the approximation lemma from \(p_n\), placing its entire finite spectral block strictly above the largest exponent used in \(p_n\), by a gap of at least one. Write

\[
\delta_n=p_n-p_{n+1},\qquad
E_n=\sup_{C_n}|\delta_n|,
\qquad
B_n(a)=\sum_{i\in I_n}|a_i|e^{-\lambda_i a},
\]

where \(I_n\) is the finite support of \(p_n(z)=\sum_{i\in I_n}a_i e^{-\lambda_i z}\). Omit zero coefficients. Choose the approximation accuracy to enforce

\[
E_n\leq e^{-1}2^{-2n-2},
\tag{1}
\]

and

\[
E_n\left(B_n(1/n)+B_{n+1}(1/n)\right)\leq 2^{-4n}.
\tag{2}
\]

The lemma permits both conditions: it makes the error arbitrarily small, the error times the new coefficient norm arbitrarily small, and the error times the fixed old coefficient norm arbitrarily small.

All coefficients remain real. The blocks \(I_n\) are disjoint and ordered by increasing exponent, with a gap of at least one between successive blocks. Each block is finite. Therefore the union spectrum is locally finite, regardless of how large each finite block becomes.

## Positive coefficient matrix

For a finitely supported complex sequence \(x=(x_i)\), define

\[
T_nx=\sum_{i\in I_n}a_i x_i,\qquad c_n=2^n.
\]

Then \(y_n=T_nx\) is finitely supported in \(n\). Define the quadratic form

\[
q(x)=\sum_{n=1}^\infty c_n|T_nx-T_{n+1}x|^2-|T_1x|^2.
\tag{3}
\]

This form is positive semidefinite. Indeed, for every finitely supported \(y\),

\[
|y_1|^2
=\left|\sum_{n\geq1}(y_n-y_{n+1})\right|^2
\leq
\left(\sum_{n\geq1}c_n^{-1}\right)
\sum_{n\geq1}c_n|y_n-y_{n+1}|^2
=\sum_{n\geq1}c_n|y_n-y_{n+1}|^2.
\]

Let \(A\) be the real symmetric coefficient matrix of \(q\). Equivalently, \(A=T^\ast L T\), where \(L\) is the tridiagonal matrix of

\[
\sum_n c_n|y_n-y_{n+1}|^2-|y_1|^2.
\]

Explicitly, \(L_{11}=c_1-1\), \(L_{nn}=c_{n-1}+c_n\) for \(n\geq2\), and \(L_{n,n+1}=L_{n+1,n}=-c_n\). If \(i\in I_n,j\in I_m\), then \(A_{ij}=a_i L_{nm}a_j\).

Every row meets only its own block and the two neighboring blocks. These blocks are finite, so every row has finite support. Equation (3) proves positive semidefiniteness of every finite principal submatrix.

## Iterated convergence

For \(i\in I_n\), evaluate the finite row sum on \(e^{-\lambda_j w}\):

\[
h_i(w)
=a_i\left(c_n\delta_n(w)-c_{n-1}\delta_{n-1}(w)
-\mathbf1_{\{n=1\}}p_1(w)\right),
\tag{4}
\]

where the \(n=1\) term containing \(c_0\delta_0\) is omitted.

Let \(C\) be any compact subset of \(H\). Choose \(N\) with \(C\subset C_N\). For \(n\geq N\), condition (2) gives, uniformly for \(z,w\in C\),

\[
B_n(\operatorname{Re}z)|\delta_n(w)|\leq2^{-4n},
\qquad
B_{n+1}(\operatorname{Re}z)|\delta_n(w)|\leq2^{-4n}.
\]

Using (4), the contribution to the absolute outer sum from all sufficiently late blocks is bounded by

\[
\sum_{n\geq N}
c_n\bigl(B_n(\operatorname{Re}z)+B_{n+1}(\operatorname{Re}z)\bigr)
|\delta_n(w)|
\leq\sum_{n\geq N}2^{-3n}<\infty.
\]

The omitted initial blocks have finitely many terms. Thus the outer series is absolutely and locally uniformly convergent on \(H\times H\), and its sum \(K\) is holomorphic there.

## Evaluation and negative diagonal

Sum the outer series through complete block \(I_N\). Finite summation by parts gives

\[
\begin{aligned}
K_N(z,w)
&=
\sum_{n=1}^{N-1}c_n\delta_n(z)\delta_n(w)
+c_Np_N(z)\delta_N(w)-p_1(z)p_1(w).
\end{aligned}
\tag{5}
\]

The boundary term tends to zero locally uniformly: \(|p_N(z)|\leq B_N(\operatorname{Re}z)\), so condition (2) bounds it by \(2^{-3N}\) on every fixed compact set for sufficiently large \(N\). Consequently,

\[
K(z,w)=
\sum_{n=1}^\infty 2^n\delta_n(z)\delta_n(w)
-p_1(z)p_1(w).
\tag{6}
\]

This expression is symmetric in \(z,w\), so the reverse iterated series equals the original one. On the positive real axis all polynomials have real values. At \(z=w=1\), condition (1) gives

\[
\sum_{n=1}^\infty2^n\delta_n(1)^2
\leq
e^{-2}\sum_{n=1}^\infty2^{-3n-4}
=\frac{e^{-2}}{112}.
\]

Since \(p_1(1)=e^{-1}\), equation (6) yields

\[
\boxed{
K(1,1)\leq-\frac{111}{112}e^{-2}<0.
}
\]

This proves all claims.

## Strict positivity of the finite coefficient matrix

Exact null relations are not essential to the construction. Enumerate the spectral indices by positive integers and define

\[
A^{(\varepsilon)}_{ij}=A_{ij}+\varepsilon\,2^{-i}\delta_{ij},
\qquad 0<\varepsilon<\frac{111}{112}e^{-2}.
\]

Every finite principal submatrix of \(A^{(\varepsilon)}\) is positive definite. The new row series is still finite, and its iterated kernel is

\[
K^{(\varepsilon)}(z,w)
=K(z,w)+\varepsilon\sum_i2^{-i}e^{-\lambda_i(z+w)}.
\]

The added series converges absolutely and locally uniformly on \(H\times H\), and contributes at most \(\varepsilon\) at \((1,1)\). Therefore \(K^{(\varepsilon)}(1,1)<0\). In particular, ruling out finite null relations among the reduced words is not enough to exclude the abstract mechanism.

The negative value is stable under smearing in this abstract parameter space. By continuity there is an interval \(J\) about \(1\) on which the real kernel \(K^{(\varepsilon)}(s,t)\) is negative for all \(s,t\in J\). Any nonnegative nonzero smooth function compactly supported in \(J\) therefore has a negative quadratic integral. This is still an abstract one-parameter test, not a test in a constructed CFT.

## Interpretation

For finite-support coefficient vectors, the sequence \(T_nx\) eventually vanishes, which is exactly what makes the telescoping Cauchy–Schwarz inequality prove (3). For the exponential evaluation vector \(x_i=e^{-\lambda_i}\), the values \(T_nx=p_n(1)\) converge to a nonzero limit: by (1),

\[
\left|\lim_n p_n(1)-e^{-1}\right|
\leq\sum_{n\geq1}E_n\leq \frac{e^{-1}}{12}.
\]

That evaluation vector is not an admissible limit for the positive form. The two iterated sums discard the boundary contribution that enforces positivity on finite vectors. The absolute scalar convergence established above does not prevent this loss.

In particular, smoothing spectral cutoffs or replacing coefficient measures by positive kernel distributions does not automatically fix the issue. Any simultaneous Laplace-domain extension that preserves positivity must disagree with this iterated sum or fail to include these exponential evaluation vectors in its domain.

## Consequence for the research direction

The exact CFT proposition remains unresolved. This result shows that the universal positivity seed cannot be proved from the isolated scalar properties previously extracted from single-pair OPE convergence, spectral local finiteness, lower-point positivity, and analytic regularity. A successful affirmative proof must use additional relationships among CFT coefficients or configurations, such as associativity across distinct pair choices, conformal representation structure, or bounds implied by crossing. A negative answer still requires a complete admissible conformal correlator hierarchy; the matrix above supplies no such hierarchy.
