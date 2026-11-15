# Separated-spectrum CFT theorem

Status: complete conditional derivation, 2026-11-15; not independently audited. The conclusion of [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) follows if, in addition to its exact axioms, the distinct OPE energies accessible to each fixed external primary pair are uniformly separated. The separation constant may depend on the pair. No global spectral gap, differentiated OPE axiom, simultaneous OPE convergence, or Hilbert space for longer words is assumed.

This is a restricted affirmative theorem. The extra spectral condition is absent from the fixed proposition, whose general case remains unresolved.

A subsequent [pair-cover consequence](pair-cover-positivity.md) uses the same analytic machinery without imposing separation on every pair. It proves mixed positivity for all words of length at most two, triples containing a separated pair, and quadruples covered by two separated pairs. Output-field OPEs outside those distinguished pairs remain unrestricted.

## Statement

Fix a system in the class of the fixed proposition. For a pair of primary multiplets \(p,q\), let \(\Lambda_{pq}\) be the set of distinct energies

\[
E=\Delta_k+n
\]

which occur in its OPE, with tensor structures, components, and level-\(n\) multiindices treated as in the source. One may take all \(n\geq0\) for every primary \(k\) accessible to \(p\times q\); alternatively, terms whose finite differential coefficient vanishes identically may be omitted. The condition below is imposed on the chosen accessible set, before specializing the pair shape or spectators.

**Additional condition.** For every fixed pair \(p,q\), there is \(\delta_{pq}>0\) such that

\[
|E-E'|\geq\delta_{pq}
\quad(E,E'\in\Lambda_{pq},\ E\ne E').
\tag{1}
\]

There is no lower bound on \(\delta_{pq}\) as \(p,q\) vary. Equal energies are aggregated into one block. Every such block is finite by the original spectral local finiteness and the finite-dimensionality of each descendant level. Passing from the source's \((k,n)\) groups to these blocks preserves its undifferentiated absolute convergence.

**Theorem.** Under (1), every finite mixed point-word reflection Gram matrix is positive semidefinite, with arbitrary word lengths, primary components, and descendants. Consequently the full compactly supported smeared conclusion in the fixed proposition holds, including the empty word.

The proof has three parts: a spectator differentiation lemma, a finite-label Dirichlet kernel theorem, and induction in word length. The first part supplies a convergence point that cannot simply be read into the source's primary OPE axiom.

## Analytic ingredient

Two standard analytic results are used. The classical cross theorem extends a separately holomorphic function on \((D_1\times A_2)\cup(A_1\times D_2)\) to the region where the sum of the two regularized relative extremal functions is less than one; the \(A_i\) are locally pluriregular. Its hypotheses impose no common bound on all original slices. See Jarnicki–Pflug, [Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/87626).

