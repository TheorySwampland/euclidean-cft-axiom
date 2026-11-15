# Positivity from a finite Gaussian prefix

Status: a restricted consequence of the exact weak axioms, obtained on 2026-11-15; not independently reviewed. Gaussian elementary correlators through order \(2m\) force the entire local Gaussian Wick-jet space through particle degree \(m\), not only the scalar powers. Its pair OPE is Gaussian whenever the input degrees sum to at most \(m\). The separated-pair replacement theorem then gives positivity for two specified groups of insertions, including every pure elementary word of length at most \(2m\). The general CFT positivity proposition remains unresolved. The subsequent [Gaussian rigidity theorem](gaussian-rigidity.md) extends an exact generalized-free self-four-point function to the full scalar hierarchy, so the finite-prefix construction here then applies at every degree.

## Hypothesis and result

Let \(\phi\) be a normalized real scalar primary with \(\Delta\geq(d-2)/2>0\). Assume that all its elementary correlators through order \(2m\), including the odd ones, are Gaussian. Here \(m\geq1\) is fixed; no higher elementary correlator is prescribed.

Write \(\mathcal F_{\leq m}^{\rm alg}\) for the algebraic finite-energy subspace of particle degrees at most \(m\) in the ordinary positive generalized-free Fock model of \(\phi\). Its local vectors are finite combinations of the Wick jets

\[
:\partial^{\alpha_1}\phi\cdots\partial^{\alpha_j}\phi:,
\qquad 0\leq j\leq m.
\tag{1}
\]

The Gaussian null relations, if any, are quotiented out. A field has degree at most \(p\) when its Gaussian state lies in particle degrees \(0,\ldots,p\). Derivatives do not change this degree.

**Local closure.** There is an isometric conformal-module embedding

\[
I:\mathcal F_{\leq m}^{\rm alg}\longrightarrow\mathcal D,
\tag{2}
\]

into the original finite local-field space. Its fields obey the usual finite recursive Wick point-splitting identities inside every correlator. Their mixed correlators are Gaussian whenever the total elementary degree is at most \(2m\). If two such fields have degrees bounded by \(p,q\) with \(p+q\leq m\), their actual pair state and every canonical finite-energy OPE coefficient agree with the embedded Gaussian pair state. No extra orthogonal primary family couples to that pair.

**Positivity.** Consider words whose insertions can be partitioned into at most two groups. Each group is either:

* A single arbitrary local CFT field; or
* Fields in the image of (2), with the sum of their degree bounds at most \(m\).

Every finite mixed Gram matrix on this family is positive semidefinite. The statement includes arbitrary components, descendants, the empty word, and the compact smearings of the fixed proposition.

In particular, it includes all pure-\(\phi\) words of length at most \(2m\), and all words consisting of one arbitrary primary \(A\) and at most \(m\) elementary \(\phi\)'s. These families are positive jointly with the other words in the statement.

The partition condition is literal. For general composite degrees, a total degree at most \(2m\) need not permit a partition into two groups each of degree at most \(m\). No positivity claim based on total degree alone is made in that situation.

## Construction of every Wick jet

The scalar-power construction is [the finite-prefix theorem](wick-prefix-closure.md). The same positive-pair argument allows derivatives and a general already-constructed Wick monomial at the fixed fusion center.

Suppose

\[
A(y)=:\partial^{\alpha_1}\phi(y)\cdots
\partial^{\alpha_{j-1}}\phi(y):
\tag{3}
\]

has been constructed, together with all lower-degree jets. Fuse it with \(\partial^\beta\phi(y+z)\). Subtract the finite contraction expression

\[
\sum_{i=1}^{j-1}
\partial_x^\beta\partial_y^{\alpha_i}C(x,y)\big|_{x=y+z}
\,A_{\widehat i}(y),
\tag{4}
\]

where \(A_{\widehat i}\) is the monic product with its \(i\)-th factor omitted. Thus every field in (4) has degree \(j-2\) and is already available. The derivatives in the contraction are taken in its two independent arguments before setting \(x=y+z\).

The augmented Gram kernel of this pair and the finitely many subtraction fields uses at most \(2j\leq2m\) elementary constituents. By the inductively valid point-splitting identities, that kernel is exactly Gaussian. Low-point positivity identifies its pair Hilbert space isometrically with the comparison Gaussian space, including the specified subtraction vectors.

In that space the subtracted pair vector is

\[
a^\dagger(e^{z\cdot P}P^\beta v)w_A,
\qquad v=|\phi\rangle.
\tag{5}
\]

If \(A\) has energy \((j-1)\Delta+\sum_i|\alpha_i|\), then its energy-\(E_0+N\) coefficient in (5) is a homogeneous polynomial of degree \(N\), with

\[
E_0=j\Delta+\sum_i|\alpha_i|+|\beta|.
\tag{6}
\]

The pair isometry intertwines dilations, so the same statement holds for the actual finite-energy coefficients after (4) is subtracted. The input fields need not themselves be primary: at each fixed energy they are finite primary/descendant combinations, and [source-descendant convergence](descendant-convergence.md) permits their finite differentiated OPEs in the original grouping.

Contract with any fixed spectator word. Absolute single-pair OPE convergence gives an absolutely convergent homogeneous-polynomial series on a real source cube. Polynomial complexification and the cross argument used in [the scalar-prefix proof](wick-prefix-closure.md) make the subtracted expression jointly analytic through \(z=0\). Its constant coefficient is a finite local field of energy \(E_0\). Define it as

