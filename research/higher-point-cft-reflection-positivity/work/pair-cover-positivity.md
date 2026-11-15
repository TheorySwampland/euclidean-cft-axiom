# Positivity from a pair cover

Status: complete restricted consequence of the weak axioms and the previously proved separated-spectrum seed, 2026-11-15; not independently reviewed. This strengthens the available field-specific positivity results without assuming a spectral condition on every pair. The unrestricted all-point proposition remains unresolved.

The subsequent [polyharmonic consequence](polyharmonic-positivity.md) identifies a class whose pairs with every field are separated. It applies this replacement step at arbitrary word length to obtain mixed positivity for words with at most two insertions outside that class.

The later [Gaussian-prefix consequence](gaussian-prefix-positivity.md) supplies a different repeatable reduction: Gaussian elementary data through \(2m\) force derivative-composite pair closure up to degree sum \(m\). It extends the two-group argument to pure elementary words through length \(2m\) and a specified mixed family, without assuming the higher elementary functions are Gaussian. The subsequent [bounded-insertion theorem](bounded-insertion-positivity.md) removes the length bound for scalars with exact generalized-free self-four-point functions: their radial operator estimate permits any number of such insertions together with at most two arbitrary ones.

## Statement

Call a pair of primary multiplets \(p,q\) separated if its accessible energies \(\Delta_k+n\), after finite exact-energy aggregation, have a positive minimum separation. The bound can depend on the pair. Equivalently, its accessible primary dimensions have finitely many fractional parts, by [the integer-tower argument](separated-spectrum-cft.md). Let \(\mathcal G\) be any collection of such pairs.

Low-point Hermiticity conjugates its three-point coefficients to those of the reflected conjugate pair. The accessible output dimensions, and hence the separation condition, are unchanged. Thus the corresponding bra pair is separated as well.

Consider all finite point words of the following types:

* At most two insertions, with arbitrary primary labels.
* Three insertions, with at least one pair of labels in \(\mathcal G\); the remaining label is arbitrary.
* Four insertions whose labels can be partitioned into two pairs in \(\mathcal G\).

**Theorem.** Every finite mixed reflection Gram matrix on these words is positive semidefinite. The conclusion includes arbitrary components, all finite descendants, the empty word, and the compact smearings in the fixed proposition.

No restriction is imposed on the OPE of the output fields with the remaining labels. In particular, the four-word case does not assume that every pair appearing after a first reduction has separated spectrum.

The relevant cover has at most two blocks, each a single field or a separated pair. There is no requirement that the paired points be adjacent in time or spatially close in the target configuration.

## Replacement step

The mechanism is a restricted version of the proof in [the separated-spectrum CFT theorem](separated-spectrum-cft.md). Suppose a family of words \(\mathcal F\) already has mixed reflection positivity, including descendants. Consider finitely many new primary-word labels \(W_a\), each with a distinguished separated pair. Assume that every finite local output of that pair, substituted for its two sources, gives a finite linear combination of words in \(\mathcal F\).

Then the new words, together with the old family, have mixed positivity. Only the distinguished pair in each new word needs separated spectrum.

Here are the analytic details needed to apply that step without silently adding simultaneous OPE convergence.

### Radial family

For each chosen target configuration, choose an interior negative-time center \(c_a\), different from all uncontracted insertions, and replace the distinguished positions by

\[
x_{a,j}(r)=c_a+r(x_{a,j}-c_a),\qquad j=1,2.
\tag{1}
\]

The center can be chosen so that neither segment passes through an uncontracted point. The exceptional centers lie in finitely many lines or rays; a generic center avoids them. The two contracting points remain distinct for \(r>0\), because their difference is \(r(x_{a,1}-x_{a,2})\). Convexity preserves negative times for \(0<r\leq1\), and a small extension beyond \(1\) is also possible. Thus each new label has a connected interval \(I_a=(0,1+\epsilon_a)\) of separated negative-time configurations containing its target at \(r=1\).

For small \(r\), the two sources lie in an OPE ball about \(c_a\) disjoint from all other insertions. Choose a common small interval for the finite collection of labels. Reflected bra points lie in positive time, so the same statement holds simultaneously for the bra and ket balls after reducing either one.

It is harmless if the order of the negative time coordinates changes along (1). Bosonic permutation symmetry identifies the words with their reordered versions, and a coincidence of time coordinates with different spatial positions is still a separated analytic configuration. The length-at-most-two baseline and the inductively established families extend to such configurations by continuity.

Normalize each new radial word by \(r^{\Delta_p+\Delta_q}\). Its single-pair expansion has the form

\[
\widetilde W_a(r)=\sum_{E\in\Lambda_a}r^E V_{a,E},
\tag{2}
\]

where \(V_{a,E}\) is a finite linear combination of reduced words in \(\mathcal F\). Equation (2) is used only inside correlators and its OPE region. No norm convergence is assumed. For old words use a constant radial label with the singleton energy set \(\{0\}\).

### Positive coefficient matrix

For any finite set of labels and energies, the matrix

\[
A_{bE,aF}=B(V_{b,E},V_{a,F})
\tag{3}
\]

