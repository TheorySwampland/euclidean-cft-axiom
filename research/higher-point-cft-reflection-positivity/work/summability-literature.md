# Summability literature route

Status: scoped literature investigation, 2026-11-15. The closest direct theorem has a strictly stronger convergence hypothesis. The subsequent construction in [general-seed.md](general-seed.md) refutes the unrestricted scalar implication, so a theorem with exactly those weaker hypotheses cannot repair the route.

## Direct Dirichlet-kernel theorem

Chavan and Sahu, [*Quasi-Invariance of the Dirichlet Series Kernels, Analytic Symbols and Homogeneous Operators*, arXiv:2108.08096v3](https://arxiv.org/pdf/2108.08096v3), Theorem 2.3, identify positivity of a Dirichlet-series kernel with formal positivity of its coefficient matrix. Their Definition 2.1 requires regular convergence of the double series on a product of right half-planes. Lemma 1.4 then gives absolute convergence on a smaller such product. The direction from the coefficient matrix to the kernel uses square finite truncations explicitly.

Consequently this result does not justify replacing the current iterated sum by square truncations. It identifies a literature boundary rather than resolving it. The near-degenerate and complex-domain examples already recorded in this research unit prevent deriving that paper's hypotheses by a general shortcut.

## Bimeasure connection

Hannu Niemi, [*Stationary vector measures and positive definite translation invariant bimeasures*](https://www.acadsci.fi/mathematica/Vol04/vol04pp209-226.pdf), *Annales Academiae Scientiarum Fennicae*, Series A I Mathematics 4 (1978/1979), 209–226, Theorem 2.4, relates integration against a Hilbert-valued vector measure to integration against its associated bimeasure. For functions already in the vector measure's integrability domain, the resulting bilinear integral is their Hilbert inner product. This supplies a positivity-preserving integration mechanism, with membership in the integrability domain an explicit prerequisite.

Kari Ylinen's [*Representations of bimeasures*](https://geodesic.mathdoc.fr/articles/10.4064/sm-104-3-269-278/), *Studia Mathematica* 104 (1993), 269–278, studies spectral representations and bounded joint convergence. The abstract and bibliographic record were inspected; its detailed theorem has not been used here.

The missing input is not the algebraic existence of a positive form on finite spectral subsets. It is a compatible extension of that form to exponential test functions, with the extension equal to the given iterated sum. Neither the scalar inner row sum nor equality of the two iterated numerical sums establishes Hilbert-valued integrability by itself.

## Spectral distribution formulation

There is an unconditional construction that avoids requiring a globally bounded bimeasure. For locally finite exponents \(\lambda_i\), define

\[
T(\varphi)=\sum_{i,j}A_{ij}\varphi(\lambda_i,\lambda_j),
\qquad \varphi\in C_c^\infty(\mathbb R^2).
\]

Every compact support meets only finitely many points of the spectral grid, so \(T\) is a well-defined distribution. It is a positive kernel distribution:

\[
T(\overline f\otimes f)
=\sum_{i,j}\overline{f(\lambda_i)}A_{ij}f(\lambda_j)\geq0
\]

for every compactly supported smooth \(f\).

The desired kernel is an iterated Laplace transform of this distribution. If one could prove that its joint Laplace transform exists in a topology obtained by simultaneously approximating \(e^{-s\lambda}\) with compactly supported test functions, and that it equals the specified iterated transform, positivity would follow immediately. This is a precise sufficient lemma; it is not proved by the current axioms.

The usefulness of the distribution formulation is that nearby spectral points can cancel through derivatives. For example, a paired block contributes

\[
C_n^2(\delta_{\lambda_n}-\delta_{\lambda_n+\varepsilon_n})
\otimes
(\delta_{\lambda_n}-\delta_{\lambda_n+\varepsilon_n}),
\]

whose action on smooth tests is controlled by differences of the tests, even if the individual coefficients grow very rapidly. Thus the distribution topology can accommodate the cancellation that defeats diagonal-trace and ungrouped absolute-sum estimates.

## Hyperfunction caution

Chung, Chung and Kim, [*Positive definite hyperfunctions*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/49688AE542CF2E144CD761D4E36BDDB5/S0027763000005456a.pdf/positive_definite_hyperfunctions.pdf), *Nagoya Mathematical Journal* 140 (1995), 139–149, extend the Bochner–Schwartz representation principle using heat-equation regularization. Their notion is translation-positive definiteness, tested through convolution, and is formulated for an existing generalized function. The present \(T\) is a general two-variable covariance kernel rather than a translation-invariant one. Moreover, existence of a suitable transform remains to be established. The theorem therefore cannot be applied directly to infer the desired seed.

Similarly, Neeb's [*On Analytic Vectors for Unitary Representations of Infinite Dimensional Lie Groups*, arXiv:1002.4792v2](https://arxiv.org/pdf/1002.4792v2), concerns positive analytic functionals on enveloping algebras. It provides an integration theorem once the relevant analytic bounds and positivity of that functional are known; it does not supply those bounds from the current separate Dirichlet convergence.

## Subsequent answer

The focused generic question is now answered negatively by [general-seed.md](general-seed.md). Exact separate absolute Laplace convergence, a positive locally finite spectral kernel distribution, and even holomorphy on a full complex product do not ensure that the iterated transform is a positivity-preserving simultaneous transform. A CFT proof using this formulation would have to derive the required integrability or compatible extension from additional conformal and OPE consistency relations.
