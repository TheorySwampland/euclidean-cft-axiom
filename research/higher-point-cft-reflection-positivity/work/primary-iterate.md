# Descendant-resummed primary iterate

Status: a derived six-point representation on a sufficiently contracted geometric seed, obtained on 2026-11-15; not independently reviewed. Every fixed primary's descendant contribution is a genuine low-point Hilbert vector, and the two iterated sums over primary labels reproduce the actual six-point function with absolute convergence at each successive stage. No simultaneous primary sum or positivity of the resulting six-point kernel is proved.

This uses [full-family transfer](family-transfer.md) and [five-point complex OPE normality](low-point-normality.md). It does not add resummed repeated-OPE convergence to the axioms: the limited reorganization below is justified from those results. The unresolved summation is now explicitly between infinitely many primary families.

The external triple fields in this representation are ordinary primary components. Internal descendants are fully included. If the final primary-cutoff bound is proved on an open primary configuration family, positivity for descendant test words follows afterward by finite differences; no unrestricted differentiated six-point OPE is assumed.

## Fixed-primary vector

Use standard radial coordinates for two triples. Let \(u\in\mathcal H\) be the actual pair state of two fixed fields in a reference configuration, and let \(P_k\) project onto the complete conformal family of primary \(k\). Write

\[
u_k=P_ku,\qquad u_{k,n}=P_{k,n}u.
\]

A contracted triple is denoted formally by

\[
W(\beta)=e^{-aD}\psi(e)e^{-\beta D}u,
\qquad a>0.
\tag{1}
\]

This denotes its actual point configuration and the known external scaling factors, not an assumed vector in \(\mathcal H\). For a fixed \(k\), however, define

\[
V_k(\beta)=
\sum_{n\geq0}
e^{-aD}\psi(e)e^{-\beta D}u_{k,n}.
\tag{2}
\]

For all sufficiently large \(\beta\), with a threshold independent of \(k\), (2) converges absolutely in Hilbert norm. Indeed, equation (16) of the family-transfer proof bounds the level-\(n\) transfer norm by a primary-dependent constant times a fixed power of \(n+1\) and \(R_d^{-n}\). Multiplication by \(e^{-\beta(\Delta_k+n)}\) makes the sum of the norms convergent when \(e^{-\beta}<R_d\). Thus

\[
V_k(\beta)=e^{-aD}\psi(e)e^{-\beta D}P_ku
\tag{3}
\]

is a genuine Hilbert vector, with the operator interpreted through its established family restriction. No sum over \(k\) has been taken in this statement.

Define \(W'(\beta')\) and \(V'_l(\beta')\) in the same way for the bra triple. On a nonempty open seed of pair shapes and remaining insertion positions, the reference source balls can be chosen with strict geometric margins on both sides of the reflection sphere.

## A damped descendant functional

Fix a primary \(k\), a vector \(u_k\in\mathcal H_k\), and a scalar correlator \(F_a(y)\) linear in the primary component \(A_{k,a}(y)\), with all other insertions fixed. Suppose this component vector is holomorphic on a polydisk whose closed radius-\(R\) subpolydisk has supremum norm \(M\).

At level \(n\), its Taylor coefficients define a finite linear functional \(\ell_n\) on the primary's descendant space. The already derived [all-point decoupling of local null fields](cft-specific-route.md) makes this functional well defined on the positive null quotient. The frame bound
\(\mathcal F_n\geq c_k(n+1)^{-d}P_{k,n}\), together with Cauchy estimates, gives

\[
\|\ell_n\|
\leq C_k M(1+n)^{(2d-1)/2}R^{-n}.
\tag{4}
\]

The exact power is unimportant; it comes from the frame loss and the polynomial number of multiindices. Consequently

\[
\mathcal L_{k,u,\beta}(F)
=\sum_{n\geq0}e^{-\beta(\Delta_k+n)}\ell_n(u_{k,n})
\tag{5}
\]

is an absolutely convergent analytic functional whenever \(e^{-\beta}<R\), and

