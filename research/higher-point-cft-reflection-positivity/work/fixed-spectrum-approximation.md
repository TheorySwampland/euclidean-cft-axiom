# Relative approximation on a fixed descendant spectrum

Status: complete mathematical derivation from this exploration, 2026-11-15; not independently reviewed. This strengthens the abstract counterexample in [the general seed note](general-seed.md) to every fixed locally finite spectrum containing infinitely many distinct integer-descendant towers. It does not construct CFT correlators or canonical OPE coefficients.

## Result

Let \(H=\{z\in\mathbb C:\operatorname{Re}z>0\}\), and suppose a fixed set \(\Lambda\subset[0,\infty)\) contains

\[
\Delta_j+\mathbb Z_{\geq0},\qquad j=1,2,\ldots,
\tag{1}
\]

with infinitely many distinct fractional parts \(\Delta_j\bmod1\). Let

\[
P(z)=\sum_{\ell=1}^L a_\ell e^{-\mu_\ell z},\qquad \mu_\ell\geq0,
\]

be a finite exponential polynomial, let \(K\subset H\) be a nonempty compact set, and put

\[
a=\inf_K\operatorname{Re}z>0,\qquad Z=\sup_K|z|.
\]

Fix \(M>\max_\ell\mu_\ell\) and any real \(p\geq0\). There are finite exponential polynomials

\[
Q_n(z)=\sum_{\lambda\in\Lambda,\ \lambda>M}c_{\lambda,n}e^{-\lambda z}
\]

such that, with

\[
E_n=\sup_K|P-Q_n|,\qquad
B_n(a)=\sum_\lambda|c_{\lambda,n}|e^{-a\lambda},
\]

one has

\[
E_n\longrightarrow0,\qquad E_nB_n(a)^p\longrightarrow0.
\tag{2}
\]

If the coefficients of \(P\) are real, those of every \(Q_n\) are real. No lower bound on the gaps between the chosen fractional parts is required. The finite supports of the approximants are contained in the prescribed \(\Lambda\); there is no assumption that \(\Lambda\) contains an arbitrarily fine arithmetic progression.

## Construction

Choose an integer

\[
m>2^p Z,
\tag{3}
\]

and choose any \(m\) distinct fractional classes from (1). Write their fractional parts as \(\theta_1,\ldots,\theta_m\in[0,1)\). Choose a common integer \(b>M\), large enough that all

\[
\beta_j=b+\theta_j,\qquad j=1,\ldots,m,
\]

belong to the respective tails in (1). Then

\[
\lambda_{j,k}=\beta_j+k\in\Lambda,
\qquad 1\leq j\leq m,\quad 0\leq k<n,
\tag{4}
\]

are \(d=mn\) distinct nodes, all greater than \(M\). The number \(m\), the fractional parts, and \(b\) are fixed before \(n\to\infty\).

For one target exponent \(\mu<M\), let

\[
\ell_{j,k,n}(\mu)
=\prod_{(h,l)\ne(j,k)}
\frac{\mu-\lambda_{h,l}}{\lambda_{j,k}-\lambda_{h,l}}
\]

be the Lagrange coefficient for evaluation at \(\mu\). Define

\[
Q_{\mu,n}(z)
=\sum_{j=1}^m\sum_{k=0}^{n-1}
\ell_{j,k,n}(\mu)e^{-\lambda_{j,k}z}.
\tag{5}
\]

These coefficients are real. For the original target use

\[
Q_n=\sum_{\ell=1}^L a_\ell Q_{\mu_\ell,n}.
\tag{6}
\]

It suffices to prove the estimates for each fixed \(\mu\); the finite sum only changes their constants and polynomial factors.

## Error estimate

Apply the divided-difference interpolation remainder to the function of a real parameter

\[
f_z(t)=e^{-tz}.
\]

For real nodes, the integral formula for divided differences is

