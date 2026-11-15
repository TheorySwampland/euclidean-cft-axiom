# CFT consistency route

Status: all-point decoupling established for null finite combinations of words with at most two insertions, including arbitrary descendants; higher-point positivity remains unproved. Recorded 2026-11-15, with the descendant extension added in the sixth batch. This route uses the complete correlation hierarchy and exact spectator OPE consistency, rather than a generic matrix summation argument. It does not add an axiom to [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md).

## Starting point

Kravchuk–Qiao–Rychkov, Section 3.1, proves reflection positivity for arbitrary finite sums of words of length at most two. Section 3.2 identifies their Hilbert completion with the Hilbert space built from primary and descendant one-insertion states. These source results may be used without assuming positivity of longer words.

Write \(\mathcal D_2\) for finite linear combinations of ordinary point words with at most two primary/component insertions in the negative half-space, quotienting by the null space of the established low-point Gram form. Ordinary point words are used here to avoid silently differentiating an infinite OPE. Descendant spectator insertions will follow by differentiating identities already proved to vanish.

## Exact null word decoupling

**Lemma.** Let \(\Psi\) be a finite linear combination of ordinary point words of length at most two, with fixed negative-half-space insertion positions. If \(B(\Psi,\Psi)=0\), then its pairing with every finite separated positive-half-space spectator word vanishes. The spectator word may have arbitrary finite length and may contain descendants.

### Proof

For spectator length at most two, the established low-point positive form and Cauchy–Schwarz imply the statement. Assume it is known for all spectator words of length at most \(m-1\), and consider a spectator tuple of \(m\) primaries.

There is a nonempty open region of its configuration space in which two spectators lie in a small ball separated from all other spectators and from every insertion appearing in the finite sum \(\Psi\). Apply the same single-pair OPE to these two spectators in every summand of the pairing. Each finite grouped OPE contribution is a finite derivative, at the fusion center, of a pairing with at most \(m-1\) primary spectators. By induction that lower pairing vanishes identically as a function of its spectator positions, so every such derivative is zero. Every finite OPE partial sum is therefore zero. The pointwise convergent OPE gives zero for the original pairing on the fusion region.

The pairing is real analytic in the spectator positions. The ordered positive-half-space domain is connected, so the identity theorem extends zero to the whole domain. This closes the induction. Derivatives of the resulting zero identity give arbitrary descendant spectator insertions.

The finite sum over the fixed words in \(\Psi\) commutes with the OPE limit. No exchange of an infinite sum with differentiation in a distinguished null word is used.

## Differential identity propagation

There is a useful way to handle local null descendant equations without assuming termwise differentiated OPE convergence.

### Pointwise limit lemma

Let \(U\) be a connected open real domain. Suppose \(g_N\) and \(g\) are real-analytic functions on \(U\), \(g_N\to g\) pointwise, and \(D\) is a finite-order differential operator with analytic coefficients. If \(Dg_N=0\) for every \(N\), then \(Dg=0\).

To prove this, choose a closed ball with interior inside \(U\). Since \((g_N(x))\) converges at each point, it is pointwise bounded. The closed sets

\[
E_k=\{x:\sup_N|g_N(x)|\leq k\},\qquad k=1,2,\ldots,
\]

cover that ball. Baire's theorem gives a smaller nonempty open subball on which all \(g_N\) are uniformly bounded. Dominated convergence then passes \(Dg_N=0\) to \(Dg=0\) distributionally on that subball. Since \(Dg\) is real analytic, the identity theorem gives \(Dg=0\) throughout \(U\).

The lemma applies to a finite vector of functions as well, by imposing the common bound on all its components. This is useful for tensor and component differential identities.

### All-point consequence

**Lemma.** Suppose a finite analytic-coefficient local differential identity \(D\), acting at one distinguished insertion, holds in every one-, two-, and three-point correlator. Then it holds in every separated-point correlator in the complete hierarchy.

