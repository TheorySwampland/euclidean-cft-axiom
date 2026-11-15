# Nonlocal counterexample mechanism

Status: follow-up to the abstract Dirichlet construction, 2026-11-15. The matrix mechanism does not yet supply a counterexample to the [CFT proposition](../input/108-higher-point-cft-reflection-positivity.md). This note records two consequences of the construction and the precise realization problem that remains.

## Construction interface

The operator and Dirichlet routes develop a pullback \(A=B^*LB\). Here \(L\) is the positive-on-finite-support Jacobi form

\[
q_L(y)=\sum_{n\ge1}2^n|y_n-y_{n+1}|^2-|y_1|^2,
\]

and the \(n\)-th row of \(B\) is a finite block of coefficients of a generalized exponential polynomial \(y_n(t)\). Distinct blocks use disjoint finite frequency clusters tending to infinity. The complete [canonical construction](general-seed.md) makes \(y_n(t)\) converge exceptionally rapidly to a holomorphic function \(g(t)\), with \(g(1)\ne0\), while controlling coefficient growth strongly enough for both iterated scalar sums to converge absolutely at each stage.

An alternative explicit family suggested by this route is

\[
y_n(t)=e^{-nt}\sum_{k=0}^{M_n}
\binom{2nM_n+k-1}{k}
\left(1-e^{-t/(2M_n)}\right)^k.
\]

Its frequencies lie in \([n,n+1/2]\). The infinite binomial sum before truncation is exactly \(1\). Preliminary estimates suggest taking \(M_n\) polynomially large of sufficiently high degree to make the error beat the coefficient growth of neighboring blocks. A full uniform estimate for this particular nonrecursive family is not supplied here, and this variant is not used in the proved counterexample. The canonical recursive construction and negativity estimate are in [general-seed.md](general-seed.md).

The role of shrinking frequency gaps is concrete. For a fixed positive compact interval, the error has a factorial-type decay in \(M_n\), whereas the expanded coefficient norm grows only exponentially in \(M_n\) with an \(n\)-dependent base. An integer-frequency Taylor polynomial would not have the same separation between these two rates. The construction therefore does not contradict the proved lattice or uniform-gap seed theorem in [Dirichlet-series seed route](dirichlet-seed.md).

## Removing every finite null vector

The block pullback has exact finite null relations: many columns in one block map to the same Jacobi coordinate. These relations are not essential to the abstract negative result.

**Lemma.** Suppose \(A\), locally finite exponents \(\lambda_i\), and a real-analytic Hermitian kernel \(K\) satisfy the stagewise absolute hypotheses, every finite submatrix of \(A\) is positive semidefinite, and \(K(t_0,t_0)<0\) at some \(t_0\in(0,1)\). Then these properties can hold with every finite principal submatrix of \(A\) strictly positive definite.

**Proof.** Choose \(d_i>0\) with \(\sum_i d_i<\infty\), and put

\[
A^{(\delta)}_{ij}=A_{ij}+\delta d_i\delta_{ij},
\qquad
K^{(\delta)}(s,t)=K(s,t)+\delta\sum_i d_i(st)^{\lambda_i}.
\]

Every finite principal submatrix of \(A^{(\delta)}\) is strictly positive definite for \(\delta>0\). The additional inner series has one term, and the additional outer absolute sum is bounded by \(\delta\sum_i d_i\). In logarithmic variables, the added kernel is normally convergent on compact subsets of the product right half-plane, so it is jointly real analytic for positive \(s,t<1\). It is Hermitian and positive. At the selected point its value is at most \(\delta\sum_i d_i\); choose \(\delta\) smaller than \(-K(t_0,t_0)/\sum_i d_i\). The perturbed diagonal remains negative. \(\square\)

Thus exact-null decoupling, including any stronger injectivity result for multiplication by a spectator field, cannot by itself eliminate the abstract mechanism. It could exclude the unperturbed rank-deficient presentation, but the same negative phenomenon survives a strictly positive perturbation.