\[
|\mathcal L_{k,u,\beta}(F)|
\leq C_{k,\beta,R}\|u_k\|M.
\tag{6}
\]

The constant can depend on \(k\); no bound on its primary dependence is needed for a fixed row. This functional performs precisely the descendant resummation of that primary block against the chosen spectators.

## Absolute row from a five-point OPE

For the ket primary \(k\), consider the five-point function

\[
F_{k,a}(y)
=B\!\left(W'(\beta'),
e^{-aD}\psi(e)A_{k,a}(y)\right).
\tag{7}
\]

The notation again includes the explicit radial scaling factors. Fuse the selected pair in the bra triple. There are three spectator positions: the remaining bra insertion, \(\psi\), and \(A_k(y)\). The low-point normality theorem supplies an \(\ell^1\)-valued holomorphic expansion in \(y\), retaining the bra primary-and-level groups \((l,m)\).

Its neighborhood in \(y\) can be chosen independently of the spectator label \(k\). This is the domain-uniformity statement of that theorem: the fused bra source labels and geometry are fixed, while only a spectator representation varies. Its norm bound is allowed to depend on \(k\).

Choose the bra pair at a fixed admissible reference contraction first. Further contraction multiplies its normalized groups by powers \(s^{\Delta_l+m}\) of modulus at most one, so this spectator neighborhood remains valid for all larger \(\beta'\). Choose \(\beta\) large enough for (5) on that neighborhood. This avoids a circular requirement that one pair must be indefinitely smaller than the other.

Apply \(\mathcal L_{k,u,\beta}\) to the five-point OPE. Equation (11) of the low-point normality note justifies the operation and gives

\[
\mathcal L_{k,u,\beta}(F_k)
=\sum_{l,m}
\left\langle V'_{l,m}(\beta'),V_k(\beta)\right\rangle,
\qquad
\sum_{l,m}
\left|\left\langle V'_{l,m}(\beta'),V_k(\beta)\right\rangle\right|
<\infty,
\tag{8}
\]

where \(V'_{l,m}\) is the finite bra primary-and-level reduced word. Each pairing on the right is the ordinary low-point Hilbert pairing: its ket descendant resummation converges in norm by (2), and the finite bra word is already in \(\mathcal H\).

For each fixed \(l\), the bra descendant series also converges absolutely in Hilbert norm once \(\beta'\) is sufficiently large, with a threshold independent of \(l\). Grouping its terms in (8) therefore gives

\[
\mathcal L_{k,u,\beta}(F_k)
=\sum_l\langle V'_l(\beta'),V_k(\beta)\rangle,
\qquad
\sum_l|\langle V'_l(\beta'),V_k(\beta)\rangle|<\infty.
\tag{9}
\]

The same construction with bra and ket exchanged uses a second fixed reference geometry. Its spectator neighborhood persists under further ket contraction. Thus both requirements can be met by choosing two finite lower bounds on \(\beta,\beta'\), without opposite nested-radius inequalities.

## Outer primary sum

The original six-point single-pair OPE on the ket side is absolutely convergent in its \((k,n)\) groups. Group those groups first by primary \(k\). The resulting \(k\)-term is exactly (5) applied to (7), by its finite descendant coefficients. Equation (9) identifies it with the absolutely convergent Hilbert row. Therefore

\[
\boxed{
B(W'(\beta'),W(\beta))
=\sum_k\left[
\sum_l\langle V'_l(\beta'),V_k(\beta)\rangle
\right].
}
\tag{10}
\]

The inner sum is absolutely convergent for each \(k\), and the outer sum of the absolute values of its completed rows is finite. Repeating the argument on the bra side gives

\[
\boxed{
B(W'(\beta'),W(\beta))
=\sum_l\left[
\sum_k\langle V'_l(\beta'),V_k(\beta)\rangle
\right],
}
\tag{11}
\]

with the corresponding two successive absolute-convergence statements.

