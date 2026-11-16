# Rank-one active sector and the first endpoint Ward step

Status: the rank-one active invariant hierarchy supplies a genuine unique geometric stress-tensor direction, but the first higher-spin endpoint action remains unproved. Its subsequent polynomial elimination is finite and requires no higher-point positivity once the correctly normalized projected Ward identity is available. A sign qualification in translating the displayed polynomial formula makes a direct derivation necessary. Recorded 2026-11-15; not independently reviewed. This is a bounded continuation of [the finite higher-spin Ward note](higher-spin-finite-ward.md), not a classification result.

## Rank-one hypothesis

Use the established active current algebra and its unit current \(u\). Let \(Q_u\) be its normalized partial conformal action and \(R=G-Q_u\). Restrict to the invariant local hierarchy

\[
\mathcal A=\ker D_R.
\]

On this hierarchy, \(Q_u\) is the geometric conformal action. The [invariant-class factorization theorem](invariant-sector-factorization.md) separates it from the complementary invariant hierarchy within each central vacuum sector without clustering.

Assume the active spin-two algebra is one dimensional. The already established Peirce-zero property excludes ambient zero-charge spin-two fields from \(\mathcal A\): for such a field \(I\), \(D_uI=0\) while \(DI=4I\), so \(D_RI=4I\). Thus \(I\cap\mathcal A=0\). Rank one therefore does imply uniqueness of the spin-two primary direction in this invariant active hierarchy. Ambient zero-flux fields are not an obstruction here.

This removes the particular spin-two multiplicity obstruction to matching two even-current series by their stress-tensor coefficient. It does not specify higher-spin multiplicities, mixed current three-point coefficients, or the endpoint action on a chosen formal bilocal series.

## Finite part of the literature argument

[Alba–Diab, Section 3](https://arxiv.org/html/1510.02535v1#S3), starts with a projected charge action on a bosonic current series, separates an even-current series from an odd-current remainder, and then uses finite polynomial Ward identities to eliminate the odd remainder. The conversion to that projected endpoint action is the input needed here. Their later comparison of even series uses uniqueness of the stress tensor, now available under the stated rank-one hypothesis. None of the polynomial linear algebra below requires full reflection positivity.

In four dimensions the relevant polynomial basis is

\[
F_k(p,q)=\sum_{i=0}^{k}(-1)^i\binom{k}{i}^{\!2}p^iq^{k-i}.
\tag{1}
\]

It satisfies the exact finite identities

\[
F_k(q,p)=(-1)^kF_k(p,q),
\qquad
F_k(-q,q)=\binom{2k}{k}q^k\ne0\quad(q\ne0).
\tag{2}
\]

For fixed even \(s\), the even-index polynomials

\[
(p+q)^{s-k}F_k(p,q),\qquad 0\leq k\leq s,\quad k\text{ even},
\tag{3}
\]

are linearly independent. In a relation among them, setting \(p=-q\) kills every term except \(k=s\). Remove that coefficient, divide by \((p+q)^2\), and repeat. Hence any polynomial Ward identity whose other terms are antisymmetric under \(p\leftrightarrow q\) forces every coefficient in (3) to vanish. This is the usable finite parity-elimination step.

All quantities in this test can be obtained from finite current three-point structures and the finite charge action. Positivity is needed only to turn vanishing finite one-field projections into null local fields, after which all-point null decoupling applies. No norm of a long word is required at this stage.

## A displayed-sign qualification

The source's displayed equation (3.17) contains the driving term

\[
\gamma(p^{s-1}-q^{s-1})F_1(p,q).
\tag{4}
\]

But (1) gives \(F_1=q-p\). For even \(s\), expression (4) is symmetric, so the even-coefficient vanishing does not follow from the displayed formula literally. For example, at \(s=4\), direct polynomial arithmetic gives

\[
\begin{aligned}
0={}&(p^3-q^3)F_1(p,q)
+\frac3{10}(p+q)^4F_0(p,q)\\
&+\frac9{14}(p+q)^2F_2(p,q)
+\frac2{35}F_4(p,q).
\end{aligned}
\tag{5}
\]

Thus a nonzero even solution exists for this transcription in the shared \(p,q\) and polynomial conventions (1). With \(p^{s-1}+q^{s-1}\) instead, the driving term is antisymmetric and the elimination by (2)–(3) works. The orientation and momentum conventions behind the source's Ward derivation have not been rederived here, so this calculation does not establish an error in the source or a counterexample to its theorem. It establishes that the displayed transcription cannot be used directly with (1) to obtain the desired vanishing. A fresh finite Ward derivation must settle the convention before this step is imported.

## Exact remaining input

For a selected formal bosonic series \(B\), the needed intermediate assertion is a coefficientwise identity of the form

\[
Q_sB
=(\partial_1^{s-1}+\partial_2^{s-1})\widetilde B
+(\partial_1^{s-1}-\partial_2^{s-1})B',
\tag{6}
\]

where \(\widetilde B\) contains even currents, \(B'\) contains odd currents, and their probe coefficients are matched to the free polynomial structures with one consistent normalization. Bare finite current closure establishes only a finite derivative expansion for each individual current. It does not establish the relations among different Taylor levels required by (6).

An analytic limit of an infinite current sum would require a new convergence argument. It can instead be avoided: define the projection and (6) on each finite local Taylor coefficient, derive the relevant projected three-point identities directly, and test each residual finite field in the one-field positive form. Such a derivation would use only finite Ward data and would then propagate to all prescribed correlators by null decoupling. The source's assertion that a charge commutes with its lightcone extraction is therefore not an unavoidable need for full reflection positivity, but it cannot presently be substituted for this missing finite derivation.

The strongest established conclusion is consequently limited and precise. Rank one supplies the unique geometric spin-two direction needed by the active hierarchy. The parity elimination, once the correctly signed polynomial Ward identity is supplied, is finite and compatible with the weak axioms. The derivation of (6), its correctly normalized odd-current test, and the resulting endpoint identity have not been completed here. No global bilocal, clustering, or full reflection positivity is added to bridge that gap.
