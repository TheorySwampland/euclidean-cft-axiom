# Positivity with polyharmonic insertions

Status: a restricted all-point consequence of the exact weak axioms, obtained on 2026-11-15; not independently reviewed. Every pair containing a polyharmonic local field has its accessible primary dimensions in one class modulo integers. Consequently, arbitrary finite words with at most two other insertions have mixed reflection positivity. The unrestricted proposition, which allows arbitrarily many non-polyharmonic insertions, remains unresolved.

Here a polyharmonic field means a primary multiplet \(F\) for which \(\Box^pF\) is a null local field for some finite \(p\geq1\). The already proved [all-point local-null decoupling](cft-specific-route.md) makes \(\Box^pF=0\) an identity in every separated correlator. Its descendants satisfy the same equation. A scalar at \(\Delta=(d-2)/2\) is an important example. Conservation of a general current is not by itself this polyharmonic condition.

## One fractional class

Let \(F\) have dimension \(\delta\), and let \(A\) be any primary of dimension \(h\). Take a homogeneous one-field probe \(q\) of radial energy \(E\), including any finite descendant. The three-point matrix element

\[
f(x)=\langle q|F(x)|A\rangle
\]

is a finite-component function, homogeneous of degree

\[
\lambda=E-h-\delta.
\tag{1}
\]

It is polyharmonic away from the origin. Expand its smooth angular dependence in spherical harmonics. For a degree-\(\ell\) harmonic \(Y_\ell\),

\[
\Box^p\bigl(r^\lambda Y_\ell(\Omega)\bigr)
=r^{\lambda-2p}Y_\ell(\Omega)
\prod_{j=0}^{p-1}
\left[(\lambda-2j)(\lambda-2j+d-2)-\ell(\ell+d-2)\right].
\tag{2}
\]

A nonzero angular component therefore requires

\[
\lambda=\ell+2j
\quad\text{or}\quad
\lambda=-\ell-d+2+2j,
\qquad 0\leq j<p.
\tag{3}
\]

All these numbers are integers. Thus every nonzero matrix element satisfies

\[
E\in h+\delta+\mathbb Z.
\tag{4}
\]

In particular, a primary with a nonzero \(F A\) three-point coefficient has

\[
\boxed{\Delta_k\in h+\delta+\mathbb Z.}
\tag{5}
\]

If the three-point coefficient were nonzero but every primary-at-infinity matrix element vanished, conformal covariance and the transitivity on three distinct points would give a contradiction. Thus (5) applies to every primary family actually accessible to the pair, not merely to an accidentally selected component or source shape.

Translations of the fusion center and output descendants add integers. The full accessible energy set is consequently contained in the same class, with gap at least one between distinct energies. There is no restriction on the number of fields at a given energy. The proof used a finite three-point function and the local null equation, so no infinite OPE differentiation or repeated-OPE hypothesis was needed.

The same conclusion holds when either source is a descendant: its energy differs from its primary dimension by an integer, and \(\Box^p\) commutes with source differentiation. For the positivity argument it is enough to prove the statement for primary labels and recover descendants by finite differences afterward.

## Arbitrarily many polyharmonic factors

Let \(\mathcal P\) be any collection of polyharmonic primary multiplets, closed under the source adjoint. Include all their finite descendants. Consider all finite words with at most two insertions whose primary labels lie outside \(\mathcal P\).

**Theorem.** Every finite mixed reflection Gram matrix on this family is positive semidefinite. This includes arbitrary word lengths, primary components, descendants, the empty word, and the compact smearings in the fixed proposition.

Apply the replacement lemma from [the pair-cover theorem](pair-cover-positivity.md), using (5). Induct on the maximum word length \(L\) in a finite test. For \(L\leq2\), positivity is the established low-point theorem. Every longer allowed word contains a \(\mathcal P\) insertion. If it also contains a field outside \(\mathcal P\), fuse that pair; otherwise fuse any two \(\mathcal P\) insertions.

The selected pair has separated accessible energy. In the first case, substituting an arbitrary local OPE output leaves at most the original two outside insertions: one outside source is removed and at most one outside output is created. In the second case, the output creates at most one outside insertion. Every finite reduced word has length \(L-1\) and remains in the induction family, regardless of its output field or descendant level.

The replacement lemma therefore supplies positivity of all the new words jointly with all shorter allowed words. Its spectator argument, separate spectral extraction on the bra and ket, and analytic propagation already handle arbitrary target configurations and mixed labels. Finite differences give descendants, and compact Riemann approximation gives smearing. The induction holds for every finite \(L\).

Consequently, any negative test for the original proposition must include a word with at least three insertions outside this polyharmonic collection. For the six-point milestone, a problematic triple must contain no polyharmonic insertion.

## Scalar at the unitarity bound

Write \(\nu=(d-2)/2>0\). For a scalar primary \(\varphi\), the conformal commutators give

\[
\|P^2\varphi\|^2
=8d\Delta_\varphi(\Delta_\varphi-\nu)\|\varphi\|^2.
\tag{6}
\]

Thus \(\Delta_\varphi=\nu\) makes \(\Box\varphi\) a local null field. The preceding theorem applies to any number of these scalars, mixed with at most two arbitrary insertions. The scalar shortening equation is the familiar one discussed, for example, in [Giombi–Kirilin, Introduction](https://d-nb.info/1120866766/34); the extension to the present weak-axiom mixed-word family follows from the argument above, rather than an assumed full Hilbert-space theory.

For these scalars one can also determine their own all-point correlators directly. Work first in a minimal dimension-zero central sector, as supplied by [the finite central-algebra result](cft-specific-route.md), and choose real scalar components with two-point matrix \(g_{ab}\). Zero directions decouple; the nonzero directions can be normalized. This sector restriction is unnecessary if the identity is the only dimension-zero field.

For \(\varphi_a(x)\varphi_b(y)\), the harmonic possibilities in (3) have relative degree \(\lambda=E-2\nu\). A singular harmonic term has

\[
E-2\nu=-\ell-2\nu,
\qquad E=-\ell.
\]

Positive energy leaves only \(E=0\), \(\ell=0\). Therefore the sole singular term is

\[
\varphi_a(x)\varphi_b(y)
=g_{ab}|x-y|^{-2\nu}\mathbf1
+\text{a regular harmonic expansion in }x-y.
\tag{7}
\]

The regular expansion has nonnegative integer radial degree. The separated-spectrum/source normality results make its remainder analytic across the coincidence when all other insertions stay separated; no coincident-point distribution is being postulated.

Fix the other scalar insertions and subtract from an \(n\)-point function the sum

\[
\sum_{j=2}^{n}
g_{a_1a_j}|x_1-x_j|^{-2\nu}
G_{n-2}(x_2,\ldots,\widehat{x_j},\ldots,x_n).
\tag{8}
\]

As a function of \(x_1\), the difference is harmonic with removable singularities at all other insertions. Conformal covariance gives decay at infinity as \(|x_1|^{-2\nu}\). It is therefore an entire harmonic function tending to zero, and the mean-value property makes it zero. Induction gives precisely Wick's rule, with odd correlators zero.

For a nontrivial dimension-zero algebra, the argument applies in each of its finitely many positive sectors. The scalar-only hierarchy is a finite positive sector sum of these Gaussian hierarchies. This does not assert positivity of the arbitrary fields outside the polyharmonic family.

The companion [free-scalar transfer argument](free-scalar-transfer.md) derives oscillator relations on the original one-field Hilbert space and gives an explicit polynomial bound on the interval operator quantities. That bound provides a concrete mechanism for controlling primary growth in this shortened case.
