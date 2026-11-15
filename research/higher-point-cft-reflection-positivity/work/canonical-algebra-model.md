# A common canonical algebra with a negative sixth moment

Status: a complete static common-OPE model, obtained on 2026-11-15; not independently reviewed. One real symmetric three-point tensor supplies every pair expansion; all four-point crossing identities hold; every single-pair expansion is absolutely convergent against every fixed finite spectator word. One- and two-field words have a positive Hilbert realization, and every higher word has square-summable one-field probe coefficients. Nevertheless a three-field word has negative norm. This is not an admissible CFT counterexample: the position-independent conformal realization has infinitely many dimension-zero fields and violates spectral local finiteness.

This strengthens the arbitrary-block model in [the all-point consistency note](allpoint-consistency.md) and the shared-tensor diagnostic in [the triple-channel note](triple-channel-boundary.md). Here the pair expansion is the actual orthonormal Hilbert expansion, and all correlators come from a single associative polynomial product and a single functional. No independently cloned channels or arbitrary coefficient blocks are used.

## Ambient functional

Let \(\mu(dq)=e^{-q}dq\) on \([0,\infty)\), so \(\int q^n\,d\mu=n!\). Put \(s=-30\), and use the three orthonormal polynomials

\[
L_0(q)=1,\qquad L_1(q)=1-q,\qquad
L_2(q)=1-2q+q^2/2.
\]

Their orthonormality follows directly from the first five factorial moments. Define

\[
h_0(q)=\sum_{j=0}^2L_j(s)L_j(q),\qquad
K=\|h_0\|_2^2=262083.
\tag{1}
\]

Thus \(\int h_0p\,d\mu=p(s)\) for every polynomial of degree at most two. Let \(\Pi_2\) be the \(L^2(\mu)\) projection onto these polynomials, and put

\[
t(q)=\frac{e^{q/2}\sin q}{1+q},\qquad
h=h_0+(1-\Pi_2)t.
\tag{2}
\]

Then \(h\) is real, \(\|h\|_2^2\leq K+1\), and

\[
L(p):=\int hp\,d\mu=p(s)
\quad\text{for }\deg p\leq2.
\tag{3}
\]

The norm estimate uses \(\|t\|_2^2=\int_0^\infty\sin^2q\,(1+q)^{-2}dq\leq1\). We will also use three elementary tail properties:

* \(h\) is unbounded above and below on open intervals arbitrarily far out.
* For every nonconstant polynomial \(p\), \(hp\notin L^2(\mu)\). After multiplication by \(e^{-q/2}\), the leading tail is \(p(q)\sin q/(1+q)\); subtracting a polynomial in (2) contributes only an exponentially decaying correction.
* The measure \((1+|h|)\mu\) has a finite exponential moment of every order less than \(1/2\).

Choose

\[
\lambda=\frac1{2(K+1)}=\frac1{524168},
\qquad
\omega(p)=\int p\,d\mu-\lambda p(s).
\tag{4}
\]

All polynomial moments exist. The vacuum value is \(\omega(1)=1-\lambda>0\), but

\[
\omega(q^6)=720-\lambda s^6
=-\frac{43949880}{65521}<0.
\tag{5}
\]

The field space below will be a carefully chosen subspace of the polynomial algebra; it will contain \(1,q\), but will not be closed under the polynomial product.

## Dense isotropic field space

On real polynomials define the symmetric form

\[
\mathfrak b(p,r)=L(pr)-p(s)r(s).
\tag{6}
\]

There exists a countable-dimensional real polynomial subspace \(\mathcal D\), containing \(1,q\), dense in \(L^2(\mu)\), such that

\[
\mathfrak b(\mathcal D,\mathcal D)=0.
\tag{7}
\]

Here is a construction with the needed density and sign controls.

### Linear constraint

For every finite-dimensional polynomial space \(V\), its \(\mathfrak b\)-orthogonal polynomial space

\[
V^{\perp_{\mathfrak b}}\cap\mathbb R[q]
\]

is dense in \(L^2(\mu)\). To prove this, it suffices to show that no nonzero linear combination of the functionals \(\mathfrak b(v,\cdot)\), \(v\in V\), is \(L^2(\mu)\)-bounded. If such a combination, corresponding to a nonzero polynomial \(v\), had a representing vector \(w\in L^2(\mu)\), then