Ingham's inequality gives a lower \(L^2\) bound for exponential sums with a uniformly separated frequency set. In the normalization \(e^{-iE\tau}\), an interval \([-T,T]\) with \(T>\pi/\delta\) suffices. See Jaming–Saba, [Theorem A and Section 2.1](https://arxiv.org/pdf/2311.17714v1), and Ingham's [original paper](https://doi.org/10.1007/BF01180426). In particular, there are bounded linear coefficient functionals

\[
L_E(f)=\int_{-T}^T f(\tau)\psi_E(\tau)\,d\tau,
\qquad
L_E(e^{-iE'\tau})=\mathbf1_{E=E'},
\qquad
\sup_E\|\psi_E\|_2<\infty.
\tag{2}
\]

Indeed, the lower inequality makes the coordinate functional uniformly bounded on finite exponential sums; it extends to their closed span and then to \(L^2\). Finite or singleton frequency sets cause no difficulty. Uniform separation also gives

\[
\sum_{E\in\Lambda}e^{-\varepsilon E}<\infty
\quad\text{for every }\varepsilon>0.
\tag{3}
\]

Only these stated consequences of the two results enter the argument below.

## Spectator lemma

Let \(U\subset\mathbb R^m\) be open and suppose

\[
F(x,y)=\sum_{E\in\Lambda}e^{-Ex}g_E(y),
\qquad x>a,\quad y\in U,
\tag{4}
\]

converges absolutely at every real \((x,y)\). Assume \(F\) is jointly real analytic, every \(g_E\) is real analytic, and \(\Lambda\subset[0,\infty)\) is uniformly separated. Then every finite spectator derivative may be taken termwise in (4), with absolute convergence throughout the same real domain.

More precisely, for every \(R>a\) and \(y_0\in U\), all \(g_E\) have holomorphic extensions to a common complex neighborhood \(V\) of \(y_0\) such that

\[
\sup_{y\in V}|g_E(y)|\leq C_R e^{RE}.
\tag{5}
\]

The neighborhood and constant can depend on the geometry and \(R\). No common complex neighborhood for the coefficient functions is assumed in advance.

### Proof

Write \(H_a=\{z\in\mathbb C:\Re z>a\}\). For each real \(y\), absolute convergence in (4) gives a holomorphic Dirichlet slice on \(H_a\), with uniform convergence on every compact subset: dominate a compact set using convergence at a slightly smaller real abscissa.

Choose a bounded open real interval \(I\Subset(a,\infty)\), a complex polydisk \(D\) about \(y_0\), and a real box \(A\subset D\cap U\) about \(y_0\), small enough that joint real analyticity of \(F\) provides holomorphic spectator slices on \(I\times D\). The slices agree on \(I\times A\), so they define a separately holomorphic function on

\[
X=(H_a\times A)\cup(I\times D).
\]

The interval and real box are locally pluriregular. The cross theorem gives an extension \(\widehat F\) on

\[
\widehat X
=\{(z,y):h^*_{I,H_a}(z)+h^*_{A,D}(y)<1\}.
\tag{6}
\]

The function \(h^*_{I,H_a}\) is subharmonic, is at most one, and vanishes on \(I\). The strong maximum principle therefore implies that it is strictly less than one everywhere in the connected half-plane. Fix \(R>a\) and choose \(T\) as in (2). On the compact segment

\[
\Gamma_R=\{R+i\tau:|\tau|\leq T\}
\]

its maximum is some \(q<1\). Since \(h^*_{A,D}(y_0)=0\), upper semicontinuity supplies a small complex neighborhood \(V\) whose closure makes \(\Gamma_R\times\overline V\) a compact subset of (6).

Define

\[
G_E(y)=e^{RE}L_E\bigl(\tau\mapsto\widehat F(R+i\tau,y)\bigr).
\tag{7}
\]

This is holomorphic on \(V\). The uniform \(L^1\) bound on \(\psi_E\) and boundedness of \(\widehat F\) on the compact product give (5). For real \(y\in A\cap V\), the original series converges uniformly on \(\Gamma_R\); applying (2) proves \(G_E(y)=g_E(y)\). Thus (7) supplies the claimed common extensions.

For an arbitrary \(x_0>a\), choose \(a<R<x_0\). Equations (3) and (5) imply normal convergence of the series on a complex neighborhood of \((x_0,y_0)\), after shrinking \(V\). It agrees there on the real locus with \(F\). Cauchy's estimate and normal convergence give

\[
\partial_y^\alpha F(x_0,y_0)
=\sum_E e^{-Ex_0}\partial_y^\alpha g_E(y_0),
\qquad
\sum_Ee^{-Ex_0}|\partial_y^\alpha g_E(y_0)|<\infty
\tag{8}
\]

for every fixed multiindex \(\alpha\). Because \(R\) could be any number larger than \(a\), the conclusion holds on the entire original real interval, rather than on an interval whose radius can deteriorate with the descendant order.

### CFT application

Contract a fixed primary pair with parameter \(t\), keeping a strict OPE distance margin for \(0<t<r\), and put \(x=-\log t\). Remove the known external scaling factor. Let \(y\) comprise any finitely many spectator coordinates, varied in a small real box preserving that margin. The source's primary OPE gives (4), after finite aggregation at exact energy. Each coefficient is a finite linear combination of derivatives of a lower-point primary correlator, hence is real analytic. The lemma applies under (1).

Differentiating spectator coordinates therefore supplies the single-pair expansion with any fixed collection of descendant spectators. The convergent series is grouped by exact energy. This conclusion does **not** assert that the finer, individually differentiated \((k,n)\) terms have an absolutely convergent sum when exact degeneracy grows. That stronger statement is unnecessary: each exact-energy coefficient is a finite reduced word, and those are the blocks used below.

In particular, the inner expansion after performing the opposite pair OPE is justified. No source-pair differentiation is needed anywhere in the induction.

## Finite-label kernel lemma

Let \(\mathcal A\) be a finite set of labels. For each \(a\), let \(\Lambda_a\subset[0,\infty)\) be uniformly separated, with a label-dependent gap. Let the block matrix

\[
A_{bE,aF},\qquad E\in\Lambda_b,\quad F\in\Lambda_a,
\]

be positive semidefinite on every finite set of indices. Suppose the kernels \(K_{ba}(s,t)\), \(0<s,t<r\), obey both iterated identities

\[
K_{ba}(s,t)
=\sum_{E\in\Lambda_b}s^E h_{bE,a}(t),
\qquad
h_{bE,a}(t)
=\sum_{F\in\Lambda_a}A_{bE,aF}t^F,
\tag{9}
\]

and the reverse identities. Each displayed outer sum of evaluated coefficients and each fixed inner sum is absolutely convergent. Then the kernel on the finite disjoint union of radial intervals has a nonempty mixed positive-kernel seed.

If these kernels are jointly real analytic on larger connected radial intervals, the positivity extends throughout those intervals.

### Proof

Rescale \(s,t\) so the convergence interval is \((0,1)\), absorbing the positive powers of \(r\) into the coefficient words or, equivalently, into a diagonal congruence of \(A\). Set \(s=e^{-z}\), \(t=e^{-w}\). The two outer expansions define separately holomorphic slices on the cross formed from the right half-plane \(H\) and the positive real ray \(I\).

Choose \(T\) large enough for (2) for each of the finitely many individual spectra. The union \(\bigcup_a\Lambda_a\) need not be uniformly separated and is never used for extraction. The cross extension contains

\[
\Gamma_R\times\Gamma_R,
\qquad
\Gamma_R=\{R+i\tau:|\tau|\leq T\},
\tag{10}
\]

for sufficiently large \(R\). To see this without an explicit extremal-function formula, positive real dilations preserve \((H,I)\), and \(h^*_{I,H}\) vanishes at one. Upper semicontinuity gives a neighborhood of one where it is less than \(1/2\); choosing \(R\) large puts \(\Gamma_R/R\) into that neighborhood, with a strict margin.

For fixed real \(w>0\), extracting the first spectrum in the normally convergent outer series gives

\[
L_{bE}\bigl(\tau\mapsto\widehat K_{ba}(R+i\tau,w)\bigr)
=e^{-RE}h_{bE,a}(e^{-w}).
\tag{11}
\]

The two sides extend holomorphically to a connected neighborhood of the second segment in (10): the left side by the compact-product extension, and the right side by the absolutely convergent inner Dirichlet series. They agree near the real point \(R\), hence along the segment. Applying the extractor for the separate spectrum \(\Lambda_a\) gives

\[
e^{-R(E+F)}A_{bE,aF}
=L_{bE}^{(\tau)}L_{aF}^{(\sigma)}
\widehat K_{ba}(R+i\tau,R+i\sigma).
\tag{12}
\]

There are finitely many label pairs. Boundedness on their compact products and the uniform extractor bounds give a common constant \(C\) such that

\[
|A_{bE,aF}|\leq C e^{R(E+F)}.
\tag{13}
\]

Equation (3), applied separately to \(\Lambda_b\) and \(\Lambda_a\), now gives genuinely absolute double convergence for \(s,t<e^{-R}\). It agrees with (9). Every finite coefficient truncation is a positive kernel, because it is a congruence of a finite positive submatrix of \(A\). Limits of its finite Gram matrices prove mixed positivity on this interval.

Finally apply the [real-analytic kernel propagation lemma](analytic-route.md) on the finite disjoint union of connected radial intervals. Its mixed-label version applies to arbitrary repetitions of labels and independently chosen radial arguments. This propagates all finite Gram inequalities, rather than only nonnegativity on the diagonal.

## CFT induction

Let \(P_N\) denote positivity of every finite reflection Gram matrix of point words of length at most \(N\), allowing all primary components, descendants, and the empty word. The source's Section 3 gives the baseline \(P_2\). Suppose \(P_{N-1}\) holds, with \(N\geq3\).

It suffices first to prove the assertion for primary-component words. Fix an **arbitrary finite collection** of such point words, of lengths at most \(N\), at arbitrary configurations in their ordered negative-time domains. Regard each individual word and its chosen configuration as a label \(a\). Repeated field tuples and unrelated geometries are allowed.

### Contraction

For a word of length exactly \(N\), set

\[
z_a=\frac{x_{a,1}+x_{a,2}}2,
\qquad
u_a=\frac{x_{a,1}-x_{a,2}}2,
\]

and replace its first two points by

\[
x_{a,1}(t)=z_a+t u_a,
\qquad
x_{a,2}(t)=z_a-t u_a.
\tag{14}
\]

Leave its other points fixed. For every \(0<t\leq1\), the first two times remain strictly ordered, negative, and later than the third time. Thus the whole word stays in its ordered domain. Strictness at \(t=1\) gives a larger interval \(0<t<L_a\) with \(L_a>1\) having the same property. Multiplying this word by the positive real scalar \(t^{\Delta_{a,1}+\Delta_{a,2}}\) defines \(\widetilde W_a(t)\).

For a word of length less than \(N\), including the empty word, set \(\widetilde W_a(t)=W_a\) for every \(t>0\). Give it the singleton formal spectrum \(\Lambda_a=\{0\}\) and reduced coefficient \(V_{a,0}=W_a\). This treats all mixed lengths directly. No identity padding and no identity insertion limit is needed.

The finite collection admits a common sufficiently small \(r>0\) such that each contracted pair lies in a ball about its center containing no same-side spectator, opposite-side insertion, or opposite-side fusion center, for all contraction parameters in \((0,r)\). This follows from the positive distance of each center from the reflection plane and from its own spectators. Taking a minimum over the finite collection makes the OPE rectangle common. The same margins persist under small spectator coordinate variations required by the spectator lemma.

### Coefficient

Homogeneity of the primary OPE gives, as an identity inside each scalar pairing,

\[
\widetilde W_a(t)=\sum_{E\in\Lambda_a}t^E V_{a,E}.
\tag{15}
\]

Each \(V_{a,E}\) is a finite linear combination of words of length \(N-1\), with one primary descendant at \(z_a\) replacing the first two fields. The finite sum includes all tensor structures, output components, multiindices, and exact-energy degeneracy. For shorter labels this notation means the exact singleton identity already specified.

Define

\[
A_{bE,aF}=B(V_{b,E},V_{a,F}).
\tag{16}
\]

Every finite submatrix is positive semidefinite by \(P_{N-1}\). This uses only shorter words; (15) is not being regarded as a Hilbert-space identity for the original length-\(N\) words.

The reflected OPE is the adjoint of (15), with conjugate coefficients and reflected derivatives, by the source's adjoint and three-point reality conventions. The real radial parameter commutes with the reflection. Hence the original single-pair axiom gives the outer expansion for

\[
K_{ba}(s,t)=B(\widetilde W_b(s),\widetilde W_a(t)).
\tag{17}
\]

After that expansion, each fixed coefficient contains only finitely many descendant spectators. The spectator lemma gives the other pair's exact-energy-grouped absolute expansion, with coefficients (16), throughout the same real contraction rectangle. Reversing the two sides gives the reverse iterated identities. These are precisely (9).

There is no unproved exchange of two infinite sums here. The undifferentiated outer sum is the original axiom, and the inner sum for each fixed block is the separately proved spectator derivative identity. Finite exact-energy aggregation is used consistently at both stages.

### Propagation

The finite-label kernel lemma gives mixed positivity for small positive radial arguments. For all \(s\in(0,L_b)\), \(t\in(0,L_a)\), the kernel (17) is jointly real analytic: each word remains ordered in the negative half-space, its reflection lies in the positive half-space, and no insertion collides. The normalization factors \(s^{\Delta_{b,1}+\Delta_{b,2}}\), \(t^{\Delta_{a,1}+\Delta_{a,2}}\) are real analytic on positive intervals, even when dimensions are noninteger.

Mixed analytic kernel propagation therefore gives positivity at \(s=t=1\) for all labels. At that value every normalization factor equals one and every original configuration is recovered. Because the initial finite collection was arbitrary, primary-component point-word positivity holds for all words of length at most \(N\).

This resolves the full-configuration issue without inferring an open full-dimensional seed from one curve. A separate mixed radial kernel is constructed for each arbitrary finite collection of target configurations. Its label set includes every target word; analytic propagation moves their already established mixed Gram inequalities to their target points. The propagation theorem is applied on the radial intervals where its seed is genuinely open.

### Descendant

Every finite derivative evaluation at an interior ordered configuration is a limit of finite differences of primary evaluations at nearby ordered configurations. Apply the primary-component positivity just proved to every finite collection of these approximants, using the same difference operation on each bra occurrence as prescribed by the source's adjoint. Real analyticity gives convergence of the resulting Gram entries to the descendant correlators. Limits of finite positive matrices remain positive.

This proves \(P_N\). It does not differentiate a source OPE. The induction thus closes for every finite \(N\), with no uniformity in \(N\) or in the external field labels.

## Smearing

For the finite collection of test words in the fixed proposition, choose \(N\) as the maximal word length. Their compact supports stay strictly within the ordered domains. The reflected correlator kernel and all relevant derivative kernels are continuous on the corresponding separated compact products.

Approximate each integral by finite Riemann sums. The full mixed quadratic form of these approximations is the norm square of a finite linear combination of point words and is nonnegative by \(P_N\). The Riemann sums converge to the stated smeared Gram form. Its limit is real and nonnegative. The empty word is already a constant label throughout the proof.

## Integer descendant tower

For the accessible sets used here, the additional condition has a simple equivalent interpretation: each fixed primary pair has only finitely many distinct output-primary dimensions modulo integers. This equivalence also holds when identically zero output levels are omitted.

To see the latter point, let an accessible positive-dimensional primary have a nonzero leading coefficient vector \(v\) for some source shape and components. Translate both sources relative to the fixed OPE center by a vector \(y\). At output level \(n\), translation covariance makes the top-degree term in \(y\) equal to

\[
\frac{(y\cdot P)^n}{n!}\,v.
\]

Lower initial levels contribute lower degrees in \(y\), so they cannot cancel this top-degree polynomial identically. For any real unit direction \(e\), the positive conformal module gives

\[
\|P_e^n v\|^2=n!(2\Delta)_n\|v\|^2>0
\qquad(\Delta>0).
\]

This follows from the line subalgebra \([K_e,P_e]=2D\) and primary annihilation by \(K_e\); it applies to primary tensor components as well. Hence every level occurs for some shape, and the accessible set contains the full tail \(\Delta+\mathbb Z_{\geq0}\). Dimension-zero scalar sectors have null positive-level descendants and contribute only the already finite energy-zero block.

If there were infinitely many distinct fractional parts of accessible primary dimensions, compactness of the unit circle would give arbitrarily close distinct fractional parts. Adding suitable nonnegative integers to the two dimensions places the corresponding energies arbitrarily close at a sufficiently high common energy. Condition (1) would fail. Conversely, finitely many fractional parts have a positive minimum circular spacing, which supplies (1).

There is also no weaker extension here from merely requiring a uniformly bounded number of distinct accessible energies in every interval of length one. Each new fractional class contributes an energy to every sufficiently high such interval, so that requirement is equivalent to finiteness of the fractional classes and hence to (1). Stable divided-difference estimates for bounded spectral clusters can be useful analytically, but under the full descendant towers they do not enlarge this CFT subclass. Handling an unbounded number of fractional classes remains a substantive task.

## Scope

The theorem uses a gap only within the spectrum accessible to each fixed primary pair. Coefficient extraction always uses each side's spectrum separately. Arbitrarily small gaps between energies belonging to different external pairs are harmless, as is arbitrarily poor separation across an unbounded collection of pairs.

Consequently, any counterexample to the fixed proposition must have at least one fixed primary pair whose accessible distinct OPE energies have arbitrarily small gaps. Unbounded spectral density only after combining infinitely many unrelated external pairs would not suffice.

The strengthened convergence needed in the proof is derived from (1), the primary OPE, and correlator analyticity. In particular, exact-energy-grouped convergence with descendant spectators and a small simultaneous pair-OPE region are conclusions in this restricted class, not added hypotheses.

For general locally finite spectra, the Ingham functionals need not have a uniform norm on any finite interval. The [abstract counterexample](general-seed.md) and [near-degenerate positive example](analytic-route.md) show why such coefficient control cannot be silently inferred from mere discreteness. The present theorem supplies a full arbitrary-finite-word result under an explicit additional spectral condition; it does not settle the exact unrestricted proposition.

A subsequent [fixed-spectrum interpolation theorem](fixed-spectrum-approximation.md) strengthens this boundary. Every prescribed locally finite spectrum containing infinitely many distinct fractional-class integer tails supports the abstract negative seed; [compact analytic coefficient extraction](fractional-spectrum.md) is then impossible even for one coefficient. Thus finite versus infinite fractional-class count is an exact dichotomy for that scalar abstraction. The canonical conformal coefficient relations and all-channel hierarchy are still absent from its negative side.
