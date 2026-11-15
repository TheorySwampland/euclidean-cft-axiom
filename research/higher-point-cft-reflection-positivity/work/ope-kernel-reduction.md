# OPE kernel reduction

Status: exploratory reduction, 2026-11-15. This note isolates a sufficient analytic lemma; it does not prove that lemma or the fixed proposition.

## Target

The authoritative problem is [Physics Atlas #108](../input/108-higher-point-cft-reflection-positivity.md), with precisely the axioms of [Kravchuk–Qiao–Rychkov, Section 2.3](../input/arxiv-2104.02090v2/source/paper2.tex). Section 3 supplies positivity on arbitrary finite sums of words of length at most two. The first unknown induction step is length three.

Suppose positivity is already established on every finite sum of words of length at most \(N-1\), including arbitrary field labels, components and descendants. No positive space of length-\(N\) words is assumed.

## Pair contraction

Choose a primary word \(a\) of length \(N\), a center \(z_a\) in the negative half-space, two fixed displacement vectors \(u_{a,1},u_{a,2}\), and fixed spectator positions. Put its first two points at

\[
x_{a,1}(t)=z_a+t u_{a,1},\qquad
x_{a,2}(t)=z_a+t u_{a,2}.
\]

Choose the geometry so that a ball about \(z_a\) contains these two points and no spectator or reflected point for all \(0<t<R_a\). This can be done on an open set of close-pair configurations with a strict distance margin. Finite collections of such words admit a common smaller positive \(R\).

Multiply the word by the positive scalar \(t^{\Delta_{a,1}+\Delta_{a,2}}\). Homogeneity of the primary OPE then gives the formal expansion

\[
\widetilde W_a(t)=\sum_{i}t^{E_i}V_{a,i},
\qquad E_i=\Delta_{k_i}+n_i.
\]

Here \(i=(k_i,n_i)\) is exactly a primary-and-level group in the source axiom. Each \(V_{a,i}\) is a **finite** linear combination of words of length \(N-1\), obtained by summing tensor structures, components and multiindices of level \(n_i\) before taking an absolute value. Its coefficients depend on the fixed displacements. The spectrum assumption makes every bounded energy range finite. Degenerate energies may be combined in finite groups; this does not strengthen the absolute-convergence assumption.

Define

\[
A_{bi,aj}=B(V_{b,i},V_{a,j}).
\]

By the induction hypothesis, every finite principal submatrix of \(A\) is Hermitian positive semidefinite. This assertion uses only shorter words.

## What the stated OPE actually supplies

For the reflected kernel of the contracted words,

\[
K_{ba}(s,t)=B(\widetilde W_b(s),\widetilde W_a(t)),
\]

the literal single-pair axiom supplies iterated expansions

\[
\begin{aligned}
K_{ba}(s,t)&=\sum_i s^{E_i}h_{bi,a}(t),\\
h_{bi,a}(t)&=\sum_j A_{bi,aj}t^{E_j},
\end{aligned}
\]

and the reverse expansion. The inner sum converges absolutely for each fixed \(i\); the outer sum of the already evaluated inner sums converges absolutely. These statements hold throughout a real open rectangle \(0<s,t<R\), because the two pair-contraction balls are separated. They do **not** assert

\[
\sum_{i,j}|A_{bi,aj}|s^{E_i}t^{E_j}<\infty.
\]

The kernel is jointly real analytic at every positive \(s,t\) in this rectangle by the original correlator regularity. [All-point hermiticity](counterexample-route.md) follows by the same pair-OPE induction and analytic uniqueness, so Hermiticity is also available without positivity. The kernel need not be analytic at the excluded collision boundary \(s=0\) or \(t=0\). The formal states above are a notation for these scalar statements, not Hilbert-space vectors.

## Sufficient analytic lemma

A useful candidate lemma is the following finite-label version.

> Let \(A_{bi,aj}\) have positive semidefinite finite principal submatrices and let the nonnegative real exponents \(E_i\) be locally finite. Suppose the two iterated generalized power expansions displayed above converge absolutely at each stage on a full positive rectangle and give a jointly real-analytic Hermitian kernel. Then this matrix-valued kernel is positive semidefinite, or at least has a nonempty open region on which it is a positive kernel.

The scalar version alone is insufficient for the original mixed-word requirement unless it is proved in a way that extends to finitely many labels. Positive values \(K(t,t)\geq0\) alone are also insufficient: the conclusion must concern all finite Gram matrices with independently chosen \(t\)'s and labels.

[The operator route](operator-route.md) records why an isolated iterated-sum argument fails. The new content in this candidate lemma is the open rectangle of OPE convergence together with analyticity. [The Dirichlet route](dirichlet-seed.md) investigates whether this additional content is enough.

## From a seed to the full test domain

[The analytic route](analytic-route.md) proves a propagation statement for real-analytic kernels. To apply it to CFT, the seed must be positive jointly across the relevant finite collection of field tuples, rather than separately in each tuple sector. A convenient common parameter manifold is the product of their ordered negative-time configuration domains; the resulting kernel is matrix valued. Equivalently, add finite-dimensional coefficient variables to obtain a scalar kernel. These domains are connected, and all mixed correlators are analytic because the reflected and unreflected sides are separated.

An open seed in the **full configuration variables**, with arbitrary finite labels, would therefore extend to the entire ordered configuration domain. Establishing a seed only on a single curve of contractions does not by itself supply that hypothesis. One can instead seek the candidate lemma uniformly as the fixed centers, displacement directions and spectators vary, or prove a matrix-valued continuation statement along a suitable parameter family. This point remains part of the reduction to finish.

Shorter words can be included by padding with identity insertions at distinct negative-time points, after which all word lengths equal \(N\). Identity insertions do not change their correlators. After primary point-word positivity is obtained, descendants follow by finite differences of insertion coordinates and continuity of the appropriate derivatives. Finally, compactly supported smearing follows by finite Riemann sums and continuity on the separated compact support. These operations preserve arbitrary finite mixed sums; no limit in word length is taken.

## Remaining gap

The candidate generalized-power-series lemma has not been proved. In particular, neither ordinary Hartogs analyticity nor boundedness of individual correlators can simply be substituted for it: the axioms initially give extensions in one complex contraction variable while the other is real, and give no uniform bound over exchanged primaries. The collision boundary and arbitrary noninteger spectrum must be treated explicitly.

The subsequent examples in [the analytic route](analytic-route.md) and [the tube route](tube-route.md) show that even a positive real kernel satisfying these abstract hypotheses may lack every ungrouped double-absolute convergence region and every product of far-right logarithmic half-planes. Those stronger conclusions must not replace the requested positivity conclusion.
