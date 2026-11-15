# All-point consistency and amplification

Status: research derivation, 2026-11-15; not independently reviewed. The fixed CFT proposition remains unresolved. This note examines whether the universal quantifier over finite insertion counts can itself eliminate the completion defect. It gives a precise obstruction to elementary amplification arguments, a weakly convergent associative model, and a CFT identity-channel observation. Neither model is an admissible CFT counterexample.

The subsequent [canonical common-algebra construction](canonical-algebra-model.md) supplies the property missing from the weak model here: its pair expansions are genuine orthonormal Hilbert expansions, with absolute convergence against every finite word and one common symmetric three-point tensor. Pair words are positive but a triple is negative. Its formal zero-dimensional realization has infinite spectral multiplicity, so the locally finite CFT problem remains open.

## Source boundary

The target is [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), with authority fixed by [the input guide](../input/README.md). Section 2.3 of [the locked source](../input/arxiv-2104.02090v2/source/paper2.tex) requires the same primary and descendant OPE data in every correlator, with absolute convergence after the specified finite grouping. The source does not require bounds uniform in insertion number, a generating function for arbitrary field products, or norm convergence of repeated OPEs.

The abstract counterexamples in [the general seed construction](general-seed.md) and [the radial semigroup construction](semigroup-seed.md) already exclude an argument based only on positive coefficient matrices and scalar iterated convergence. The question here is whether associativity and access to every finite spectator word add a different mechanism.

## Finite-order amplification model

Let \(\nu\) be uniform probability measure on \([-1,1]\). On the unital commutative \(*\)-algebra \(A=\mathbb C[x]\), with \(x^*=x\), define

\[
\ell(p)=\frac{200\int_{-1}^{1}p(x)\,d\nu(x)-p(2)}{199}.
\tag{1}
\]

This is a normalized Hermitian functional. The moments \(G_n=\ell(x^n)\) constitute one complete associative moment hierarchy: regrouping or permuting factors does not change any moment. Every moment exists, and

\[
|\ell(x^n)|\leq \frac{201}{199}\,2^n.
\tag{2}
\]

In particular, the exponential generating function is entire:

\[
\ell(e^{tx})=\frac{200\,\sinh(t)/t-e^{2t}}{199},
\]

with the removable value used at \(t=0\).

Every mixed Gram matrix made from the words \(1,x,x^2\) is strictly positive. To verify this directly, an orthonormal basis of the degree-at-most-two polynomials in \(L^2(\nu)\) is

\[
1,\qquad \sqrt3\,x,\qquad \frac{\sqrt5}{2}(3x^2-1).
\]

Cauchy–Schwarz applied to the coefficients in this finite basis gives

\[
|p(2)|^2\leq
\left(1+3\cdot 2^2+\frac54(3\cdot 2^2-1)^2\right)
\int|p|^2\,d\nu
=\frac{657}{4}\int|p|^2\,d\nu
\]

for \(\deg p\leq2\). Consequently

\[
\ell(p^*p)\geq\frac{143}{796}\int|p|^2\,d\nu>0
\qquad(0\neq p,\ \deg p\leq2).
\tag{3}
\]

Nevertheless the three-factor word has negative norm:

\[
\ell((x^3)^*x^3)
=\ell(x^6)
=\frac{200/7-64}{199}
=-\frac{248}{1393}<0.
\tag{4}
\]

Thus associativity, a hierarchy at every finite order, positivity through two factors, and even exponential moment bounds do not yield a contradiction by taking sufficiently many copies of a negative word. All higher moments in this example are already consistently defined. This conclusion concerns the elementary amplification mechanism; it does not say that the exact CFT OPE conditions are insufficient.

The missing condition is concrete. If all monomials were declared local fields, \(x^3\) would immediately violate local two-point positivity. If only \(x\) is retained as a nontrivial local field, the model lacks complete local-field/OPE closure. There is no conformal spectrum or position-dependent OPE. This example therefore separates all-point associative existence from the CFT sewing condition without solving their combination.

## Universal spectator convergence model

A second construction shows that weak convergence against every finite word can coexist with a positive local subspace and negative full moments. Its finite grouping is not the source's spectral grouping.