Induct on the total insertion number. In a small fusion region, apply the OPE to two other primary insertions. Every finite grouped partial sum satisfies \(D=0\), because it is a finite combination of derivatives at the fusion center of lower-point correlators already satisfying the identity. The distinguished insertion and fusion center are independent variables, so these finite derivative operations commute. Apply the pointwise limit lemma to the OPE sequence, and then continue the resulting analytic identity over the full connected collision-free configuration domain.

This proves all-point decoupling of ordinary shortening equations once their low-point vanishing has been obtained from the known positive form. Examples include the Laplace equation of a scalar at the free-field bound and the divergence equation of a conserved-current representation. These statements concern separated insertions; they assert no contact-term or Ward-identity convention at coincident points.

## Why this is more than a numerical matrix condition

The preceding lemmas use three aspects of the CFT input absent from an arbitrary infinite Gram matrix:

* The same pair OPE is valid in every correlator with every spectator field.
* The finite OPE coefficients are derivatives of lower correlators, so an exact vanishing relation survives every finite truncation.
* The whole hierarchy is real analytic on connected separated-point configuration domains, allowing an identity proved on one fusion region to propagate.

Consequently an exact low-point null relation cannot acquire an independent hidden higher-point correlator. This excludes a class of algebraic attempts to violate positivity by assigning nonzero higher pairings to an already zero vector.

It also explains a limitation of the near-degenerate abstract example in [the analytic route](analytic-route.md): its exact rank-one blocks give finite linear relations among vectors at different nominal energies. If such a block were modeled literally by two-insertion CFT words, those relations would have to decouple in every higher correlator, not merely in the displayed matrix. The abstract example remains valid as a warning against a too-strong summation lemma; it does not provide a CFT hierarchy.

## Remaining topological issue

For any fixed longer spectator word \(W\), the exact-null lemma makes the pairing

\[
L_W([\Psi])=B(W,\Psi),\qquad [\Psi]\in\mathcal D_2,
\]

well defined on the algebraic low-point quotient. It does not show that \(L_W\) is continuous in the low-point Hilbert norm. For \(W\) of length at most two, the established positive form supplies continuity. For a three-insertion \(W\), a bound

\[
|L_W(\Psi)|\leq C_W\|\Psi\|_{\mathcal H^{\mathrm{CFT}}}
\]

would be genuinely new information. Exact-null decoupling concerns \(\|\Psi\|=0\); the missing control concerns sequences with \(\|\Psi_N\|\to0\) but potentially nonvanishing \(L_W(\Psi_N)\). This distinction is the surviving obstruction after algebraic consistency is taken into account.

Boundedness alone would identify a candidate Riesz vector for \(W\). Matching its norm and all mixed pairings with the prescribed higher correlators would still have to be proved using the OPE. The current lemmas do not establish those identifications or the six-point Gram inequality.

## Conditional product injectivity

The following consequence uses an explicit channel condition: let \(\psi\) be a nonzero scalar primary such that the identity is the only dimension-zero contribution to \(\psi^\dagger\times\psi\), and normalize its two-point coefficient to be positive. With a discrete spectrum, the remaining contributing dimensions then have a positive gap. A unique dimension-zero identity sector implies this channel condition, but the condition is kept explicit here: the sentence that the unit is the only field with a nonzero one-point function does not alone exclude additional zero-mean dimension-zero fields.

Fix distinct negative-half-space points \(z,x\). Let \(A(z)=\sum_i c_i\mathcal O_i(z)\) be a finite combination of ordinary primary components. Then

\[
\|A(z)\psi(x)\|_{\mathcal H^{(2)}}=0
\quad\Longrightarrow\quad
\|A(z)\|_{\mathcal H^{\mathrm{CFT}}}=0.
\]

Indeed, low-point positivity already gives

\[
\langle\chi(w)\psi^\dagger(y)A(z)\psi(x)\rangle=0
\]