\[
\int(hv-w)p\,d\mu=v(s)p(s)
\quad\text{for every polynomial }p.
\tag{8}
\]

Both sides define finite signed measures with an exponential moment around zero. Equality of all moments therefore gives equality of their Laplace transforms near zero, then of their Fourier transforms, and hence of the measures. Their supports lie in \([0,\infty)\) and at \(s<0\), respectively. Thus \(v(s)=0\) and \(w=hv\). A nonzero polynomial vanishing at \(s\) is nonconstant, contradicting the second tail property above.

For completeness, the finite-functional consequence is a graph-density argument. If the joint graph of \(p\mapsto(\mathfrak b(v_j,p))_j\) were not dense in \(L^2(\mu)\oplus\mathbb R^{\dim V}\), a nonzero vector in its orthogonal complement would give exactly a bounded linear combination excluded by (8). Joint graph density, followed by a finite-dimensional correction using fixed polynomial preimages of the constraint values, gives density of the exact common kernel.

### Small signed correction

On this common kernel the positive and negative values of \(\mathfrak b(p,p)/\|p\|_2^2\) are both unbounded. A useful slightly stronger construction also imposes \(p(s)=0\).

Use the weighted Hilbert space

\[
G=L^2((1+|h|)\mu).
\]

Polynomials are dense in \(G\), and the graph of polynomial evaluation at \(s\) is dense in \(G\oplus\mathbb R\). Both assertions follow from the same exponential-moment argument as (8): a putative orthogonal functional would identify a measure supported on \([0,\infty)\) with a multiple of \(\delta_s\).

Choose an interval where \(h>M>0\). There is a nonzero function \(f\in G\) supported in that interval with

\[
\int hvf\,d\mu=0\quad(v\in V).
\]

These are only finitely many continuous linear constraints on an infinite-dimensional function space. Approximate \((f,0)\) by polynomial graphs in \(G\oplus\mathbb R\), and impose these same linear constraints exactly by a finite-dimensional correction. The resulting polynomials satisfy \(p(s)=0\), \(\mathfrak b(v,p)=0\), and have

\[
\frac{\mathfrak b(p,p)}{\|p\|_2^2}
\]

arbitrarily close to a value at least \(M\). Continuity of the quadratic form in the \(G\) norm justifies this last step. An interval with \(h<-M\) gives the negative version. Since \(M\) is arbitrary, either sign of a prescribed finite quadratic value can be realized with an arbitrarily small \(L^2(\mu)\) norm.

### Induction

By (3), \(V_0=\operatorname{span}\{1,q\}\) is isotropic. Suppose \(V\) is a finite-dimensional isotropic polynomial space containing \(V_0\). For a target \(g\in L^2(\mu)\), choose \(p\in V^{\perp_{\mathfrak b}}\) close to \(g\), using the linear-constraint result. Apply the small-correction construction with the enlarged constraint space \(V+\mathbb Rp\). It gives \(u\) of arbitrarily small \(L^2\) norm, orthogonal to both \(V\) and \(p\) for \(\mathfrak b\), with

\[
\mathfrak b(u,u)=-\mathfrak b(p,p).
\]

Then \(p+u\) is isotropic, orthogonal to \(V\), and still close to \(g\). Adjoin it to \(V\). Applying this step to a sequence meeting every open ball from a countable Hilbert-space basis constructs the space \(\mathcal D\) in (7). All its vectors remain finite polynomials. Complexify afterward, with polynomial conjugation as the involution.

## Positive one-field and pair space

Because \(1\in\mathcal D\), equation (7) gives

\[
p(s)=L(p)\quad(p\in\mathcal D),
\qquad
(pr)(s)=L(pr)\quad(p,r\in\mathcal D).
\tag{9}
\]

Define on the full bulk space \(L^2(\mu)\) the equivalent positive Hilbert inner product

\[
\langle f,g\rangle_H
=\int\overline f g\,d\mu-\lambda\overline{L(f)}L(g).
\tag{10}
\]

It is at least \(\tfrac12\|f\|_2^2\) on the diagonal, since \(\lambda\|h\|_2^2\leq1/2\). Density of \(\mathcal D\) is unchanged by this equivalent norm. Equations (9)–(10) identify \(\omega(\overline p r)\) with this positive form on local fields.

