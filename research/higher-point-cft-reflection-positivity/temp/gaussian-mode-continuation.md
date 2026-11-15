# Continuation from the Gaussian transition rule

Working derivation, 2026-11-15, retained as the original continuation outline. The argument is now completed in [the generalized-free factorization theorem](../work/gaussian-factorization.md), including the global commutator, domains of the mixed mode identity, residual pair closure, and all-point factorization. Prospective language below records its earlier form. The unrestricted reflection-positivity problem remains open.

## Global cylinder commutator

For a scalar \(\psi\) of Gaussian self-four-point type, every finite-state matrix coefficient has cylinder time frequencies in

\[
S=\{\pm(\delta+N):N\geq0\}.
\]

At angular degree \(\ell\), only \(N=\ell+2n\) occurs; at the harmonic endpoint only \(n=0\) occurs. Each fixed frequency coefficient between fixed finite-energy probes is a finite spherical polynomial, since the intermediate energy is fixed and locally finite.

For homogeneous probes \(u_h,v_k\), factor the common-time phase out of the quadratic-form commutator. Its relative-time distribution, after subtracting the vacuum c-number, still has frequencies in \(S\). This holds for both orderings: the frequency of the \(\psi\) acting on either external probe is governed by the new selection rule.

Smear the angles in a compact region with separation \(\theta\leq\theta_0<\pi\). The common-chart theorem makes this residual distribution zero for

\[
|t|<2\pi-\theta_0.
\]

That interval has length greater than \(2\pi\). Split the time distribution as

\[
C(t)=e^{i\delta t}F_+(t)+e^{-i\delta t}F_-(t),
\]

where \(F_+\) is a periodic distribution with nonnegative integer frequencies and \(F_-\) has nonpositive integer frequencies. Polynomial spectral growth from the fixed-input cylinder estimate makes this split legitimate in tempered distributions.

If \(2\delta\notin\mathbb Z\), compare \(C(t)\) and \(C(t+2\pi)\) on the nonempty overlap of their zero intervals. The two phase factors are distinct, so each summand vanishes there. The one-sided-frequency uniqueness lemma from the rigidity note makes both summands zero for all times. If \(2\delta\in\mathbb Z\), the entire distribution is quasiperiodic with period \(2\pi\), so an interval longer than that already determines it to be zero.

This proves the commutator for all times on the angular open region. Extract each fixed time frequency; its coefficient is a finite angular polynomial and vanishes on an open angular set. It consequently vanishes everywhere, including the antipodal set. This last step is needed: vanishing off the antipodal set alone would not exclude a distribution supported there.

The result should be the global cylinder c-number commutator on finite-energy probes, and then on the smooth-\(D\) product domain by the radial graph bounds.

## Oscillator mode and Hilbert factor

The one-particle scalar module has energies

\[
\omega_{n\ell}=\delta+\ell+2n
\]

and one copy of each allowed spherical harmonic. Its vacuum two-point function fixes positive coefficients \(c_{n\ell}\); at shortening, discard zero-norm modes. Define raising and lowering modes directly from the fixed frequency and angular matrix entries. Each maps the algebraic finite-energy domain to itself, since its energy shift is fixed. There are only finitely many lowering modes on an input below any given energy.

Extract both time frequencies and angles in the global commutator. The intermediate states at each selected frequency are finite, so this identifies ordinary mode products without interchanging two infinite sums. After normalization by \(c_{n\ell}^{1/2}\), obtain

\[
[a_i,a_j^\dagger]=\delta_{ij}I,
\qquad [a_i,a_j]=[a_i^\dagger,a_j^\dagger]=0.
\]

If a candidate mode has zero vacuum coefficient, positive energy and the same creation/annihilation induction make it zero on the entire finite-energy domain.

Let \(\mathcal K\cap\mathcal D=\bigcap_i\ker a_i\cap\mathcal D\). Induct over the locally finite energy levels. At a fixed energy, the orthogonal complement of the finite span of creator images from lower energies is exactly this joint kernel. Repeated lowering terminates because every mode has energy at least \(\delta\). The CCR then identify all creator monomials with symmetric Fock vectors and give

\[
\mathcal H\simeq\mathcal F_s(\mathcal H_1(\psi))\otimes\mathcal K,
\qquad
D=d\Gamma(d_1)\otimes1+1\otimes D_{\mathcal K},
\qquad D_{\mathcal K}\geq0.
\]

The conformal Ward action on a fixed mode is a finite linear combination of modes, with energy shifted by at most one and angular degree shifted by a bounded amount. For a real skew conformal generator \(X\), the relation \([X,a_i]\Omega=0\) excludes every creator contribution, since the one-particle vectors are independent and \(X\Omega=0\). Adjointness excludes the converse mixing. Hence \(\mathcal K\) is conformally invariant. The finite-energy analytic-vector argument should integrate the factorization to the conformal group.

