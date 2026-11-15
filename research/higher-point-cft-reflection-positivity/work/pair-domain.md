# Actual pair and field domain

Status: an exact finite-output estimate and a sharper source-dependent sufficient criterion, recorded 2026-11-15; not independently reviewed. The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and its three-insertion milestone remain unresolved. No unprojected full-output operator bound is assumed or obtained here.

The input is the literal axiom package fixed by the [input guide](../input/README.md), particularly the established one- and two-insertion Hilbert space from Section 3 of the locked source. The result below improves the fixed-outgoing-primary restriction in [the intertwiner note](conformal-intertwiner.md): on an actual separated geometric seed it includes the complete source descendant expansion, arbitrary source spin, and every finite outgoing descendant sector. It still does not control output energy escaping with the source cutoff.

The subsequent [full-family estimate](family-transfer.md) controls the entire output descendant tower of any fixed primary multiplet, including spin and shortening. A Casimir frame bound and identity-OPE complexification give a common sufficient outgoing margin. It strengthens the finite-output estimate below to a fixed cutoff on primary dimensions while retaining every descendant, but supplies no bound uniform as that primary cutoff tends to infinity.

## Canonical source

Let \(D\) be radial energy on the established Hilbert space \(\mathcal H\), with an orthonormal homogeneous basis \(\{|A\rangle\}\), \(D|A\rangle=E_A|A\rangle\). The energy spectrum is locally finite, including multiplicity. For two fixed fields and a fixed admissible two-insertion geometry, write its actual Hilbert vector as \(u=v_{ab}\). Contracting the pair radially by \(e^{-\beta}\), and including its usual scaling factor, gives

\[
v_\beta=e^{-\beta D}u,\qquad \beta>0.
\tag{1}
\]

The total-dimension OPE truncations are exactly \(P_{\leq\Lambda}v_\beta\). Each primary-and-level group is finite, so changing to an orthonormal basis inside that group preserves the source's infinite grouping. No arbitrary replacement for the actual pair coefficients is made in (1).

Fix a primary field component \(\psi\) at a unit vector \(e\) and an outgoing annular margin \(a>0\). Write \(\psi^\sharp(e)\) for its radial adjoint, including the source's prescribed tensor-reflection factors; for a scalar this is \(\psi^\dagger(e)\). On finite-energy states define the matrix operator

\[
T_a=e^{-aD}\psi(e),\qquad
M_{AB}=\langle A|\psi(e)|B\rangle,
\tag{2}
\]

where matrix entries mean the prescribed three-point functions and descendant derivatives. Every column of \(T_a\) belongs to \(\mathcal H\): its norm is a separated four-point function involving \(\psi\) and one fixed finite-energy field. This construction does not assign an undamped point field to arbitrary Hilbert vectors.

The source's adjoint relation gives

\[
\overline{M_{AB}}
=\langle B|\psi^\sharp(e)|A\rangle.
\]

Consequently, for every fixed finite-energy basis vector \(A\) and every \(b>0\),

\[
\sum_B e^{-2bE_B}|M_{AB}|^2
=\left\|e^{-bD}\psi^\sharp(e)|A\rangle\right\|^2
<\infty.
\tag{3}
\]

This is another ordinary two-insertion norm, including when \(A\) is a descendant. It uses only the already positive four-point sector.

## Complete source tail at finite output energy

Fix an outgoing cutoff \(L\) and choose \(0<b<\beta\). Define the finite constant

\[
C_{L,a,b}^2
=\sum_{E_A\leq L}e^{-2aE_A}
\left\|e^{-bD}\psi^\sharp(e)|A\rangle\right\|^2.
\tag{4}
\]

For every finite source cutoff \(\Lambda\geq N\), Cauchy–Schwarz in the incoming basis yields

\[
\boxed{\quad
\left\|P_{\leq L}T_aP_{[N,\Lambda]}v_\beta\right\|
\leq C_{L,a,b}e^{-(\beta-b)N}\|u\|.
\quad}
\tag{5}
\]

Indeed, the \(A\)-th output coefficient before the factor \(e^{-aE_A}\) is

\[
\sum_{N\leq E_B\leq\Lambda}
\bigl(M_{AB}e^{-bE_B}\bigr)
\bigl(u_Be^{-(\beta-b)E_B}\bigr).
\]

Its absolute value is at most
\(\|e^{-bD}\psi^\sharp(e)|A\rangle\|
e^{-(\beta-b)N}\|u\|\).
Squaring and summing over the finitely many output states proves (5). The same Cauchy–Schwarz estimate proves absolute convergence of the complete source-basis expansion for each fixed output coefficient; it is stronger than merely knowing the grouped scalar limit there.

It follows that the finite-output projections of the canonical reduced three-word truncations converge exponentially in the incoming cutoff. Their limits are the actual four-point coefficients

\[
\lim_{\Lambda\to\infty}
\langle A,T_aP_{\leq\Lambda}v_\beta\rangle
=B(A,W),
\tag{6}
\]

with the radial normalization appropriate to the three-insertion word \(W\). The literal single-pair OPE identifies the scalar limit in (6); estimate (5) quantifies it without a higher-point positivity assumption.

In particular, high incoming blocks built from the coefficients of this same fixed pair cannot approximate a nonzero contribution in any fixed outgoing sector. This statement includes all source descendants, all multiplicities, and spinning exchanged modules. It excludes that proposed approximation mechanism on the separated geometric region; it does not exclude an approximation involving unrelated coefficients or one in which the outgoing cutoff also diverges.