All finite Gram matrices of the vectors \(V_k\), including a finite collection of different triple labels, are positive. This does not make (10) a positive kernel: neither
\(\sum_{k,l}|\langle V'_l,V_k\rangle|\) nor boundedness of the synchronous primary partial sums has been established.

The distinction is essential. The abstract constructions in this unit already show that equal successive absolute sums of positive finite Gram matrices need not equal the Hilbert norm of their summed coordinate vector. The present result preserves the actual conformal family vectors and common CFT coefficients, but does not remove that remaining primary-level issue.

## Primary cutoff criterion

The representation gives an alternative sufficient estimate involving only complete primary families. Set

\[
S_L(W)=\sum_{\Delta_k\leq L}V_k(W).
\tag{12}
\]

This is a finite sum of known Hilbert vectors, although each vector already includes all its source descendants. Its norm uses only the four-point Hilbert pairings in (10).

If \(\sup_L\|S_L(W)\|<\infty\) for every triple in the seed, then those triples have mixed reflection positivity. To see this, the actual four-point single-pair OPE gives convergence of \(\langle q,S_L(W)\rangle\) for every finite one-field probe \(q\), with the correct coefficient of \(W\). Density and the norm bound give weak convergence \(S_L(W)\rightharpoonup v_W\).

For fixed \(k\), the inner sum in (10) is now

\[
\lim_{L'}\langle S_{L'}(W'),V_k(W)\rangle
=\langle v_{W'},V_k(W)\rangle.
\]

Taking the outer primary limit in (10) yields
\(B(W',W)=\langle v_{W'},v_W\rangle\).
Lower-word states may be included by their established Hilbert vectors. Analytic propagation, finite differences, and compact smearing then give the usual six-point conclusion from an open seed.

The estimate concerns the actual source vectors and requires neither a trace bound nor a sum of absolute family norms. It is not claimed to be necessary, or to follow automatically from a bound for a different cutoff order. The original total-energy cutoff and the complete-primary cutoff can retain different cancellations under an unbounded field.

The subsequent [finite-level transfer formula](finite-level-transfer.md) gives an explicit stronger sufficient condition for absolute Hilbert convergence, retaining the weights \(\|P_ku\|\) of the actual source. Its remaining four-point quantities involve only normalized levels \(0,\ldots,2(d-1)\) of each primary. Their weighted sum is not yet bounded by crossing.

The later [real-configuration estimate](real-transfer-quantity.md) expresses that sufficient condition entirely through finite-level four-point values at one fixed real geometry, after an arbitrarily small exponential dimension loss. It does not bound the remaining primary sum.

The [primary-band refinement](primary-band-transfer.md) instead controls a whole primary-dimension interval in operator norm, using a finite-level four-point largest eigenvalue with no multiplicity factor. Its source-weighted criterion bounds the actual cutoffs in (12), including partial intervals. Its complete positive comparison shows why absolute summability of individual family vectors can be too strong even when those vectors are mutually orthogonal.

There is one useful algebraic distinction: the complete-family projection
\(\Pi_L=\sum_{\Delta_k\leq L}P_k\) commutes with \(P_\mu,K_\mu,D,M_{\mu\nu}\) on the one-field algebraic domain. Thus \(S_L=e^{-aD}\psi(e)e^{-\beta D}\Pi_Lu\), with the finite-family interpretation already proved, retains entire conformal modules. A total-energy cutoff cuts those modules. This does not make \(\Pi_L\) commute with the inserted field \(\psi\), and it gives no norm estimate by itself.

## Scope

The proof applies on a sufficiently contracted open geometric seed, for each fixed finite set of external field labels. Its only resummed infinite pieces before the outer primary sums are complete descendant towers within individually fixed primary families.

It identifies precisely where an additional estimate must act: on the interaction of infinitely many primary vectors \(V_k\), with their actual pair-source coefficients retained. Descendant resummation within one family is no longer an assumed step on this seed. Full simultaneous OPE convergence, a Hilbert vector for the entire triple, and unrestricted six-point reflection positivity remain unproved.
