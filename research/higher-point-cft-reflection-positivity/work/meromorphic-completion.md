# Meromorphic completion of a conformal module

Status: explicit representation-level model and limitation, 2026-11-15; not independently reviewed. A meromorphic extension permits an exact full-\(\mathfrak{sl}_2\) invariant, and more generally a positive lowest-weight sector absent from the original positive-positive Hilbert tensor product. This does not construct a CFT hierarchy or identify the extension with the source's single-pair OPE completion. It explains why full generator covariance alone need not eliminate a formal boundary contribution, and why the topology of the completion matters.

This follows the [conformal intertwiner analysis](conformal-intertwiner.md) and the [radial semigroup example](semigroup-seed.md). The fixed problem is still the [all-point proposition](../input/108-higher-point-cft-reflection-positivity.md), not merely a representation construction.

## Positive and negative module

On one complex variable, use

\[
L_-^{(h)}=\partial_z,\qquad
L_0^{(h)}=z\partial_z+h,\qquad
L_+^{(h)}=z^2\partial_z+2hz.
\tag{1}
\]

For \(h>0\), the holomorphic lowest-weight module has orthonormal functions

\[
e_n^+(z)=\sqrt{\frac{(2h)_n}{n!}}z^n,
\qquad n\geq0.
\]

Here \(L_0e_n^+=(h+n)e_n^+\), and \(L_+\) and \(L_-\) are mutual adjoints. The standard Hilbert completion is a reproducing-kernel space of holomorphic functions on the unit disk.

Allow also the meromorphic, or branched meromorphic, functions

\[
e_n^-(z)=\sqrt{\frac{(2h)_n}{n!}}z^{-2h-n}.
\]

They span an invariant highest-weight module:

\[
\begin{aligned}
L_0e_n^-&=-(h+n)e_n^-,\\
L_-e_n^-&=-\sqrt{(n+1)(n+2h)}e_{n+1}^-,\\
L_+e_n^-&=-\sqrt{n(n+2h-1)}e_{n-1}^-.
\end{aligned}
\tag{2}
\]

When \(2h\) is not an integer, choose a branch on a simply connected punctured domain. For \(h=1/2\), these are the ordinary negative Laurent monomials \(z^{-n-1}\). Their highest-weight vector is \(z^{-1}\), with energy \(-1/2\). Thus the holomorphic and negative-Laurent sectors are both exact Lie-algebra modules; the latter is additional to the positive holomorphic module.

## Relation to the birth–death vector

For \(h=1/2\), the Jacobi generator in the semigroup example is

\[
D=3L_0-\sqrt2(L_++L_-)+\tfrac12I.
\tag{3}
\]

Set \(a=1/\sqrt2\), \(\xi=(z-a)/(1-az)\), and

\[
(Uf)(z)=\frac{\sqrt{1-a^2}}{1-az}f(\xi).
\]

The example's eigenfunctions give

\[
U^{-1}DU=L_0+\tfrac12I.
\]

The formal vector \(w_n=2^{n/2}\) has generating function \(F_w(z)=(1-\sqrt2z)^{-1}\). Direct substitution gives

\[
U^{-1}F_w(\xi)=-\xi^{-1}.
\tag{4}
\]

Thus its formal zero eigenvalue for \(D\) corresponds to the negative highest-weight vector of the underlying \(h=1/2\) module, shifted by \(+1/2\). The pole was inside the original holomorphic disk and remains outside the Hilbert space. This identifies the formal mechanism; it does not make the shifted operator itself a dilation generator in the same Lie-algebra representation.

## Exact invariant tensor

Take the negative sector of weight \(h\) in variable \(z\) and the positive sector of the same weight in variable \(w\). In their formal coefficient completion,

\[
\begin{aligned}
\Omega_h(z,w)
&=\sum_{n\geq0}e_n^-(z)e_n^+(w)\\
&=z^{-2h}\sum_{n\geq0}\frac{(2h)_n}{n!}(w/z)^n\\
&=(z-w)^{-2h}.
\end{aligned}
\tag{5}
\]

The series converges normally on compact subsets of \(|w|<|z|\), with a local branch if needed. For the diagonal generators

\[
\mathbb L_a=L_a^{(h,z)}+L_a^{(h,w)},
\]

one has the exact identities

