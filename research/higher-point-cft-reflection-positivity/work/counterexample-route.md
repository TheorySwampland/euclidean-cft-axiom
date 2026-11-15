# Counterexample route

Status: exploration, 2026-11-15. No admissible counterexample has been constructed. The results below eliminate several simple construction strategies and identify where an infinite-dimensional obstruction would have to enter.

The later [canonical common-algebra model](canonical-algebra-model.md) realizes the abstract discontinuous-completion mechanism with one associative ambient product, all common four-point identities, and absolute canonical pair expansions against every finite word. Its formal zero-dimensional conformal realization has infinite multiplicity, so it does not satisfy the fixed CFT class. This sharpens the infinite-dimensional possibility discussed below without changing the unresolved status.

## Source boundary

The target is the [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), with the exact all-point axiom system in [Kravchuk–Qiao–Rychkov, Section 2.3](../input/arxiv-2104.02090v2/source/paper2.tex). The all-point hierarchy, finite spectral multiplicity below every energy, real analyticity, and exact single-pair OPE equality are essential. An abstract nonpositive completion or a modified six-point function alone is insufficient.

## Uniqueness of the complete hierarchy

**Claim.** Fix the field space, conformal representations, two-point and three-point functions, and OPE differential coefficients with their prescribed summation grouping. There is at most one complete real-analytic correlator hierarchy satisfying the single-pair OPE axiom.

**Proof.** Let \(G\) and \(\widetilde G\) be two such hierarchies. Induct on the number \(n\) of insertions; the initial orders agree by assumption. Choose a nonempty open set of configurations where the first two insertions lie in a ball strictly excluding all remaining insertions. The single-pair OPE expresses either \(n\)-point function on this set as the prescribed absolutely convergent sum of derivatives of \((n-1)\)-point functions. Every term agrees by induction, so the two sums agree. The configuration space of \(n\) labeled distinct points in \(\mathbb R^d\) is connected for \(d\ge2\). The identity theorem for real-analytic functions therefore extends equality to the entire configuration space. Apply the argument component by component and then differentiate to include descendant fields. No double-series interchange is needed. \(\square\)

This excludes an independent deformation first appearing at six points, including a correction flat at pairwise collisions. The OPE is an exact equality on an open set, so even a flat correction would vanish there and hence everywhere. A counterexample must modify the low-point CFT data or their infinite-sum realization, not merely append a higher-point defect to a fixed admissible hierarchy.

The formulation fixes the differential coefficients explicitly because the source mentions ambiguity in short conformal representations. Once null fields decouple, changing coefficients by null terms has no effect; see the next section.

## All-point hermiticity

The same induction propagates the source's two- and three-point hermiticity to every separated-point correlator. Define the reflected-conjugate hierarchy by

\[
G^\sharp(\varphi_1(x_1),\ldots,\varphi_n(x_n))
=\overline{G(\varphi_n^\dagger(\theta x_n),\ldots,
\varphi_1^\dagger(\theta x_1))}.
\]

The low-point hermiticity identities make \(G^\sharp=G\) at the initial orders. The OPE coefficients and differential operators transform compatibly with the involution; the source derives this compatibility in Section 3.1, equations labeled OPEkernelDagger and OPEcoeff:conjugation, using only low-point hermiticity. Complex conjugation respects the prescribed finite grouping and absolute scalar convergence. Consequently \(G^\sharp\) satisfies the same pair-OPE relations as \(G\). On a pair-close open set, equality at order \(n-1\) implies equality term by term at order \(n\). Analyticity extends that equality to all configurations. Descendant identities then follow by differentiation with the specified reflected-derivative convention.

Thus the mixed reflected kernels in the analytic reduction are Hermitian under the fixed axioms; Hermiticity is not being added as an all-point assumption. This argument still establishes no positivity.

## Propagation of a decoupled field

**Claim.** Suppose a local field \(N\) has vanishing correlators with zero, one, or two other local fields. Then every separated-point correlator containing \(N\) vanishes under the same all-point OPE and analyticity axioms.

**Proof.** Induct on the total insertion count. At a higher count, fuse a pair of fields different from \(N\), on a nonempty open set where their OPE ball excludes \(N\) and all other insertions. Each resulting lower-point correlator still contains \(N\) and vanishes by induction, as do its derivatives. The OPE gives zero on the open set; real analyticity and connectedness give zero everywhere. \(\square\)