whenever \(y,w\) are on the reflected side, for every primary probe \(\chi\). Real analyticity extends this identity to all separated \((y,w)\), since that spectator configuration domain is connected for \(d\geq3\). In particular take \(y=x+r e\), keep \(w,z\) separated from \(x\), and apply the \(\psi^\dagger\psi\) OPE. Multiplying by \(r^{2\Delta_\psi}\), its identity contribution is a nonzero positive constant times \(\langle\chi(w)A(z)\rangle\). Every other grouped term has a strictly positive power \(r^{\Delta_k+N}\). Absolute convergence at one fixed permissible \(r_0>0\) gives a summable dominating sequence for \(0<r\leq r_0\); hence the nonidentity sum tends to zero. Therefore \(\langle\chi(w)A(z)\rangle=0\) for all probes. Nondegeneracy of the primary two-point form, or its null quotient, gives the conclusion.

Thus, for independent non-null primaries, the Gram matrix of the product states \(\mathcal O_i(z)\psi(x)\) has no nontrivial finite null vector under this channel condition. In this special two-insertion case the argument needs only the four-point positive theorem; the all-point null lemma is stronger than necessary.

This injectivity is not an unconditional statement for a theory with several dimension-zero sectors. A field can vanish in one sector and therefore annihilate nonzero states supported in that sector. It is also not a uniform lower norm bound on the completed infinite-dimensional space.

## Finite-dimensional identity-channel estimate

Under the same scalar channel condition, put \(x_\delta=(-\delta,\mathbf0)\), keep \(z\) fixed away from the reflection plane, and let

\[
G_{ij}(\delta)
=\langle\mathcal O_i^\dagger(\theta z)
\psi^\dagger(\theta x_\delta)
\psi(x_\delta)\mathcal O_j(z)\rangle,
\qquad
Q_{ij}=\langle\mathcal O_i^\dagger(\theta z)\mathcal O_j(z)\rangle.
\]

With \(\langle\psi^\dagger(\delta,\mathbf0)\psi(-\delta,\mathbf0)\rangle=(2\delta)^{-2\Delta_\psi}\), the identity-channel OPE proves, entry by entry,

\[
(2\delta)^{2\Delta_\psi}G_{ij}(\delta)\longrightarrow Q_{ij}
\qquad(\delta\downarrow0).
\]

For any fixed finite-dimensional non-null primary subspace \(E\), entrywise convergence is matrix-norm convergence. Consequently there is a subspace-dependent \(\delta_E>0\) such that

\[
\tfrac12 Q_E
\preceq (2\delta)^{2\Delta_\psi}G_E(\delta)
\preceq\tfrac32 Q_E
\qquad(0<\delta<\delta_E).
\]

This is quantitative information stronger than finite injectivity and is an exact geometric consistency requirement for a CFT product Gram family. However the proof gives no lower bound on \(\delta_E\) as the spectral cutoff or dimension of \(E\) grows. Pointwise OPE convergence supplies constants for each fixed spectator field pair, with no stated uniform control over all primary labels. Thus this estimate does not rule out an arbitrarily badly conditioned strictly positive matrix at one fixed geometry.

The source uses positivity of all nonidentity dimensions later in its clustering discussion (the paragraph surrounding equation \(\mathrm{m3n1}\), source lines 1630–1631). That later use is not substituted here for a derivation from the literal Section 2.3 assumptions; the identity-only leading channel remains explicit in the preceding claims.

## Dimension-zero support

If the literal input permits additional dimension-zero scalar primaries, their finite-dimensional algebra controls the qualification in the preceding result. This section does not assume that a reorganized sector hierarchy automatically preserves the source's exact grouping of absolute OPE convergence.

Let \(V_0\) be the span of the dimension-zero scalar fields, including the identity. It is finite dimensional by discreteness of the spectrum. Their first descendants have zero two-point norm. Low-point positivity and the local differential-identity lemma above therefore imply

\[
\partial_\mu a=0
\]

inside every separated-point correlator, for \(a\in V_0\). All such insertions are position independent.

For \(a,b\in V_0\), this position independence forces \(\langle ab\mathcal O_k\rangle=0\) for every positive-dimensional primary \(\mathcal O_k\): after removing the two constant insertions, no nonzero positive-dimensional one-point conformal structure remains. Thus \(a\times b\) has only the finitely many zero-dimensional outputs. Its descendants vanish inside correlators. The OPE gives an exact finite product \(a*b\in V_0\).