\[
:\partial^\beta\phi\,
\partial^{\alpha_1}\phi\cdots\partial^{\alpha_{j-1}}\phi:.
\tag{7}
\]

This definition is an all-point point-splitting identity. Induction constructs every monomial (1). Mixed correlators with total elementary degree at most \(2m\) are computed by a finite sequence of these identities and are Gaussian.

Any linear relation among the Gaussian jets therefore gives a zero local two-point norm for its constructed image. [Local null decoupling](cft-specific-route.md) makes it an identity in every correlator. Thus the construction is independent of monomial presentation and descends to an isometry (2). In particular, Bose symmetry and any shortened one-particle relations introduce no extra ambiguity.

The finite conformal Ward action also agrees with the Gaussian action. Apply it to each defining point-split expression before taking its regular coefficient. The covariance and differentiated covariance of the contraction \(C\) cancel the same finite contraction terms as in the Gaussian calculation. On the remaining normal product, each generator acts on its constituent jets by the ordinary one-particle rule. For instance, the translation action is the sum of the jet translations, and the special-conformal action at the fusion center is the sum of the one-particle lowering actions. Rotation and dilation actions likewise agree. These are finite local identities, so the map (2) intertwines the generators and identifies the Gaussian primary/descendant decompositions in the target field space.

## Pair closure within the degree bound

Let \(A,B\) be embedded homogeneous Wick fields with degree bounds \(p,q\), where \(p+q\leq m\). Their actual two-field vector \(u_{AB}\in\mathcal H\) exists by the source's low-point result. Its squared norm uses at most \(2(p+q)\leq2m\) elementary constituents, so it equals the Gaussian pair norm.

Every inner product of \(u_{AB}\) with an embedded finite-energy Wick state of degree at most \(p+q\) is also Gaussian: its total elementary degree is at most \(2(p+q)\). These embedded states are dense in the corresponding Gaussian Fock subspace. In the comparison theory, the pair vector belongs to that subspace, because its Wick contractions can only reduce particle degree.

Consequently the projection of \(u_{AB}\) onto the closed image of that Gaussian subspace is exactly the embedded Gaussian pair vector and already has the full norm of \(u_{AB}\). Positivity of \(\mathcal H\) forces the orthogonal remainder to vanish. This proves actual pair closure, rather than only agreement of a few selected three-point coefficients.

In particular, the accessible output-primary dimensions belong to

\[
\bigcup_{s=0}^{p+q}
\bigl(s\Delta+\mathbb Z_{\geq0}\bigr).
\tag{8}
\]

Some terms in this union are absent by particle parity or representation constraints; the displayed finite union is enough. Its distinct energies are uniformly separated after coincident fractional classes are merged. Every exact-energy output is a finite combination of embedded Gaussian fields of degree at most \(p+q\).

These conclusions are statements about the original canonical OPE. There is no need to perform an infinite rotation of a degenerate primary basis. One may work with finite exact-energy projections throughout, as permitted in [the separated-pair argument](pair-cover-positivity.md).

## Reduction of the specified word family

Assign each word one partition of the stated type. If both groups contain at most one insertion, the source's length-at-most-two theorem gives positivity.

Otherwise choose two insertions in a group of embedded Gaussian fields. Their degree bounds satisfy \(p+q\leq m\). Equation (8) makes this a separated pair. Every finite local output of its OPE has degree at most \(p+q\); substituting that output preserves the degree budget of the group while reducing the number of insertions by one. The other group is unaffected. Identity outputs simply remove an insertion.

Induct on the number of insertions, applying the replacement step of [pair-cover positivity](pair-cover-positivity.md) to any finite collection of the new words and the already established family. The separated-energy theorem supplies the legitimate two iterated expansions, including differentiated spectators after finite energy aggregation; no simultaneous OPE is assumed. The reduced words remain in the stated family, so the induction closes.

The replacement theorem propagates the resulting local positive kernel to arbitrary separated configurations by analyticity. Finite source differences give descendants, and Riemann approximation gives the compact smearings. This proves the full mixed statement, rather than only diagonal or pure-species tests.

For pure elementary words, each insertion has degree one. Any word of length at most \(2m\) can be partitioned into two groups of size at most \(m\). One arbitrary field can instead be kept as a singleton while the other group contains at most \(m\) elementary insertions. This proves the stated special cases.

## Earlier finite-prefix restriction

This section records what the finite-prefix argument alone established. The later [rigidity theorem](gaussian-rigidity.md) excludes the proposed first deviation below whenever \(n\geq3\), because its hypothesis then includes the exact generalized-free four-point function. A deviation already at the four-point function, \(n=2\), is outside that hypothesis.

Suppose the elementary hierarchy is Gaussian through order \(2n-2\), with a possible first deviation at order \(2n\). Set \(m=n-1\). The conclusion gives pure-\(\phi\) word positivity through length \(2n-2\), involving correlators through order \(4n-4\), and mixed positivity for \(A\phi^{n-1}\) with arbitrary local \(A\).

The original Gaussian hypothesis prescribed only correlators through \(2n-2\); the finite-prefix positivity conclusion constrained unspecified higher data without itself forcing the first deviation to vanish. For the exact contact ansatz, [the balanced-collision logarithm](wick-prefix-closure.md) supplied that additional contradiction. The later domain and spectral argument gives the general scalar-only rigidity result without requiring that logarithm.

At \(m=2\), the finite-prefix proof's pure elementary word bound is the previously established length-four consequence of a separated self-pair. Its further contribution is identification of the derivative-composite outputs and their pair closure through the chosen degree budget. Rigidity now supplies the Gaussian prefix at every degree from the exact self-four-point condition.