## Explicit positive-core factor

There is a useful alternative expression for \(L\): for finitely supported \(y\),

\[
q_L(y)=\sum_{n\ge1}2^{n-1}|y_n-2y_{n+1}|^2.
\]

The equality follows by comparing the diagonal and neighboring off-diagonal coefficients. Let

\[
(Cy)_n=2^{(n-1)/2}(y_n-2y_{n+1}).
\]

Then \(L=C^*C\) on the finite core, and \(A=(CB)^*(CB)\) there. Because each frequency block is finite and disjoint, \(M=CB\) has finite rows and finite columns. It defines a densely defined operator on the finite sequences. Its transpose-conjugate also maps finite sequences to finite sequences, so

\[
T=\begin{pmatrix}0&M^*\\M&0\end{pmatrix}
\]

is a symmetric operator on the algebraic finite core of the direct-sum Hilbert space.

For the exponential curve \(x_i(t)=e^{-\lambda_i t}\), however, the coordinatewise evaluation gives \((Bx(t))_n=y_n(t)\to g(t)\), with \(g(1)\ne0\). Therefore

\[
(Mx(t))_n=2^{(n-1)/2}\bigl(y_n(t)-2y_{n+1}(t)\bigr)
\]

is not square summable at \(t=1\), or wherever \(g(t)\ne0\). The weighted input can have well-defined scalar row pairings without belonging to the operator domain required for the Hilbert norm calculation.

If one wants the bare input vector to be unambiguously square summable regardless of spectral density, choose positive factors \(f_i\in\ell^2\), replace the input coordinates by \(f_i e^{-\lambda_i t}\), and replace column \(i\) of \(M\) by \(f_i^{-1}\) times that column. Each column remains a finite vector. This gives a concrete abstract model in which ordinary pair-state norm convergence does not control the action of an additional symmetric operator. It is still an operator-domain model, not a conformal field theory.

## CFT realization boundary

For the six-point induction, a coefficient matrix has the special form

\[
A_{ij}=B\bigl(O_i(z)\varphi(w),O_j(z)\varphi(w)\bigr)
\]

with the appropriate OPE coefficients and finite descendant groups absorbed into the local fields. The matrix construction can reproduce positivity of this one numerical Gram matrix. Its exponents can be arranged to satisfy local finiteness and lower bounds on primary dimensions. Neither fact constructs the required CFT data.

The missing requirements are specific:

* The entries must arise as evaluations of conformally covariant four-point functions for all insertion positions, with the correct tensor and descendant dependence.
* The three-point constants generating the OPE must obey their common permutation and adjoint relations across all field triples.
* Every channel of every four-point function must agree, including channels not used in the single contraction that produced \(A\).
* The same data must extend to one complete real-analytic hierarchy satisfying the exact single-pair OPE with every spectator word.

The symmetric block-operator realization addresses only an adjoint relation on an abstract core. It establishes none of the spacetime covariance or crossing requirements above. In particular it is not valid to assign its negative iterated kernel as a six-point function while retaining unrelated lower-point CFT data: [complete-hierarchy uniqueness](counterexample-route.md) excludes such an independent modification.

The [CFT consistency route](cft-specific-route.md) develops further consequences of exact spectator consistency, including all-point decoupling of low-point null relations. The strictly positive perturbation above shows why any successful exclusion of the present mechanism must use quantitative or functional consistency beyond the existence of finite null vectors alone.

## Outcome

The abstract construction identifies a real infinite-dimensional obstruction to the proposed general seed lemma. It also explains why ordinary positive one-operator modules, a symmetric finite-core operator, and pointwise scalar convergence do not automatically justify a positive norm for a product state. Whether conformal crossing and the complete all-point OPE prevent this obstruction remains unresolved; no complete admissible CFT hierarchy has been supplied.
