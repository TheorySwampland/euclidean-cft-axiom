# Moment-family obstruction

Status: research derivation, 2026-11-15; not independently reviewed. This is a no-go result for a specific Gaussian auxiliary-variable construction, not a proof of the fixed CFT proposition. The authoritative input is [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md); Section 2.3 of [the locked source](../input/arxiv-2104.02090v2/source/paper2.tex) supplies the relevant positivity, spectrum and OPE conditions. No external theorem about the moment problem is needed below.

## Model

Let \(\psi\) be a scalar generalized free field of dimension \(\Delta\geq(d-2)/2\), with its usual reflection-positive Gaussian covariance \(C\). Let \(v\) be a formal real auxiliary variable of dimension zero, and let \(\ell:\mathbb R[v]\to\mathbb R\) be a normalized linear functional, not initially positive. Define a random-variance hierarchy formally by replacing every Gaussian contraction by \(vC\), then applying \(\ell\). Thus

\[
G_{2n}(x_1,\ldots,x_{2n})=m_n\sum_{\pi\in\operatorname{Pair}(2n)}\prod_{(i,j)\in\pi}C(x_i,x_j),
\qquad m_n=\ell(v^n),
\]

and odd correlators vanish. A signed measure \(d\mu(v)\) with moments \(m_n\), if one exists, is just one presentation of this algebraic model.

The assertion below concerns the **complete Wick and auxiliary closure** of this construction. It includes the dimension-zero fields \(v^r\), the dimension-\(\Delta\) fields \(v^r\phi\), and the ordinary finite Wick composites and their derivatives. Algebraic relations and zero-norm quotients may identify some of these fields. Such closure is forced by the literal sectorwise Wick OPE unless the auxiliary coefficients are already identified in the quotient: contracting a pair of \(\phi\)'s produces \(v\mathbf1\), and further contractions and products produce its powers. This assertion does not cover a differently defined hierarchy merely sharing the displayed fundamental-field moments while implementing its OPE through another field system.

## Positivity forced by the local fields

For polynomials \(p,q\), the two-point functions of the two primary families have coefficients

\[
\langle p(v)q(v)\rangle=\ell(pq),
\qquad
\langle p(v)\phi(x)\,q(v)\phi(y)\rangle=\ell(vpq)C(x,y).
\]

Consequently, positivity of the local primary two-point forms requires

\[
\ell(|p(v)|^2)\geq0,
\qquad
\ell(v|p(v)|^2)\geq0
\tag{1}
\]

for every complex polynomial \(p\). These are the ordinary and shifted Hankel positivity conditions

\[
(m_{r+s})_{r,s\geq0}\succeq0,
\qquad
(m_{r+s+1})_{r,s\geq0}\succeq0
\]

on all finite principal matrices. No assumption about a measure has been used.

For every integer \(k\geq0\), (1) also gives

\[
\ell(v^k|p(v)|^2)\geq0.
\tag{2}
\]

For even \(k\), apply the first inequality in (1) to \(v^{k/2}p\); for odd \(k\), apply the second one to \(v^{(k-1)/2}p\).

## Every finite Gram test is positive

Consider a finite collection of smeared words in the Wick closure. Expand each word into Gaussian chaos using only contractions among the fields on its own side of the reflection plane. A finite Wick word has finitely many chaos degrees. At a fixed chaos degree \(k\), each coefficient is a finite polynomial in \(v\), with coefficients in the ordinary Gaussian \(k\)-particle Hilbert space. Write the resulting vector-valued polynomial as

\[
P_k(v)=\sum_{r=0}^{R_k}v^r u_{k,r}.
\]

The reflected pairing between the two degree-\(k\) parts contributes

\[
B_k=\sum_{r,s=0}^{R_k}m_{k+r+s}\langle u_{k,r},u_{k,s}\rangle.
\tag{3}
\]

The matrix \((m_{k+r+s})\) is positive semidefinite by (2). The matrix \((\langle u_{k,r},u_{k,s}\rangle)\) is a Hilbert-space Gram matrix. Their contraction in (3) is nonnegative: factor the finite moment matrix as \(M=R^*R\) and rewrite (3) as a sum of squared Hilbert-space norms. Summing over the finitely many chaos degrees proves the complete reflection-positivity inequality for these finite words.

Smearing and descendants do not alter this argument: they alter the vectors \(u_{k,r}\), while leaving the auxiliary-polynomial and chaos sums finite. The Gaussian covariance is used here through its established Hilbert-space positivity, so this is a sufficient-model theorem rather than an inference of Gaussian positivity from the target weak axioms.

In particular, allowing an indefinite signed measure, an indeterminate moment sequence, or an unbounded auxiliary multiplication operator does not help within this construction. Every finite Gram test depends on finitely many polynomial moments, and (1) already forces its sign. A non-polynomial extension of the auxiliary functional is irrelevant unless the actual field space or correlator rule is changed.

## Local finiteness is an additional obstruction

The model above was already positive without using local finiteness of the spectrum. If it is also to satisfy the source's local finiteness, the quotient of the span of \(1,v,v^2,\ldots\) in the dimension-zero sector must be finite-dimensional.

This implies a particularly concrete positive realization. Let

\[
\mathcal N=\{p:\ell(|p|^2)=0\}.
\]

Cauchy–Schwarz for the first form in (1) shows that \(\mathcal N\) is an ideal: if \(p\in\mathcal N\), then

\[
\ell(|vp|^2)=\ell\bigl(\overline p\,v^2p\bigr)=0.
\]

On the finite-dimensional positive quotient \(\mathbb C[v]/\mathcal N\), multiplication by \(v\) is therefore a well-defined self-adjoint operator \(T\). The second form in (1) says \(T\geq0\). By finite-dimensional spectral decomposition,

\[
m_n=\langle1,T^n1\rangle=\sum_{a=1}^{N}w_a\lambda_a^n,
\qquad w_a\geq0,\quad \lambda_a\geq0,\quad \sum_aw_a=1.
\]

Thus the moment hierarchy is precisely a finite positive mixture of ordinary generalized free fields with nonnegative variances. This conclusion is a direct finite-dimensional argument and does not require a moment-representation theorem.

## Boundary for more general mixture

The same elementary issue appears when one tensors an existing positive CFT with an honest commutative auxiliary algebra \(A\): all fields \(a\otimes\mathbf1\) have dimension zero. If the field system contains that full algebra, local primary positivity says \(\ell(a^*a)\geq0\), and finite words are already positive in the algebraic tensor product of the base positive form and \(\ell\). Infinite-dimensional \(A\) additionally violates the target spectral multiplicity bound unless its local quotient is finite-dimensional.

A proposed model that assigns larger dimensions to \(v^r\) in order to hide the multiplicity no longer has the stated auxiliary-variable OPE. The identity contraction produces dimension zero, and conformal covariance fixes that homogeneity. Multiplying a primary of dimension \(\Delta\) by an auxiliary scalar coefficient cannot change its scaling dimension to a chosen \(\Delta_r\).

There is still an unresolved possibility outside this no-go result: a hierarchy in which products at separated points require genuinely infinite primary expansions and the auxiliary completion is not an honest algebraic tensor factor. The abstract counterexample's lost boundary term requires precisely such an infinite completion. The finite Gaussian chaos calculation above supplies no control of that case.