Again let \(A=\mathbb C[x]\), choose \(a=2\) and \(0<c<1\), and put

\[
L(p)=\int p\,d\nu-cp(a),
\qquad B(q,p)=L(q^*p).
\]

Define the linear functional and designated local subspace

\[
\lambda(p)=p(a)-\int p\,d\nu,
\qquad V=\ker\lambda.
\tag{5}
\]

The identity belongs to \(V\). For every \(v\in V\),

\[
B(v,v)=\int|v|^2\,d\nu-c\left|\int v\,d\nu\right|^2
\geq(1-c)\int|v|^2\,d\nu.
\tag{6}
\]

Hence the local form is positive definite. The form on \(A\) is indefinite, since \(L(x^{2n})=1/(2n+1)-c\,2^{2n}<0\) for sufficiently large \(n\).

The subspace \(V\) is dense for the weak topology whose tests are all polynomial spectator pairings \(p\mapsto B(q,p)\). Here is an entirely algebraic proof that also gives absolute scalar expansions.

First, \(\lambda\) is not a finite linear combination of these test functionals. Such a combination is itself \(B(q,\cdot)\) for some polynomial \(q\), after the harmless conjugation of its coefficients. If it equalled \(\lambda\), one would have

\[
\int (\overline q+1)p\,d\nu
=(1+c\overline{q(a)})p(a)
\qquad(p\in A).
\tag{7}
\]

Taking \(p(x)=(x/2)^{2N}\) and sending \(N\) to infinity makes the left side tend to zero while \(p(a)=1\). Thus \(1+c\overline{q(a)}=0\). Equation (7) then implies \(q=-1\), by taking a polynomial test equal to the conjugate of \(\overline q+1\). This contradicts \(1-c\neq0\).

Let \(q_j=x^j\), \(j\geq0\). Finite-dimensional linear algebra now provides, for each \(N\), a polynomial \(r_N\) satisfying

\[
B(q_j,r_N)=0\quad(0\leq j\leq N),
\qquad \lambda(r_N)=1.
\]

For any target polynomial \(p\), set

\[
v_N=p-\lambda(p)r_N\in V.
\]

Then \(B(q_j,v_N)=B(q_j,p)\) whenever \(j\leq N\). With \(v_0=0\) and \(d_N=v_N-v_{N-1}\), adjusting the first index if necessary, every \(d_N\) belongs to \(V\), and

\[
p=\sum_{N\geq1}d_N
\tag{8}
\]

holds against every polynomial spectator. For each fixed spectator \(q\), the scalar terms \(B(q,d_N)\) are actually zero from some index onward. Thus every such scalar series converges absolutely. The same construction applies to any product and to every finite spectator word because all those words are polynomials.

This gives a full associative moment hierarchy with positive local form and universally absolutely convergent weak replacement expansions. A negative polynomial can even be represented by words of length at most two in the designated local fields. Indeed, for nonconstant real \(v\in V\),

\[
\lambda(v^2)=\left(\int v\,d\nu\right)^2-\int v^2\,d\nu<0,
\]

so the codimension-one space satisfies \(V+\mathbb C v^2=A\).

This last fact is a limitation, not a CFT counterexample: the source proves positivity through two insertions. The construction also has neither a conformal representation spectrum nor the canonical OPE coefficients or their prescribed grouping. It shows why arbitrary absolute scalar approximations, even with every finite word as a spectator, cannot be substituted for those conditions.

## Canonical coefficient constraint

There is a sharp distinction between (8) and a static canonical field expansion. Suppose \((e_i)\) is an orthonormal local-field basis for \(B\), and a pair product has an expansion

\[
ab=\sum_i c_i e_i
\tag{9}
\]

that is valid against every spectator, including each \(e_j\) and the word \(ab\). Pairing with \(e_j\) forces \(c_j=B(e_j,ab)\). Pairing with \(ab\) itself consequently gives

\[
B(ab,ab)=\sum_i c_i B(ab,e_i)=\sum_i|c_i|^2\geq0.
\tag{10}
\]

