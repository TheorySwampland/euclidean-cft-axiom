# Fractional-spectrum density

Status: complete analytic boundary result, 2026-11-15; not independently audited. The original CFT proposition remains unresolved. This note explains why the coefficient-extraction method in [the conditional all-point theorem](separated-spectrum-cft.md) encounters a qualitative obstruction as soon as a fixed pair reaches infinitely many primary dimensions modulo integers.

## Spectrum

Let \(\Lambda\subset[0,\infty)\) be locally finite and suppose it contains

\[
\Delta_j+\mathbb Z_{\geq0}
\]

for infinitely many \(\Delta_j\) with distinct fractional parts. It is enough to contain a tail of each displayed progression. As established in the integer-descendant-tower section of [the conditional theorem](separated-spectrum-cft.md), a fixed primary pair with infinitely many accessible fractional classes has this property: translation of the source pair makes every output descendant level nonzero for some source shape.

Let \(N_\Lambda(R)=\#(\Lambda\cap[0,R])\), counting distinct energies. Then

\[
\frac{N_\Lambda(R)}R\longrightarrow+\infty.
\tag{1}
\]

Indeed, choose any \(m\) distinct fractional classes. Their progressions are disjoint and contribute at least \(mR-C_m\) energies below \(R\). Thus \(\liminf N_\Lambda(R)/R\geq m\), and \(m\) is arbitrary. Deleting any fixed bounded initial segment does not change (1). This statement needs no quantitative control on how fast the classes appear or how closely their fractional parts approach one another.

## Dense high-energy span

Put \(H_a=\{z\in\mathbb C:\Re z>a\}\), and equip \(\operatorname{Hol}(H_a)\) with uniform convergence on compact sets.

**Proposition.** If a locally finite \(\Lambda\subset[0,\infty)\) satisfies (1), then, for every \(M<\infty\),

\[
\overline{\operatorname{span}\{e^{-\lambda z}:
           \lambda\in\Lambda,\ \lambda>M\}}
       =\operatorname{Hol}(H_a).
\tag{2}
\]

In particular, any holomorphic target, including a fixed low-energy exponential, can be approximated on each complex compact subset by finite sums whose energies all exceed \(M\). A sequence can approximate on an exhausting sequence of compact sets, with its minimal energy tending to infinity. All finite derivatives converge locally uniformly as well, by Cauchy's formula.

### Proof

If the closed span were proper, Hahn–Banach would give a nonzero continuous complex linear functional \(L\) annihilating all its generators. Continuity supplies a compact \(K\Subset H_a\) and \(C<\infty\) such that

\[
|L(f)|\leq C\sup_K|f|.
\tag{3}
\]

The Fourier–Borel transform

\[
G(\zeta)=L(z\mapsto e^{-\zeta z})
\]

is entire. For \(R_K=\max_{z\in K}|z|\), (3) gives

\[
|G(\zeta)|\leq C e^{R_K|\zeta|}.
\tag{4}
\]

Thus \(G\) is of finite exponential type, and it vanishes at every \(\lambda\in\Lambda\) above \(M\). A nonzero entire function satisfying (4) has \(O(R)\) zeros in \(|\zeta|\leq R\), counted with multiplicity. For completeness, factor out its finite-order zero at the origin and apply Jensen's formula at radius \(2R\): every remaining zero in the radius-\(R\) disk contributes at least \(\log2\), while the circle average of \(\log|G|\) is \(O(R)\). Equation (1) therefore forces \(G\equiv0\). The elementary zero-count consequence is also given in the section on zeros of entire functions of exponential type in [Kolountzakis's Fourier-transform lectures](https://fourier.math.uoc.gr/~mk/gprobab0607/ft.pdf).

Differentiating \(G\) at the origin now shows \(L(z^n)=0\) for all \(n\). Polynomials are dense in \(\operatorname{Hol}(H_a)\), by polynomial approximation on an exhaustion by compact convex sets. Hence \(L=0\), the required contradiction.

The same argument works on any domain on which polynomials are dense; the half-plane is the domain needed for radial Dirichlet series.

## Extraction obstruction

Fix \(\lambda_0\in\Lambda\). There is no continuous linear functional on \(\operatorname{Hol}(H_a)\) satisfying

\[
L(e^{-\lambda z})=\mathbf1_{\lambda=\lambda_0}
\qquad(\lambda\in\Lambda).
\tag{5}
\]

Such an \(L\) would vanish on the dense high-energy span in (2) and therefore vanish identically. This excludes an extractor bounded by any fixed compact holomorphic seminorm, including any finite collection of compact contours, bounded imaginary-time intervals, or derivative seminorms on compact subsets.

The same conclusion follows directly from the zero-count argument even without invoking polynomial density: the entire function \(G\) associated with an extractor would have superlinearly many zeros but satisfy \(G(\lambda_0)=1\).

This obstruction does not contradict uniqueness of an absolutely convergent Dirichlet expansion. The coefficient map on that narrower space uses its asymptotic behavior as \(\Re z\to+\infty\), or a stronger topology controlling coefficients. It need not be continuous in the topology of compact convergence on the half-plane.

## CFT implication

The accessible spectrum of each fixed pair has a sharp dichotomy relevant to this method:

* Finitely many output-primary dimensions modulo integers give uniform separation of distinct accessible energies and the complete conditional positivity theorem.
* Infinitely many fractional classes give (1), dense high-energy scalar spans, and the failure of every compactly continuous scalar coefficient extractor.

Thus allowing a slowly increasing number of fractional classes does not preserve a compact analytic extraction argument. Even arbitrarily slow divergence of \(N_\Lambda(R)/R\) already destroys (5). This is stronger than the failure of a uniform Ingham constant: a single exact coefficient cannot be extracted continuously in that topology.

The proposition concerns freely chosen scalar coefficients on the accessible energy set. It does not make those coefficients the canonical coefficients of a fixed CFT source pair; it does not supply their tensor dependence, conformal intertwiners, or crossing relations. For a fixed source shape some accessible levels may vanish, and the density statement does not assert otherwise. The spectrum above is the shape-independent accessible set used in the conditional theorem.

Qualitative density alone gives no estimate on the product of the approximation error and a power of the weighted absolute coefficient sum. A separate [fixed-spectrum interpolation argument](fixed-spectrum-approximation.md) now supplies exactly that estimate for every spectrum containing infinitely many integer tails with distinct fractional classes. It therefore transports the abstract negative-kernel construction to every such fixed spectrum. The actual fixed-pair normalization, conformal descendant linkage, and mixed-field consistency remain possible sources of a positivity proof.