Four-point consistency and nondegeneracy of the primary two-point form imply associativity; permutation symmetry implies commutativity; the identity acts as the unit. With \(\tau(a)=\langle a\rangle\), the form

\[
\langle a,b\rangle=\tau(a^\dagger*b)
\]

is positive definite after the usual null quotient. Three-point Hermiticity makes the multiplication adjoint satisfy \(L_a^*=L_{a^\dagger}\). The commuting normal multiplication operators can be simultaneously diagonalized. Since their regular representation is faithful and unital, this finite algebra has orthogonal selfadjoint idempotents

\[
V_0\simeq\mathbb C^m,\qquad
1=\sum_\alpha p_\alpha,\qquad
p_\alpha*p_\beta=\delta_{\alpha\beta}p_\alpha,
\qquad
\omega_\alpha=\tau(p_\alpha)
=\|p_\alpha\|^2>0.
\]

A position-independent zero-dimensional insertion in a three-point function leaves precisely two-point kinematics. Consequently multiplication by \(p_\alpha\) acts inside each fixed \((\Delta,\rho)\) primary multiplicity space; that space is finite dimensional. The relevant OPE kernel has the identity's external quantum numbers, so choosing the other field's position as the fusion center gives this finite action directly, modulo already-decoupled null descendants. Four-point consistency and Hermiticity make these actions mutually orthogonal selfadjoint projectors. Finite projector insertions then show that mixed-sector correlators vanish and that the full Gram form splits algebraically into positively weighted sector forms.

For a scalar primary \(\psi\), write its leading dimension-zero OPE coefficient as

\[
\psi^\dagger(x+r e)\psi(x)
=r^{-2\Delta_\psi}a_\psi(x)
+\text{strictly higher powers},
\qquad
a_\psi=\sum_\alpha g_\alpha p_\alpha.
\]

Taking a \(p_\alpha\) insertion and using the finite projector action shows

\[
\omega_\alpha g_\alpha
=\langle (p_\alpha\psi)^\dagger(e)(p_\alpha\psi)(0)\rangle
\geq0.
\]

Here \(e\) is a unit vector and the scalar two-point normalization is understood; \(g_\alpha>0\) exactly when \(p_\alpha\psi\) has nonzero two-point norm. Define its central support by \(p_S=\sum_{g_\alpha>0}p_\alpha\).

Repeating the null-product OPE extraction gives \(a_\psi A=0\) in the one-field null quotient. The element \(a_\psi\) has a finite inverse on its support, namely \(\sum_{g_\alpha>0}g_\alpha^{-1}p_\alpha\). Hence

\[
\|A(z)\psi(x)\|=0
\quad\Longrightarrow\quad
p_S A=0.
\]

Product multiplication is therefore injective on the central support of \(\psi\). A full-support \(\psi\) gives the earlier injectivity conclusion without a unique-vacuum assumption. A field supported on only some sectors can annihilate fields supported on the others, as expected.

The near-plane finite-dimensional estimate similarly has limiting form \(\langle\mathcal O_i^\dagger a_\psi\mathcal O_j\rangle\). On the support of \(\psi\), its smallest central coefficient \(\min_{g_\alpha>0}g_\alpha\) is positive. This still gives no cutoff-independent estimate on how close to the plane the spectator must be.

These conclusions require only finite products and finite changes of basis in each chosen multiplicity space. A separate claim that every normalized sector hierarchy lies in the literal class \(\mathfrak C_d\) would require checking absolute OPE convergence after infinitely many such basis changes; finite multiplicity at each energy does not give a uniform bound on those transformations. That claim is not made here. The finite central-support argument avoids it.

## Geometric attempt and limitation