\[
\mathbb L_-\Omega_h
=\mathbb L_0\Omega_h
=\mathbb L_+\Omega_h=0.
\tag{6}
\]

The equal-weight tensor is therefore a full-generator invariant, with no artificial scalar shift. At \(h=1/2\), it is simply the Cauchy kernel \(1/(z-w)\). Its only pole after resummation is the collision diagonal, rather than a fixed additional point in the configuration domain. Thus an interior pole in the separate one-variable representation is not intrinsically fatal to a meromorphic function on the configuration space of two distinct points.

The tensor in (5) has norm squared \(\sum_n1\) in the negative-positive Hilbert tensor product and is not a Hilbert vector. It is the canonical contragredient pairing, equivalently the identity operator written as a formal tensor. This observation is essential: an invariant pairing between a representation and its dual is familiar and does not by itself exhibit an anomalous physical intermediate state.

## Positive lowest-weight sector

There is also an exact unequal-weight version. Use weight \(h_1>0\) in the negative factor, weight \(h_2>h_1\) in the positive factor, and put

\[
j=h_2-h_1>0,\qquad
F(z,w)=(z-w)^{-2h_1}.
\]

Then

\[
\mathbb L_-F=0,\qquad
\mathbb L_0F=jF,\qquad
\mathbb L_+F=2jwF.
\tag{7}
\]

More generally,

\[
\begin{aligned}
\mathbb L_-(w^nF)&=nw^{n-1}F,\\
\mathbb L_0(w^nF)&=(n+j)w^nF,\\
\mathbb L_+(w^nF)&=(n+2j)w^{n+1}F.
\end{aligned}
\tag{8}
\]

Multiplication by \(F\) therefore embeds the lowest-weight module of weight \(j\) into this meromorphic tensor completion. Its lowest energy \(h_2-h_1\) lies below the bottom \(h_1+h_2\) of the original positive-positive tensor spectrum.

This sector is sometimes even an ordinary vector in the negative-positive Hilbert tensor product. In normalized bases, the coefficients of \(F\) are

\[
\sqrt{\frac{(2h_1)_n}{(2h_2)_n}}.
\]

Their squared sum is finite exactly when \(j>1/2\), in which case the binomial/Gauss sum gives

\[
\|F\|^2
=\sum_{n\geq0}\frac{(2h_1)_n}{(2h_2)_n}
=\frac{2h_2-1}{2j-1}.
\tag{9}
\]

This is a statement about a tensor product with a highest-weight, negative-energy factor. It does not put the vector in the original positive-positive Hilbert tensor product.

## Local analytic completion with radial evolution

There is a precise local topology in which the extra sector really is a completion of positive-positive polynomials, while the full Lie algebra and all positive radial times remain well defined. This is stronger than merely adjoining a meromorphic summand algebraically.

Fix \(0<c<1\), and let

\[
\mathcal U_c
=\{(z,w):\operatorname{Re}z>0,\ |z|<1,\ |w|<c|z|\}.
\]

Let \(X_c\) be the closure of \(\mathbb C[z,w]\) in the compact-open topology of \(\mathcal O(\mathcal U_c)\). It is a complete locally convex space. Each diagonal generator in (1) is a continuous differential operator on \(\mathcal O(\mathcal U_c)\), preserves the polynomial subspace, and hence preserves \(X_c\).

The radial evolution

\[
(S_tf)(z,w)
=e^{-(h_1+h_2)t}f(e^{-t}z,e^{-t}w),
\qquad t\geq0,
\]

is continuous on this space because \(\mathcal U_c\) is preserved by the contraction and compact sets map to compact sets. It preserves polynomials and therefore \(X_c\). On the original positive-positive polynomial module its energies are \(h_1+h_2+m+n\).

Nevertheless,

\[
F(z,w)=(z-w)^{-2h_1}\in X_c.
\]

To see this directly, choose the right-half-plane branch of \(z^{-2h_1}\), expand \((1-w/z)^{-2h_1}\), and truncate its normally convergent series. Each resulting coefficient is a power \(z^{-2h_1-n}\), holomorphic in the right half-plane. On every compact projection in that half-plane it can be uniformly approximated by ordinary polynomials in \(z\). For example, enclose the compact projection in a disk \(|z-R|<R\) with \(R>0\), and use the Taylor series at \(R\). Combining a finite number of those polynomial approximations with the truncated \(w\)-series approximates \(F\) uniformly on the original compact set. A compact exhaustion gives convergence in \(X_c\).