More strongly, every pair product \(pr\), \(p,r\in\mathcal D\), is an actual vector in \(H\), and

\[
\omega(\overline{pr}\,ab)
=\langle pr,ab\rangle_H
\quad(p,r,a,b\in\mathcal D).
\tag{11}
\]

Thus arbitrary finite sums of one- and two-field words, including the unit, have positive reflected Gram matrices. All four-field permutations agree because they use the same ordinary commutative polynomial product.

## Canonical all-point pair expansion

Normalize \(\widehat\omega=\omega/(1-\lambda)\), and rescale (10) by the same factor. Choose an orthonormal basis \((e_i)\) by Gram–Schmidt from the countable generating sequence of \(\mathcal D\), beginning with \(e_0=1\). Its algebraic span is exactly \(\mathcal D\), and it is complete in \(H\).

Define every finite correlator by

\[
G_n(p_1,\ldots,p_n)=\widehat\omega(p_1\cdots p_n),
\qquad p_i\in\mathcal D.
\tag{12}
\]

There is a single real symmetric tensor

\[
C_{ijk}=\widehat\omega(e_ie_je_k).
\tag{13}
\]

For a pair product \(p=ab\), its canonical orthonormal coefficients are precisely

\[
c_i=\langle e_i,ab\rangle_H
=\widehat\omega(e_iab).
\tag{14}
\]

Every finite spectator word \(w\) is a polynomial, so the functional

\[
f\longmapsto\frac{1}{1-\lambda}
\left(\int\overline f w\,d\mu-\lambda\overline{L(f)}w(s)\right)
\tag{15}
\]

is a bounded antilinear functional on \(H\). Let \(q_w\in H\) represent it as \(\langle f,q_w\rangle_H\). The basis vectors \(e_i\) are real, so (9) identifies its value there with \(\widehat\omega(e_iw)\). Evaluating at \(\overline{ab}\), the second identity in (9) gives \(\widehat\omega(abw)\). Consequently,

\[
\boxed{
\widehat\omega(abw)
=\sum_i\widehat\omega(abe_i)\widehat\omega(e_iw),
\qquad
\sum_i\left|\widehat\omega(abe_i)\widehat\omega(e_iw)\right|
\leq\|ab\|_H\|q_w\|_H<\infty.
}
\tag{16}
\]

This holds for every pair of fields and every fixed finite spectator word, including the empty word. Both the coefficients and every correlator in (16) come from (12)–(13). There is no change of expansion coefficients with spectators. Also, every higher word's one-field coefficient sequence is square summable, because it is the coordinate sequence of \(q_w\).

Repeated pair reductions therefore give equal successive absolutely convergent sums in all channels. Equation (11) supplies genuine four-point crossing in that same basis. The basis expansion is canonical, rather than an arbitrarily chosen telescoping approximation.

## Negative word and common defect

The field \(q\) belongs to \(\mathcal D\). Its three-field word has

\[
G_6(q,q,q,q,q,q)
=\widehat\omega(q^6)
=-\frac{351599040}{524167}<0.
\tag{17}
\]

The exact residual component can be written explicitly. Set

\[
\kappa=1-\lambda\|h\|_2^2>0,
\qquad d_w=w(s)-L(w).
\]

The positive graph \(f\mapsto(f,L(f))\) is a maximal positive subspace of the ambient space \(L^2(\mu)\oplus\mathbb C\) with form \(\int\overline f g\,d\mu-\lambda\overline\xi\eta\). Its orthogonal complement is spanned by \((\lambda h,1)\), whose squared form is \(-\lambda\kappa\). Orthogonal decomposition gives, for any two finite words,