The existing Gaussian tensor estimates would then apply to every forced finite local Wick jet on the entire Hilbert space, with \(\mathcal K\) as a nonnegative-energy spectator. Identify its matrix with the Wick operator by the already established all-point regular coefficient construction between finite probes; do not infer this solely from its vacuum vector.

## Mode-vacuum field commutant

For a finite local field \(A\) whose state lies in \(\mathcal K\), all annihilation terms in \(\psi(x)A(0)\) vanish. The remaining terms have radial power \(\ell+2n\) and angular harmonic degree \(\ell\), hence are ordinary homogeneous polynomials. Literal single-pair convergence, polynomial complexification, and exact local-null decoupling should give an all-point analytic collision remainder, with no singular part at all. The mixed pair is already separated by the new theorem, so spectator descendant operations can use the established separated-spectrum lemma.

This gives a zero local quadratic-form commutator between \(\psi\) and \(A\). The individual covariant closures for arbitrary bosonic tensor fields, supplied by the spinning extension, transport it to every common-chart pair. Mixed two-field boundary distributions on finite inputs exist by Cauchy–Schwarz between their respective fixed-input outgoing spectral bounds; no common product domain for arbitrary \(A\) is assumed.

The same quasiperiodic argument above should extend this mixed commutator globally: vary the time of \(\psi\), whose two orderings both have spectrum \(S\), regardless of the spectrum of \(A\). Each fixed frequency again has finite angular coefficients. Extracting the \(\psi\) modes gives

\[
[a_i,A(f)]u=[a_i^\dagger,A(f)]u=0,
\qquad u\in\mathcal D.
\]

The left mode can act on \(A(f)u\): the fixed-input cylinder estimate makes this output smooth in \(D\), and the oscillator has a number/energy bound. The opposite order is defined because the mode maps \(\mathcal D\) to itself. This domain explanation is essential.

It follows on algebraic creator inputs that \(A(f)=1\otimes A_{\mathcal K}(f)\). In particular, the pair vector of two \(\mathcal K\)-fields lies in \(\mathcal K\). One way to establish that last statement is to test its three-point coefficients against a state with a nonzero Fock excitation: the commutant identity makes all Taylor coefficients in the second insertion zero, and analytic uniqueness gives zero at arbitrary pair positions. Conformal invariance of \(\mathcal K\) keeps the Taylor input states there. Hermiticity of the three-point data should also show closure under the local adjoint.

## All-point factorization without harmonicity

There is a route that avoids trying to apply a Liouville theorem to a long scalar. Prove

\[
G(\psi(x_1),\ldots,\psi(x_r),A_1(y_1),\ldots,A_n(y_n))
=G_{\rm Wick}(\psi(x_1),\ldots,\psi(x_r))
G(A_1(y_1),\ldots,A_n(y_n))
\]

for mode-vacuum fields \(A_j\), by induction on \(n\).

For \(n\leq2\), bounded-insertion positivity already identifies the actual correlator with its Hilbert product. The inner \(\mathcal K\)-pair vector and the Fock mode action give the displayed factorization on a nested seed, hence everywhere by analyticity. Pure \(\psi\) rigidity gives \(n=0\).

For \(n\geq3\), choose two primary \(\mathcal K\)-fields close together and expand only that pair. Its full pair vector lies in \(\mathcal K\); after finite exact-energy aggregation every local output coefficient is therefore a finite \(\mathcal K\)-field. Apply the induction hypothesis to each reduced correlator. Its descendant outputs are covered by differentiating the previously established lower-\(n\) identity; the Wick factor has no dependence on the \(y\) positions, so those derivatives do not introduce extra terms. The original absolute single-pair sum then proves the identity in an open configuration set. Analyticity propagates it, and derivatives extend it to all finite \(\mathcal K\)-fields.

The finite-energy oscillator decomposition expresses every original local field as a finite sum of creator monomials on \(\mathcal K\)-fields. Creation is its regular OPE coefficient after subtracting finitely many annihilation terms. Successive finite coefficient extractions in the displayed factorization should give the all-point Wick-composite factorization, as in the harmonic endpoint note.

This would reduce full reflection positivity to the original correlators restricted to words of \(\mathcal K\)-fields. Do not automatically declare a newly chosen \(\mathcal K\) primary basis an independently admissible weak-CFT system: basis changes within growing degenerate primary spaces can affect the literal absolute primary grouping. The factorization and positivity equivalence can be stated inside the original hierarchy without that additional assertion.