\[
f_z[t_0,\ldots,t_d]
=\int_{\substack{u_i\geq0\\u_1+\cdots+u_d\leq1}}
f_z^{(d)}\!\left(t_0+\sum_{i=1}^d u_i(t_i-t_0)\right)
\,du_1\cdots du_d.
\tag{7}
\]

The integration simplex has volume \(1/d!\). Formula (7) follows by iterating the fundamental theorem of calculus, so it also applies to the complex-valued function \(f_z\); a complex mean-value assertion is unnecessary. Set \(t_0=\mu\) and take the other \(d\) nodes from (4). Since all these nodes exceed \(\mu\), every real argument in (7) is at least \(\mu\). Thus, uniformly for \(z\in K\),

\[
|e^{-\mu z}-Q_{\mu,n}(z)|
\leq \frac{e^{-a\mu}Z^{mn}}{(mn)!}
\prod_{j=1}^m\prod_{k=0}^{n-1}(\beta_j+k-\mu).
\tag{8}
\]

Put \(\gamma_j=\beta_j-\mu>0\). For fixed \(\gamma_j\), the gamma-function product and its elementary large-argument estimate give

\[
\prod_{k=0}^{n-1}(\gamma_j+k)
=\frac{\Gamma(n+\gamma_j)}{\Gamma(\gamma_j)}
\leq C_j(n-1)!\,n^{\gamma_j}.
\tag{9}
\]

Stirling's formula then gives constants \(C,A\), independent of \(n\), such that

\[
\frac{[(n-1)!]^m}{(mn)!}
\leq C n^A m^{-mn}.
\tag{10}
\]

Consequently,

\[
\sup_K|e^{-\mu z}-Q_{\mu,n}(z)|
\leq C n^A\left(\frac{Z}{m}\right)^{mn}.
\tag{11}
\]

Throughout the proof \(C>0\) and \(A\geq0\) may increase from one displayed estimate to the next. They depend on the fixed nodes' fractional classes, the chosen starting level, the compact set, and the target exponent, but not on \(n\).

## Coefficient estimate

The denominator in the coefficient \(\ell_{j,k,n}(\mu)\) contains the same-tower factor

\[
\prod_{\substack{0\leq l<n\\l\ne k}}|k-l|
=k!(n-1-k)!.
\tag{12}
\]

For another tower \(h\ne j\), put \(\delta=\theta_j-\theta_h\in(-1,1)\setminus\{0\}\). Its factor is exactly

\[
\begin{aligned}
\prod_{l=0}^{n-1}|k-l+\delta|
&=|\delta|\prod_{r=1}^k(r+\delta)
\prod_{s=1}^{n-1-k}(s-\delta)\\
&=\frac{|\delta|\,\Gamma(k+1+\delta)\Gamma(n-k-\delta)}
{\Gamma(1+\delta)\Gamma(1-\delta)}.
\end{aligned}
\tag{13}
\]

For this fixed \(\delta\), comparison of gamma ratios with powers, including the bounded arguments by a change of constant, gives

\[
\begin{aligned}
\prod_{l=0}^{n-1}|k-l+\delta|
&\geq c_\delta\,k!(n-1-k)!
(k+1)^\delta(n-k)^{-\delta}\\
&\geq c_\delta n^{-1}k!(n-1-k)!.
\end{aligned}
\tag{14}
\]

Combining all \(m\) tower factors therefore gives

\[
\prod_{(h,l)\ne(j,k)}|\lambda_{j,k}-\lambda_{h,l}|
\geq c n^{-(m-1)}[k!(n-1-k)!]^m.
\tag{15}
\]

The numerator of \(|\ell_{j,k,n}(\mu)|\) is the full product in (8) divided by \(\lambda_{j,k}-\mu\). The latter is bounded below by the fixed positive number \(\min_j\gamma_j\). Equations (9) and (15) now yield

\[
|\ell_{j,k,n}(\mu)|
\leq C n^A\binom{n-1}{k}^{m}.
\tag{16}
\]