\[
\boxed{
\widehat\omega(\overline{w'}w)
=\langle q_{w'},q_w\rangle_H
-\frac{\lambda}{(1-\lambda)\kappa}\overline{d_{w'}}d_w.
}
\tag{18}
\]

For every local field and every pair product, \(d_w=0\) by (9). Higher products need not have this property. Thus there is one common rank-one negative component, compatible with all field permutations and all canonical single-pair identities. The one-field Hilbert vectors \(q_w\) do not see it. Equation (18) also shows directly why square summability of every word's probe coefficients is insufficient.

For the negative word, norms of its canonical finite pair reductions cannot remain bounded: otherwise the bounded-primary-approximation argument would identify (17) with its nonnegative Hilbert norm. This conclusion is consistent with (16), which only controls each fixed scalar spectator pairing.

## Common adjoint domain

For a real field \(c\in\mathcal D\), define \(T_c a=ca\) on \(\mathcal D\), using the pair vector in \(H\). The common three-point tensor makes \(T_c\) symmetric. Every word-probe vector belongs to its maximal adjoint domain, with

\[
T_c^*q_w=q_{cw}.
\tag{19}
\]

Indeed, for \(a\in\mathcal D\), the pair-vector identity gives
\(\langle T_ca,q_w\rangle_H=\widehat\omega(\overline a\,cw)=\langle a,q_{cw}\rangle_H\).
Thus these adjoint actions preserve the algebraic span of all word-probe vectors and commute there, since the ambient polynomial multiplication is associative and commutative. They need not be symmetric on that enlarged domain.

Writing \(g=\lambda/[(1-\lambda)\kappa]\), equation (18) gives the exact Green form

\[
\langle T_c^*q_u,q_v\rangle_H
-\langle q_u,T_c^*q_v\rangle_H
=g\left(\overline{d_{cu}}d_v-\overline{d_u}d_{cv}\right).
\tag{20}
\]

For pair words \(u,v\), both \(d_u,d_v\) vanish. Therefore \(T_c^*\) is symmetric on the common dense domain \(\mathcal E\) spanned by all pair products. The domain and the operator are invariant under real conjugation, which exchanges their two deficiency spaces. Hence each such restriction has a selfadjoint extension containing every pair source. No simultaneous strong commutation of those extensions is asserted.

For the particular field \(c=q\), this restriction is even nonnegative. A pair-domain vector is a polynomial \(p\) with \(d_p=0\), and

\[
\langle p,T_q^*p\rangle_H
=\widehat\omega(q|p|^2)
=\frac{\int_0^\infty q|p(q)|^2e^{-q}dq
-\lambda s|p(s)|^2}{1-\lambda}\geq0
\tag{21}
\]

because \(s<0\). Its Friedrichs extension is a positive selfadjoint field containing the pair source \(q^2\), yet the prescribed triple norm (17) remains negative. The image of a pair need not satisfy the same boundary condition for a further product. Thus even common canonical algebra, a common pair domain, and individual selfadjoint field realizations do not identify the prescribed higher-word form with the Hilbert norm.

## Exact limitation

No spacetime-dependent conformal intertwiner or locally finite positive-energy spectrum has been supplied. The constant correlators (12) can formally be assigned scalar dimension zero, with zero descendants, making them conformally covariant and real analytic. But there are infinitely many independent local fields at that same dimension. This violates the fixed source's spectral local-finiteness requirement.

The distinct energy set would then be the singleton \(\{0\}\), but this does not contradict the separated-spectrum theorem: its exact-energy blocks are finite precisely by local finiteness. Here the energy-zero block contains an infinite pair expansion and cannot be treated as a finite reduced word. Likewise, the earlier finite dimension-zero Frobenius-algebra argument uses finite-dimensional closure, which is absent here.

Assigning growing dimensions to the same basis does not repair the example: the constant correlators and structure tensor would then cease to satisfy conformal homogeneity. Tensoring with unrelated generalized-free fields likewise does not provide the required common conformal OPE. Such a lift would need a new construction and all its crossing identities.

The subsequent [finite-rank conformal restriction](finite-rank-conformal-defect.md) sharpens this boundary. Any conformal lift retaining square-summable word probes and the finite-rank negative sign of (18) must keep its residual in a trivial conformal representation. A positive-energy shift of this residual is incompatible with the radial adjoints and conformal commutators. An additional zero-energy component, invisible to the registered local fields, is not yet excluded; simultaneous clustering onto the actual finite dimension-zero field space remains unproved.

The established conclusion is narrower and useful: a single common associative ambient product, one canonical three-point tensor, all four-point crossing equations, absolute all-point pair expansions, and Hilbert-valued word probes do not by themselves force positivity. A proof must use structure beyond those properties; the missing structure in this model is a locally finite conformal grading.