is positive semidefinite by the hypothesis on \(\mathcal F\). The single-pair OPE gives the outer expansion of the radial Gram kernel. The other pair can then be expanded in each fixed row.

There is a derivative issue in this second operation: the first finite local output can be a descendant spectator. The separated-spectrum spectator lemma already proved in [the conditional theorem](separated-spectrum-cft.md) justifies every such finite derivative, with absolute convergence after exact-energy aggregation. Thus the two iterated expansions with coefficient matrix (3) are legitimate under the literal primary OPE assumption. Their equality follows from the actual common correlator and all-point Hermiticity.

Each new label's spectrum is separated, possibly with a different gap. The finite-label Dirichlet seed theorem applies separately to these spectra. It derives an absolutely convergent double expansion on a sufficiently small radial rectangle and hence a positive mixed kernel there. This is a conclusion of the separation hypothesis, not an additional OPE axiom.

The normalized radial kernel is real analytic on the disjoint union of the connected intervals \(I_a\), with all mixed blocks analytic. The [mixed analytic-kernel continuation theorem](analytic-route.md) propagates positivity from the small interval in each label to the whole family. At \(r=1\), the normalizing factors are one and all target configurations are recovered.

This proves the replacement step for arbitrary finite primary-word tests. Finite differences in their source positions then prove the same statement for descendants. The distinguished primary labels remain fixed during these finite differences, so their pair separation hypothesis is unchanged.

## Two applications of replacement

Start with \(\mathcal F_0\), all words of length at most two. The source's Section 3 supplies its mixed positivity.

Apply the replacement step to every finite collection of triples containing a separated pair. A local output of that pair leaves at most two insertions, so all coefficient words belong to \(\mathcal F_0\). This proves mixed positivity of \(\mathcal F_1\), the union of \(\mathcal F_0\) and all such triples, including descendants.

Now take finitely many four-insertion words, each partitioned into two separated pairs. Contract just one of the two pairs in each word. Every local output leaves a triple consisting of that output and the untouched separated pair. It therefore belongs to \(\mathcal F_1\), regardless of the output label, spin, or descendant level. A second application of the replacement step proves positivity of all the four-insertion words jointly with \(\mathcal F_1\).

Compact smearing follows by Riemann approximation on separated compact supports, exactly as in the conditional theorem. This completes the proof of the stated family.

## Necessary pattern for a negative test

The contrapositive is useful for the six-point milestone. A negative Gram test formed from words of length at most three must include at least one triple for which **none** of its three source pairs has separated accessible spectrum. Thus all three pairs in that triple must reach infinitely many output-primary dimensions modulo integers. Merely having one such pair somewhere in the theory is not enough to permit a negative test of this size.

For tests through length four, at least one participating triple must have no separated pair, or one participating quadruple must have no partition into two separated pairs. These are restrictions on the field-label pattern of a possible witness. They do not establish that any such pattern actually has a negative form.

## Single-field consequence

Let \(H\) be a primary whose self-OPE reaches only finitely many primary dimensions modulo integers. Then every finite mixed sum of words containing at most four \(H\) insertions has nonnegative reflection form. All descendants of these insertions are allowed. The result also includes arbitrary one- and two-field words and triples \(A H H\) with arbitrary \(A\), mixed together with the four-\(H\) words.

Thus this self-OPE condition proves the six- and eight-point \(H\)-only tests even if other primary pairs have arbitrarily close accessible energies. It does not prove positivity of every three-insertion word of other labels.

For five \(H\) insertions, the same argument can reduce two disjoint \(H H\) pairs to words of the form \(A B H\). Those triples need not contain a separated pair. No positivity for them is supplied by the hypothesis on \(H\times H\) alone. Consequently this proof does not extend automatically to all \(H\)-word lengths.

## Crossing-ray consequence

The dimension-four family

\[
F_\lambda=G_4+\lambda(G_1G_3-G_4),\qquad \lambda\geq0,
\tag{4}
\]

in [the crossing-ray note](crossing-realization.md) has only integer-dimensional exchanged primaries. Suppose that a member of this family is the \(H H H H\) correlator of a Hermitian scalar \(H\) in a complete weak-CFT system.

The positivity of the two-field Hilbert space makes its self-channel primary block coefficients sums of squared three-point coefficients. Its radial energy coefficients are nonnegative squared descendant amplitudes in a reflection-symmetric radial configuration. The known expansion of (4) uses integer energies. Uniqueness of the locally finite, absolutely convergent radial generalized-power expansion then excludes a nonzero coefficient at any noninteger energy. In particular, any additional primary coupled to \(H H\) must also have integer dimension; positive module norms prevent an otherwise hidden noninteger primary contribution.

The pair \(H\times H\) therefore satisfies the theorem's separation condition. Every complete realization of (4), including a hypothetical realization with \(\lambda>1\), must have reflection positivity for the described mixed family and, in particular, for all \(H\)-only words of length at most four.

This does not establish that the larger-parameter ray can be completed. It does show that seeking a negative six- or eight-point \(H\)-only Gram test cannot refute a full completion while retaining the weak axioms. A possible failure must involve other mixed field patterns or longer \(H\)-words. The separate conserved-current and mixed-charge constraints address completion data that are not determined by (4).