The remaining constant \(C_{L,a,b}\) is a finite sum of four-point norms with external field labels of increasing energy. No bound on its dependence on \(L\) has been proved. Therefore (5) does not bound \(\|T_aP_{\leq\Lambda}v_\beta\|\), nor does it identify the prescribed six-point function with a sum over its finite-energy coefficients. A possible failure must survive exclusively through unbounded output energy.

## A sufficient estimate along one source

The uniform shell-operator estimate in [the conformal bound](conformal-bound.md) can be weakened considerably. Fix \(u=v_{ab}\) and \(T_a\) as above. For integers \(m\geq0\), put

\[
K_m(u,T_a)
=\sup_{m\leq s<m+1}
\left\|T_aP_{[m,s]}u\right\|.
\tag{7}
\]

Every \(K_m\) is finite because its shell contains finitely many energy states. The supremum tests only the canonical partial-shell directions of the actual pair. It is not an operator norm on that shell and makes no claim about other incoming combinations.

**Source-specific sufficient condition.** If

\[
\sigma(u,T_a)
=\limsup_{m\to\infty}
\frac{\log(1+K_m(u,T_a))}{m}<\infty,
\tag{8}
\]

then, for every \(\beta>\sigma(u,T_a)\), the canonical reduced OPE

\[
T_aP_{\leq\Lambda}e^{-\beta D}u
\tag{9}
\]

converges in Hilbert norm as \(\Lambda\to\infty\). In particular it obeys criterion (3) of [the multichannel note](multichannel-route.md).

To prove this without a spectral-gap or multiplicity bound, let \(0<\rho=e^{-\beta}<1\), and for \(m\leq s<m+1\) set \(F_m(s)=T_aP_{[m,s]}u\). Finite Stieltjes summation gives

\[
T_a\rho^DP_{[m,s]}u
=\rho^sF_m(s)-\int_m^s(\log\rho)\rho^tF_m(t)\,dt.
\]

The nonnegative coefficient weights on the right sum to \(\rho^m\). Hence

\[
\left\|T_a\rho^DP_{[m,s]}u\right\|
\leq\rho^mK_m(u,T_a).
\tag{10}
\]

By (8), the sum of the right sides over \(m\) converges when \(\beta>\sigma\). It bounds all complete shells and the last incomplete shell, proving norm convergence for every total-dimension cutoff.

For an open positive kernel one needs this condition on an open configuration family, rather than only on one radial curve. A useful elementary upgrade is available if (8) can be established pointwise throughout some open family of base geometries. The finite-shell quantities \(K_m(\xi)\) are continuous in the geometric parameter \(\xi\), because their squared norms are finite sums of analytic four-point functions. The closed sets

\[
\{\xi: K_m(\xi)\leq j e^{km}\text{ for every }m\},
\qquad j,k\in\mathbb N,
\]

then cover that family. On a closed coordinate ball, the Baire theorem gives one set with nonempty relative interior, and hence a smaller open configuration region with one common exponential bound. Additional contraction produces a true open seed. This argument can be applied to the finite product of parameter families needed for any finite collection of field labels. What remains unproved is the pointwise finiteness in (8), not this passage to a local uniform estimate.

## Domain distinction

The annular matrix \(e^{-aD}\psi(e)e^{-bD}\), with both margins positive, is closable: its formal adjoint has finite-energy vectors in its domain by the same four-point argument. If its canonical images of a fixed source are bounded and have the scalar OPE limits against the known low-point probes, their weak limit lies in its closed graph. A closed linear graph is weakly closed, while the source spectral truncations converge strongly. Thus the bounded-cutoff criterion provides both the needed domain membership and the Hilbert realization of the correlators.

The converse cannot be inserted without an additional argument. Membership of a source in the closure domain only guarantees some approximating core sequence in the graph norm. It does not guarantee graph convergence of its canonical spectral truncations, or continuity of its prescribed higher-point pairings against every two-insertion probe. For the positivity application, (8) supplies the required canonical convergence directly. A domain argument using a different approximating sequence must also establish those scalar identifications.

## Changing fusion order

The obvious crossed five-point route does not yet prove (8). Fusing \(a,b\) with fixed spectators \(\psi^\dagger,\psi,q\) controls, schematically,

\[
\sum_h c_h
\langle q|\psi^\dagger e^{-tD}\psi|h\rangle r^{E_h}
\]

for each fixed field \(q\). The graph norm requires \(q\) to run through the same growing source combination; this is exactly the missing uniformity.

Likewise, crossing the finite source quadratic into the \(\psi^\dagger\psi\) OPE gives an identity term controlled by \(\|P_{\leq\Lambda}v_{ab}\|^2\), followed by terms of the form

\[
\langle P_{\leq\Lambda}v_{ab}|O_q|
P_{\leq\Lambda}v_{ab}\rangle.
\]

For each fixed exchanged \(q\), the actual five-point function and the single-pair OPE provide the iterated scalar limits of this expression. They do not supply its synchronous cutoff limit. Replacing the finite quadratic by that five-point value would already assume the pair-domain continuity being sought, now for \(O_q\). Shrinking the \(\psi^\dagger\psi\) pair therefore does not by itself turn identity-channel dominance into a uniform relative-form estimate.

The useful remaining target is (8), or a direct bounded-cutoff estimate for the same actual source. Estimate (5) establishes that any obstruction to it must lie beyond every fixed outgoing energy sector; changing fusion order must control that escaping part to yield the general three-insertion milestone.