The arbitrary-block construction cannot satisfy (9) in this canonical basis. Replacing its weak expansion by a canonical orthonormal expansion would change the summability assertion.

The analogous low-point identification is available in the actual CFT problem. The first unresolved step is then multiplication of an authentic two-insertion Hilbert vector by a further field. All-point scalar pairings specify candidate matrix elements for this multiplication but do not immediately put the vector in the required positive operator domain. This is the point at which the argument returns to the domain and incoming-energy estimates in [the operator analysis](operator-route.md), [the multichannel criterion](multichannel-route.md), and [the conformal transition bound](conformal-bound.md).

## Identity-channel propagation of a negative test

There is also a direct CFT-specific reason that merely increasing the insertion count is not an amplification contradiction.

Assume for this paragraph a scalar field \(\psi\) whose normalized \(\psi^\dagger\psi\) OPE has the identity as its only dimension-zero contribution. This is an explicit channel qualification, as in [the CFT consistency note](cft-specific-route.md); it is not added to the fixed proposition.

Let \(W_1,\ldots,W_r\) be finitely many point words in the negative half-space, with all their insertion positions at positive distance from the origin. Set

\[
M_{ij}=B(W_i,W_j).
\]

Append \(\psi(x_\delta)\), \(x_\delta=(-\delta,\mathbf0)\), to each ket word, and its reflected adjoint to each bra word. Let \(M^{(\delta)}\) be the resulting Gram matrix. With the two-point normalization \(\langle\psi^\dagger(\delta)\psi(-\delta)\rangle=(2\delta)^{-2\Delta_\psi}\), the all-point single-pair OPE gives

\[
(2\delta)^{2\Delta_\psi}M^{(\delta)}_{ij}
\longrightarrow M_{ij}
\qquad(\delta\downarrow0).
\tag{11}
\]

To justify the limit, center the cross-plane \(\psi^\dagger\psi\) OPE at the origin. Every nonidentity grouped contribution, after the displayed normalization, is a constant times \(\delta^{\Delta_k+n}\) with \(\Delta_k+n>0\). Absolute convergence at one admissible \(\delta_0\) supplies a summable dominating sequence for \(0<\delta\leq\delta_0\). Dominated convergence therefore applies to the scalar grouped sum for each fixed pair \((i,j)\). Only finitely many pairs occur, so (11) is matrix-norm convergence.

If \(c^*Mc<0\), then

\[
c^*M^{(\delta)}c<0
\]

for all sufficiently small \(\delta\). Repeating the construction extends the negative Gram test to any prescribed larger finite insertion count, with successively smaller geometric scales. The required smallness may depend on all previously inserted fields and positions. No insertion-number-uniform estimate has been used or obtained.

This observation applies to a hypothetical negative smeared test as well. Its continuous separated-point kernel can first be approximated by a finite quadrature, producing a negative finite point-word Gram test. Conversely, a strict negative point-word test persists under sufficiently narrow smooth smearing, by continuity. These are finite approximations; no uniform OPE convergence under the original smearing integral is needed.

With additional dimension-zero sectors, the normalized limit in (11) inserts the finite central element \(a_\psi\) described in [the CFT consistency note](cft-specific-route.md), rather than necessarily the identity. The stated propagation result is restricted to the identity-leading channel. Inserting the identity field itself always preserves a negative test trivially.

Thus the identity channel transports a putative violation upward in insertion number. It does not turn it into a forbidden negative primary two-point norm. A proof based on repeated insertions would need an additional mechanism returning these growing words to a controlled local-field norm.

## Remaining issue

No contradiction follows merely from having arbitrarily many finite copies, all finite polynomial moments, or scalar convergence with every fixed finite spectator. The explicit models above make those limitations precise. They do not combine the exact canonical OPE data, positive conformal modules, four-point crossing, and the complete higher-point hierarchy in one construction.

The promising unresolved use of all-point consistency is therefore a quantitative one: show that the common associative OPE operations make multiplication continuous on the particular completed two-insertion states reached geometrically, or derive an equivalent bound on the incoming-energy dependence of the transition estimate. A finite-count amplification proof would need to produce this control from its added insertions; neither the signed moment model nor the identity-channel limit supplies it.
