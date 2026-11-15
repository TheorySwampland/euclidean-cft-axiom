# Analytic continuation route

Status: rigorous local-to-global reduction; the local positivity seed is not proved from the fixed axioms. Recorded 2026-11-15.

## Source and scope

The input remains exactly [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), with the grouped single-pair OPE of Kravchuk–Qiao–Rychkov, Section 2.3, and real analyticity away from collisions. The argument below adds no assumption to that proposition. Its conclusion is a reduction of the remaining task.

A primary-source holomorphic analogue of the lemma below is Neeb–Ólafsson, *Reflection Positivity and Conformal Symmetry*, Appendix A, Theorem A.1, printed page 41, [arXiv:1206.2039v2](https://arxiv.org/pdf/1206.2039v2#page=41). That theorem propagates positive definiteness of a globally sesquiholomorphic kernel from a nonempty open set on a connected complex manifold. The finite-dimensional real-analytic proof below is supplied explicitly, so no global product complexification is assumed for the CFT configuration domain.

## Propagation lemma

Let \(M\) be a connected finite-dimensional real-analytic manifold. Let \(K:M\times M\to\mathbb C\) be jointly real analytic. Suppose that \(K\) is a positive-semidefinite kernel on \(U\times U\) for some nonempty open \(U\subset M\). Then \(K\) is a positive-semidefinite kernel on all of \(M\times M\).

Hermiticity need not be an independent global assumption: the analytic identity \(K(x,y)=\overline{K(y,x)}\), true on \(U\times U\), extends to the connected product. No simple-connectedness hypothesis is needed.

### Proof

Fix an integer \(r\geq1\). For \(p=(p_1,\ldots,p_r)\in M^r\), form the infinite block jet matrix

\[
J(p)_{i\alpha,j\beta}
=\partial_x^\alpha\partial_y^\beta K(p_i,p_j).
\]

Positivity of all finite sections is independent of the real coordinate charts chosen, because changes of coordinates express every finite jet as a finite linear combination of jets in the previous charts.

Let \(D_r\subset M^r\) be the set on which every finite section of \(J(p)\) is positive semidefinite.

* \(U^r\subset D_r\). Every derivative evaluation is a limit of finite-difference evaluations supported in \(U\). A finite derivative Gram matrix is therefore a limit of positive-semidefinite Gram matrices.
* \(D_r\) is closed. Every fixed finite jet quadratic form is continuous in \(p\), and the nonnegative half-line is closed.
* \(D_r\) is open. Around \(p\in D_r\), choose coordinate neighborhoods so that the Taylor expansions of the finitely many kernels \(K(x_i,y_j)\) converge jointly and absolutely. Shrink those neighborhoods once if necessary. For arbitrary fixed derivative indices \(\alpha,\beta\),

    \[
    \partial_x^\alpha\partial_y^\beta
    K(p_i+h_i,p_j+h_j)
    =\sum_{\gamma,\delta}
    \frac{h_i^\gamma h_j^\delta}{\gamma!\delta!}
    \partial_x^{\alpha+\gamma}\partial_y^{\beta+\delta}
    K(p_i,p_j).
    \]

    For a finite quadratic form in the new jets, truncate each Taylor-expanded differential evaluation at the same finite order on its bra and ket occurrence. Each resulting quadratic form is a finite quadratic form in \(J(p)\), hence nonnegative. Joint absolute convergence permits the rectangular limit. This proves positivity of every finite new jet matrix throughout the chosen neighborhoods.

Since \(M^r\) is connected and \(D_r\) is nonempty, open, and closed, \(D_r=M^r\). Taking only zero-order jets proves the lemma.

## Mixed field and word version

There can be finitely many labels \(a\), with different connected configuration manifolds \(M_a\), and kernels \(K_{ab}:M_a\times M_b\to\mathbb C\). Assume joint real analyticity and positive semidefiniteness on the union of nonempty open sets \(U_a\subset M_a\), including all mixed-label Gram matrices. Then positivity propagates to the whole disjoint union.

To prove this, fix an arbitrary finite sequence of labels \(a_1,\ldots,a_r\), allowing repetition, and apply the preceding open-and-closed argument on the connected product \(M_{a_1}\times\cdots\times M_{a_r}\), using the appropriate block kernels. Separate positivity of each diagonal-label kernel is insufficient; the initial seed must already include mixed labels.

For the fixed CFT test, a field tuple is such a label, and \(M_a=\Omega^-_{|a|}\). These ordered domains are convex, hence connected. The mixed reflection kernel is jointly real analytic: same-side points are distinct by time ordering, and opposite-side points cannot collide. The empty word can be included as a singleton configuration component. Tensor components are extra labels. Once the primary/component kernel is positive, descendant insertions follow by the same finite-difference limit with the specified adjoint convention. Alternatively descendants may be retained among the labels from the outset.

Thus it suffices, for every finite collection of field tuples, to establish mixed pointwise positivity on one nonempty open configuration neighborhood for each tuple. Riemann sums on compact support then give the precise smeared Gram test. This reduction avoids any estimate uniform in insertion number; each finite label collection is treated separately.

## What the lemma does not prove

The source proves positivity for words of length at most two. An open neighborhood inside a two-insertion configuration space is not open inside a three-insertion configuration space. A coincident pair is outside the analytic domain. Therefore the low-point theorem cannot be propagated directly into the six-point milestone.

Likewise, positivity on collinear configurations alone does not supply the required open seed. Those configurations have positive codimension in the general configuration domain. The source theorem's totally real condition refers to a uniqueness submanifold of the appropriate complex dimension, and does not license continuation from an arbitrary lower-dimensional subset.

## Local OPE seed

Assume inductively that positivity is known for all words of length at most \(n-1\). Fuse a chosen close pair in each length-\(n\) word. Group the OPE terms exactly as required in the source, and contract the pair toward its center by a real factor \(r>0\). After removing the external homogeneous prefactor, the grouped contributions have weights \(r^{\lambda_i}\), where \(\lambda_i=\Delta_k+N\). Finite multiplicities can be kept inside a block.

The fused words have length \(n-1\), so their finite Gram matrix \(A=(A_{ij})\) is positive semidefinite. For a single reflection kernel, the weak axioms give iterated identities of the schematic form

\[
F(r,s)=\sum_i r^{\lambda_i}h_i(s),
\qquad
h_i(s)=\sum_j A_{ij}s^{\lambda_j},
\]

with the source's finite grouping, and absolute convergence at each permitted real pair \((r,s)\). Reflection-compatible geometries can be chosen with a fixed product interval \(0<r,s<R\), because both fusion centers remain separated from the reflection plane and the other insertions.

If one can show convergence of the Hilbert vector series \(\sum_i r^{\lambda_i}v_i\) on any nonempty interval, where \(A_{ij}=\langle v_i,v_j\rangle\), and equality of its Gram kernel with \(F\), the propagation lemma finishes the geometric extension. Suitable joint absolute convergence near the fusion corner is another sufficient route to a seed. These conditions are stronger than positivity, and neither implication has been established here.

For integer exponents, the fusion corner is an ordinary power-series point, suggesting a Hartogs/cross-theorem argument. General CFT scaling dimensions are not confined to an integer lattice. Passing to \(z=-\log r\) gives generalized Dirichlet series; the fusion corner becomes \(\operatorname{Re}z\to+\infty\), not an ordinary interior point. A proof must address this change rather than replace arbitrary dimensions by integers.

Separate complex continuations along the two radial variables do not immediately give a full product domain. In the logarithmic half-plane, the natural cross-theorem envelope of the positive real ray has a sector condition of the schematic form \(|\arg z|+|\arg w|<\pi/2\). The resulting joint holomorphy near finite positive real points is already compatible with the input real analyticity. Extracting arbitrary generalized Dirichlet coefficients by imaginary translations would require additional control outside that sector. This observation is a route diagnosis, not a no-go theorem.

## Excluded shortcut

A scalar analytic function nonnegative on one interval can become negative elsewhere. The propagation lemma is stronger because it starts with positivity of every finite Gram matrix, hence of all derivative jet matrices. A proof that checks only \(F(r,r)\geq0\) locally cannot invoke it.

At the opposite extreme, an abstract positive-semidefinite infinite matrix may have a negative absolutely iterated row/column sum. The other exploration route records an explicit Jacobi example. Consequently the finite positivity of \(A\) plus a numerical iterated-convergence statement at one \((r,s)\) is insufficient. The open radial dependence, exact OPE exponents, and collision-free analyticity must enter a successful seed proof.

## Near-degenerate exponent example

The local seed question should seek positivity, rather than require ungrouped Hilbert convergence or joint absolute convergence. The following exact abstract example distinguishes them. It is not an admissible CFT counterexample.

Let \((e_n)\) be an orthonormal sequence. Set

\[
\epsilon_n=e^{-3n^2},\qquad
\lambda_{n,+}=n,\quad \lambda_{n,-}=n+\epsilon_n,
\qquad
v_{n,+}=e^{n^2}e_n,\quad v_{n,-}=-e^{n^2}e_n.
\]

The energies form a discrete nonnegative set with finitely many entries in each bounded interval. The Gram matrix is a direct sum of positive-semidefinite blocks

\[
A_n=e^{2n^2}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]

Each row sum against \(s^{\lambda}\), for \(0<s<1\), has just two terms:

\[
h_{n,\pm}(s)=\pm e^{2n^2}s^n(1-s^{\epsilon_n}).
\]

Since \(0\leq1-s^{\epsilon_n}\leq\epsilon_n|\log s|\),

\[
\sum_{n,\sigma}r^{\lambda_{n,\sigma}}
|h_{n,\sigma}(s)|
\leq2|\log s|\sum_n e^{-n^2}(rs)^n<\infty.
\]

Thus both iterated scalar sums are absolutely convergent on the entire product \((0,1)^2\). Their common value is

\[
F(r,s)=\sum_n e^{2n^2}(rs)^n
(1-r^{\epsilon_n})(1-s^{\epsilon_n}).
\]

This kernel is jointly real analytic on \((0,1)^2\) and positive semidefinite: it is the Gram kernel of the normally convergent vector series

\[
\sum_n e^{n^2}r^n(1-r^{\epsilon_n})e_n.
\]

Nevertheless, the original ungrouped vector terms have norms \(e^{n^2}r^n\), which tend to infinity for every fixed \(r>0\). Ordering by energy and stopping between the two members of a pair therefore gives divergent Hilbert partial sums. The double scalar series is not jointly absolutely convergent either: its diagonal terms \(e^{2n^2}r^{2n}\) do not tend to zero.

This example shows that even full-product absolute iterated convergence plus analytic dependence and finite coefficient positivity does not imply the stronger simultaneous absolute convergence condition. Near-degenerate energy cancellations can preserve positive definiteness while invalidating the most direct convergence target. The literal CFT grouping and conformal representation constraints may impose additional structure, but discreteness alone does not impose a uniform energy gap.

## Next step

The remaining focused analytic question is whether a positive-semidefinite coefficient matrix, a discrete nonnegative generalized exponent set, absolute iterated convergence on a full product interval, and a jointly real-analytic summed kernel force a nonempty region of positive definiteness. A proof would combine with the propagation lemma and insertion-number induction. An abstract counterexample to that focused statement would identify precisely which further CFT structure must be used, but would not itself be a counterexample to the fixed proposition.