The same argument applies to \(F/z^N\) for every integer \(N\geq0\). Multiplying its polynomial approximants by \(z^N\) proves that \(F\) can be approximated using only monomials of total degree at least \(N\). Choosing a new cutoff above the previous approximant's degree gives successive finite high-energy blocks converging to \(F\). Continuity of the differential operators gives simultaneous convergence of every finite generator derivative.

In this completion, equations (7)–(8) hold as actual identities of holomorphic functions, and

\[
S_tF=e^{-(h_2-h_1)t}F.
\]

For equal weights, the high-energy polynomial blocks thus approximate a full-generator invariant which the positive Hilbert spectrum does not contain, while the same radial semigroup extends for every \(t\geq0\). For unequal weights, they approximate the extra positive lowest-weight sector.

This construction does not preserve the Hilbert topology, nor does positivity of the Hilbert semigroup imply preservation of its spectrum in this weaker completion. The full Lie algebra acts continuously, but the domain \(\mathcal U_c\) is not invariant under arbitrary finite Möbius transformations, so it does not supply a global conformal-group action on one fixed function space. Local covariance is meaningful wherever a transformed patch remains in the domain.

It also does not supply the two absolute scalar OPE sums of the seed problem. In particular, the integer-spaced polynomial spectrum here does not contradict the restricted lattice seed theorem: a sequence of finite-block approximants is not a single coefficient system with both required absolute iterated sums. Establishing those sums with one common primary field and actual fixed-pair coefficients remains a separate condition.

## Analytic completion obstruction

The construction above gives a genuine completion on a restricted radial patch, but it does not identify that topology with the completion needed by the CFT axioms. Enlarging the configuration domain introduces a concrete obstruction.

For \(h=1/2\), the negative Laurent function \(z^{-1}\) cannot be a locally uniform limit of holomorphic positive-mode polynomials on a full annulus surrounding zero. Integrating on a circle gives zero for every polynomial and \(2\pi i\) for \(z^{-1}\). The same obstruction applies directly to the tensor kernel: fix \(w=w_0\) and a small circle around \(w_0\) inside the disk. Every function in the original positive-positive holomorphic tensor realization has zero contour integral in \(z\), while

\[
\oint\frac{dz}{z-w_0}=2\pi i.
\tag{10}
\]

Thus \(1/(z-w)\) is not a compact-open limit of positive-positive coherent tensors on the whole distinct-point configuration domain inside the bidisk. For higher integral pole order, a polynomial factor inside the contour detects the corresponding Laurent coefficient. Nonintegral powers additionally require attention to the chosen branch and monodromy.

On a smaller simply connected patch that does not enclose the pole, polynomial approximation is possible, and the contour obstruction is absent. This is exactly the distinction between local analytic approximability and a single global holomorphic completion. The high-block construction in [the intertwiner note](conformal-intertwiner.md) also operates on such controlled complex compact sets.

The target CFT axioms give real-analytic correlators away from coincident physical insertions, and scalar single-pair convergence with spectators. They do not immediately identify the auxiliary coherent variables \(z,w\) with two physical insertions, nor do they provide a locally uniform vector-valued limit on every loop used in (10). Therefore this residue argument is not a proof that every CFT boundary mechanism is excluded. Conversely, treating the variables as physical points merely because the final singularity resembles a collision would be an extra identification, not a construction.

## Remaining meaning

The representation calculation answers a limited question positively: there is an exact full-\(\mathfrak{sl}_2\) covariant meromorphic extension containing a zero-energy invariant and, for unequal weights, a positive lowest-weight sector absent from the original positive-positive Hilbert spectrum. Its formulas are analytic on the appropriate noncoincident patches.

It also identifies the limitation precisely. The invariant is the canonical negative-positive pairing. The enlarged sector is obtained by a restricted-patch analytic completion with all positive radial times, but not by the natural global holomorphic completion of positive-positive states. To realize the original boundary phenomenon, one still needs actual primary intertwiners of one fixed field, actual fixed-pair OPE coefficients, and a convergence topology allowed by the all-point axioms that reaches this extension without violating crossing or the physical analyticity domain. None of those identifications follows from (5) or (8). No negative higher-point Gram test has been obtained.