Since every exponent is nonnegative and \(a>0\), the weighted coefficient norm is at most the unweighted one. In particular,

\[
\begin{aligned}
\sum_{j,k}|\ell_{j,k,n}(\mu)|e^{-a\lambda_{j,k}}
&\leq C n^A\sum_{k=0}^{n-1}\binom{n-1}{k}^{m}\\
&\leq C n^A
\left(\sum_{k=0}^{n-1}\binom{n-1}{k}\right)^m\\
&\leq C n^A 2^{mn}.
\end{aligned}
\tag{17}
\]

The potentially enormous reciprocal-gap constants in (14) remain constants in (17). Replacing each cross-tower factor by a fixed minimum gap at every level would incorrectly turn them into exponential losses; keeping the gamma products prevents that loss.

For the finite sum (6), equations (11) and (17), after changing \(C,A\), give

\[
E_n\leq Cn^A\left(\frac Zm\right)^{mn},
\qquad B_n(a)\leq Cn^A2^{mn},
\]

and hence

\[
\boxed{
E_nB_n(a)^p
\leq Cn^A\left(\frac{2^pZ}{m}\right)^{mn}
\longrightarrow0.
}
\tag{18}
\]

Condition (3) also makes \(E_n\to0\). This proves (2).

## Fixed-spectrum kernel consequence

Assume additionally that \(\Lambda\) is locally finite. Apply (2) with \(p=1\) at each stage of [the general seed construction](general-seed.md), keeping its compact exhaustion and its error tolerances. At stage \(n\), choose \(M\) greater than the largest exponent previously used, with a gap of at least one. The construction above uses only exponents of the prescribed \(\Lambda\) above that \(M\). The extra condition involving the old block's coefficient norm follows from \(E_n\to0\), since the old block is fixed.

Therefore every such fixed \(\Lambda\) supports the entire construction: a real symmetric matrix positive semidefinite on finite coefficient vectors, finite support in each row, and an iterated Dirichlet kernel whose outer series converges absolutely and locally uniformly on \(H\times H\), yet whose value at \((1,1)\) is negative. If the initial block uses \(p_1(z)=e^{-\lambda_*z}\) for any chosen positive \(\lambda_*\in\Lambda\), replace the original tolerance scale \(e^{-1}\) by \(e^{-\lambda_*}\); all estimates are unchanged in form, and the final bound becomes

\[
K(1,1)\leq-\frac{111}{112}e^{-2\lambda_*}<0.
\tag{19}
\]

The selected blocks need only use a subset of \(\Lambda\). Set all unused rows and columns equal to zero to index the matrix by the entire prescribed spectrum. Alternatively, enumerate that locally finite spectrum and add \(\varepsilon2^{-i}\) on the \(i\)-th diagonal entry. This makes every finite principal matrix positive definite, preserves finite row support and all convergence statements, and retains (19)'s strict negativity for sufficiently small \(\varepsilon>0\).

Thus, for a locally finite spectrum that is a union of full integer tails, finite versus infinite fractional-class count gives an exact dichotomy for the abstract scalar seed under discussion. Finitely many classes are uniformly separated and fall under [the separated-spectrum kernel theorem](separated-spectrum-cft.md); infinitely many classes admit the negative abstract kernel just constructed. A spectrum containing further arbitrary points still satisfies the negative conclusion whenever it contains infinitely many such tails.

## Scope

This proof controls approximation on each prescribed compact set and against every prescribed fixed power of the coefficient norm. It supplies precisely the relative estimate needed for the existing scalar construction on a fixed spectrum. It does not require a rate uniform over changing compacts, increasing starting levels, or decreasing fractional gaps: all those choices are fixed at each stage before the polynomial length tends to infinity.

The result concerns freely chosen scalar coefficient matrices. It does not produce coefficients constrained by conformal covariance, crossing, associativity, or a complete correlator hierarchy. In particular, the failure of the abstract scalar seed for a CFT-like spectrum is not a counterexample to the unrestricted CFT proposition.