There is a useful conditional application to null descendants. The low-point reflection positivity established in source Section 3 applies to finite sums of one- and two-insertion words. Within that positive form, a zero-norm one-insertion word is orthogonal to every two-insertion word by the elementary Cauchy–Schwarz inequality. Thus the relevant three-point functions vanish on a reflected configuration domain, and analyticity extends the vanishing. Whenever a local null relation has been identified in this way, the preceding claim propagates it to all insertion counts. A proposed counterexample cannot simply activate that already-decoupled null relation at six points.

This paragraph does not assume a positive completion for arbitrary words: it uses only the established low-point form and then the exact OPE.

## Finite algebra mechanism

A finite auxiliary algebra does not supply the missing negativity if its multiplication is closed and its two-point form is positive. More generally, suppose a unital associative \(*\)-algebra \(A\) has a functional \(\omega\) with

\[
\omega(a^*a)\ge0\qquad(a\in A).
\]

If every product defining a word is an element of \(A\), the norm of any finite mixed sum of words is simply \(\omega(p^*p)\ge0\), where \(p\in A\) is their sum. Tensoring a positive CFT with such an auxiliary factor preserves this conclusion. A finite signed mixture that exposes its sector idempotents as local fields has the opposite problem: a negative sector weight is already a negative two-point norm for its idempotent.

Therefore an auxiliary-algebra counterexample would need products that leave the algebraic positive domain and an extension of the pairing that is discontinuous there. The finite spectral multiplicity condition also rules out an unrestricted infinite family of dimension-zero auxiliary fields. These observations do not exclude every infinite construction, but identify requirements that elementary signed-mixture and topological-factor attempts do not meet.

## Numerical double-series obstruction and its limitation

The abstract summation obstruction was found independently by several exploration routes. It is included here only to explain why it is not yet a CFT construction; the operator route develops the functional-analytic lesson.

For \(n\ge1\), define the tridiagonal matrix

\[
A_{11}=1,\qquad A_{nn}=3\,2^{n-1}\ (n\ge2),\qquad
A_{n,n+1}=A_{n+1,n}=-2^n.
\]

For every finitely supported sequence \(x\),

\[
x^*Ax=\sum_{n\ge1}2^n|x_n-x_{n+1}|^2-|x_1|^2\ge0.
\]

Indeed, \(x_1=\sum_{n\ge1}(x_n-x_{n+1})\) and weighted Cauchy–Schwarz applies with \(\sum_{n\ge1}2^{-n}=1\). Every row has finite support. Its row sum is \(-1\) in the first row and zero in every other row, so both iterated double sums equal \(-1\), with absolute outer convergence. In contrast, the square cutoff sum is \(2^N-1\).

Introduce radial weights. Direct summation in \(|st|<1/2\) gives

\[
F(s,t)=\sum_{i,j\ge1}A_{ij}s^it^j
=\frac{st(1-2s)(1-2t)}{1-2st}.
\]

The rational continuation has \(F(1,1)=-1\), but there is a genuine pole on the diagonal at \(s=t=1/\sqrt2\). Moreover, for a generic fixed \(t\) near \(1\), the outer power series fails to converge near \(s=1\). Exact cancellation at the isolated endpoint \((1,1)\) hides the divergence of its neighborhood. Consequently this example does not reproduce the all-configuration OPE and real-analytic regularity required by the CFT problem.

A relevant primary result is [Neeb–Ólafsson, *Reflection Positivity and Conformal Symmetry*, arXiv:1206.2039, Appendix A, Theorem A.1](https://arxiv.org/abs/1206.2039). It propagates positivity of a holomorphic kernel from an open subset, or a suitable totally real subset, on a connected complex manifold. The analytic route is investigating how a real-analytic version applies to CFT configuration kernels. If the needed local positivity can be established, an analytic counterexample cannot simply cross into a negative region without violating one of the continuation hypotheses.

## Remaining possibility

The surviving negative route would require an infinite set of conformal representations and three-point data whose associated exact, analytic all-point hierarchy exists, while finite positive primary-module approximations converge only in context-dependent scalar pairings and fail to preserve the reflected form. Neither the Jacobi matrix nor a signed auxiliary algebra realizes all these requirements. No candidate complete hierarchy has been found.

The most useful next discrimination is whether the open radial parameter domain of the OPE forces some nonempty simultaneous-convergence region. Together with analytic propagation, that could exclude the entire discontinuous-completion mechanism. Merely proving or disproving positivity for a fixed numerical double series cannot answer this stronger question.