Moving an extra conjugate pair far from an already positive lower-point cluster, or shrinking that conjugate pair in an identity channel, can make a leading term resemble a product of known positive kernels. This does not furnish an open Gram-positive seed by itself. The leading kernel can have null directions and arbitrarily small eigenvalues on larger finite Gram tests; pointwise suppression of the remaining OPE terms gives no uniform quadratic-form control in those directions. The same issue appears if the reflection plane is moved: analyticity of a diagonal norm-like scalar does not propagate positivity of every mixed Gram matrix.

Thus the most useful CFT-specific result obtained here is exact all-point propagation of null relations. A successful continuation of this route should turn that exact statement into quantitative continuity on the completed low-point Hilbert space, using crossing or additional analytic structure already implied by the stated axioms. Merely assuming such continuity would strengthen the problem.

## Descendant null word

The [source-descendant convergence theorem](descendant-convergence.md) removes the earlier restriction to ordinary point words in the exact-null lemma. An isolated null derivative jet need not define a differential identity on an open configuration region; instead, expand the null word itself at one common center.

**Lemma.** Let \(\Psi\) be any finite linear combination of point words of length at most two in the negative half-space, allowing arbitrary finite descendant orders, tensor components, and the empty word. If its established low-point norm satisfies \(B(\Psi,\Psi)=0\), then its pairing with every finite separated positive-half-space spectator word vanishes. The spectators may have arbitrary length and arbitrary descendants.

First, the source's positive Hilbert space for ordinary words of length at most two also contains their finite position derivatives. Approximate each derivative by finite differences. Real analyticity of the low-point Gram kernel shows that these vectors are Cauchy in the established Hilbert norm, and their limiting pairings are the corresponding derivatives of the correlator. Thus descendant words have the stated low-point norm and the same one-field Hilbert-space realization. This uses positivity only for the ordinary low-point kernel and its finite differences.

Apply one conformal map taking the negative half-space to the unit ball and the positive half-space to its exterior, as in [radial separation](radial-separation.md). It conjugates the reflection and preserves the low-point form with the prescribed tensor conventions. A descendant transforms into a finite sum of descendants at its transformed position. Choose the common radial center away from the finite set of source positions, using the conformal map's freedom if necessary.

For any fixed ordinary exterior spectator word \(Q\), apply the single-pair OPE on the source side of each two-insertion summand of \(\Psi\). The source-descendant theorem proves absolute convergence of the resulting scalar expansion. A one-insertion summand is handled by adjoining the identity as its second source at the center; the empty word contributes the identity state directly. A finite sum of these expansions still converges absolutely with the original primary-and-level grouping:

\[
\langle Q\,\Psi\rangle
=\sum_{k,n}\langle Q\,\Phi_{k,n}(0)\rangle.
\tag{1}
\]

Each \(\Phi_{k,n}\) is a finite local descendant combination in the output primary module at level \(n\). Its coefficients in the non-null orthonormal radial basis are exactly \(\langle A,\Psi\rangle\) for basis vectors \(A\) in that module and level. This follows either from the low-point Hilbert-space OPE identification, differentiated through its one-field probes, or by inserting the corresponding one-field primary/descendant probe in (1). Such probe identities involve at most three positions and are covered by the descendant convergence result.

Since \(\Psi\) has zero low-point norm, Cauchy–Schwarz in the established positive Hilbert space gives \(\langle A,\Psi\rangle=0\) for every \(A\). Therefore every finite output \(\Phi_{k,n}\) is zero in the one-field null quotient. The all-point local null identities proved above imply

\[
\langle Q\,\Phi_{k,n}(0)\rangle=0
\]

for each group separately. Equation (1) is consequently zero. This establishes a zero identity for every ordinary exterior spectator tuple, as a function of all its positions. Differentiating that already established analytic identity includes arbitrary descendant spectators. Transforming back proves the lemma.

The proof neither differentiates an exterior infinite OPE against an isolated null jet nor assumes convergence of a repeated OPE. It uses one absolutely convergent source expansion, finite output null identities, and the known low-point Hilbert space. The remaining limitation is topological: exact zero-norm words decouple, while no bound has been proved for a longer spectator's pairing with a sequence of nonzero low-point words whose norms tend to zero.
