# Spectral residue and the one-field probe

Status: exact restrictions and a conditional residue argument, recorded 2026-11-15; not independently reviewed. The fixed CFT proposition remains unresolved. The first [positive-semigroup counterexample](semigroup-seed.md) fails an absolute source-OPE test against its lowest-energy one-field probe. A subsequent [fusion-order construction](fusion-order-lemma.md), developed in this research batch, satisfies that stronger probe condition and still has a negative kernel. The exact probe-completeness and finite-support results below concern actual CFT correlators and remain valid.

The assumptions are those fixed by the [input guide](../input/README.md) and [proposition](../input/108-higher-point-cft-reflection-positivity.md). The one-field insertion at infinity, discreteness of the primary spectrum, real analyticity, and the prescribed finite grouping of a single-pair OPE all matter below. No resummed repeated OPE is assumed.

## Radial coefficient

Use the radial convention in [radial separation](radial-separation.md). Let \(W\) be an ordinary finite word of primary components strictly inside the unit sphere, and let \(A\) range over an orthonormal basis of non-null primary and descendant states. Write

\[
D|A\rangle=E_A|A\rangle,
\qquad
c_A(W)=B(A,W).
\tag{1}
\]

The bra in (1) is the normalized insertion at infinity, with its prescribed tensor and descendant factors. Covariance gives the exact scalar identity

\[
B(A,U_tW)=e^{-tE_A}c_A(W).
\tag{2}
\]

This does not assert that \((c_A(W))_A\) is square summable. It does not assert that pairing two longer words is the scalar product of their coefficient sequences.

For a three-insertion word with a close source pair, write its single-pair expansion schematically as

\[
W(r)=\sum_i r^{\lambda_i}v_i.
\tag{3}
\]

Each index \(i\) retains the source's finite primary-and-descendant-level grouping. Each \(v_i\) is a finite linear combination of two-insertion states, hence belongs to the established low-point Hilbert space. The actual source data impose

\[
c_A(r)=\sum_i r^{\lambda_i}v_{iA},
\qquad v_{iA}=\langle A,v_i\rangle,
\tag{4}
\]

with absolute scalar convergence for every fixed finite-energy probe. For a primary at infinity this is directly the source-pair OPE in a four-point correlator. The descendant-probe version can be obtained from the established four-point Hilbert-space OPE and Cauchy–Schwarz against the corresponding two-insertion probe; it need not be justified by differentiating an arbitrary higher-point scalar OPE. The fixed-output estimate in [the pair-domain note](pair-domain.md) gives a stronger quantitative version, including complete descendant modules.

Condition (4) is additional to the properties explicitly verified in the semigroup counterexample. In particular, the identity

\[
A_{ij}(t)=\langle v_i,e^{-tD}v_j\rangle
\]

does not by itself imply (4).

## Exclusion of the existing semigroup example

Use the notation of [the semigroup construction](semigroup-seed.md):

\[
(Cu)_n=2^{n/2}(u_n-2u_{n+1}),
\qquad
v_i=a_iC\chi_j\quad(i\in I_j),
\]

where \(\chi_j\) is the indicator of the plateau \([N_j,N_{j+1})\), and

\[
p_j(z)=\sum_{i\in I_j}a_i e^{-\lambda_i z},
\qquad
\ell_j=N_{j+1}-N_j.
\]

The normalized ground eigenvector of its positive Jacobi generator is

\[
h_n=2^{-(n+1)/2},
\qquad Dh=h.
\tag{5}
\]

This follows either by substitution into the displayed Jacobi matrix, or from the \(m=0\) eigenfunction in the original construction. Directly,

\[
(C^*h)_0=\frac1{\sqrt2},
\qquad
(C^*h)_n=-\frac1{\sqrt2}\quad(n\geq1).
\]

Since each \(\chi_j\) has finite support, the following finite pairing requires no operator-domain interpretation of \(C^*h\):

\[
\langle h,v_i\rangle
=\frac{a_i}{\sqrt2}
\bigl(2\mathbf1_{\{j=1\}}-\ell_j\bigr),
\qquad i\in I_j.
\tag{6}
\]

Consequently the source partial sum through plateau \(J\) is

\[
\sum_{j\leq J}\sum_{i\in I_j}
e^{-\lambda_i z}\langle h,v_i\rangle
=\frac{2p_1(z)-\sum_{j\leq J}\ell_jp_j(z)}{\sqrt2}.
\tag{7}
\]

The construction has \(p_j(z)\to g(z)\), with the padded coordinate error \(e_n(z)=p_j(z)-g(z)\) summable over \(n\). Thus

\[
\sum_{j\leq J}\ell_jp_j(z)
=g(z)N_{J+1}+O_z(1).
\tag{8}
\]

At \(z=1\), the original error bound gives \(g(1)>0\). Equations (7)–(8) show divergence to \(-\infty\). Absolute convergence fails as well. With the original coefficient norm \(B_j(1)=\sum_{i\in I_j}|a_i|e^{-\lambda_i}\), choose \(J_0\geq2\) so that \(|p_j(1)|\geq g(1)/2\) for \(j\geq J_0\). Then

\[
\begin{aligned}
\sum_i e^{-\lambda_i}|\langle h,v_i\rangle|
&=\frac1{\sqrt2}\sum_j
|2\mathbf1_{\{j=1\}}-\ell_j|B_j(1)\\
&\geq\frac{g(1)}{2\sqrt2}\sum_{j\geq J_0}\ell_j
=\infty.
\end{aligned}
\tag{9}
\]

All source blocks here are finite and disjoint. The obstruction is therefore present with the original source grouping; it is not manufactured by splitting an infinite grouped term. Unitary diagonalization preserves the overlaps in (6). A positive shift of the generator changes the energy of \(h\), but not these overlaps. Appending unused eigenvectors also does not repair the divergence.

Thus one normalized one-field probe already excludes this specific semigroup realization as a CFT source expansion. This is stronger than observing its spurious large-separation residue. It neither invalidates the counterexample to the weaker abstract statement nor proves positivity for the stronger statement.

## Fusion-order target

The additional identities suggested by actual fusion orders can be expressed without introducing Mellin transforms. In addition to (4), consider

\[
\begin{aligned}
h_i(r;t)
&=\sum_j\langle v_i,e^{-tD}v_j\rangle r^{\lambda_j}\\
&\stackrel{?}{=}
\sum_A\overline{v_{iA}}e^{-tE_A}c_A(r),
\end{aligned}
\tag{10}
\]

where both displayed scalar sums are required to converge absolutely, and

\[
K(s,r;t)=\sum_i s^{\lambda_i}h_i(r;t)
\tag{11}
\]

is an absolutely convergent outer source sum with the appropriate Hermiticity. The second line of (10) is the expansion of the reduced two-insertion word against the original three-insertion word. It is a different fusion identity from the first line, not a formal consequence of the Hilbert-space spectral theorem applied to a finite source truncation.

The source-mapping qualification was subsequently resolved for this row identity by [the descendant convergence theorem](descendant-convergence.md). A grouped \(v_i\) contains only finitely many source derivatives, and that theorem proves its absolute single-pair expansion throughout the original OPE ball against arbitrary fixed ordinary spectators. The five-point Ward corollary also controls the descendant spectator operations in the reduced two-word/three-word pairing. Thus the indicated individual fusion orders are justified in this setting. This does not interchange either infinite sum with the other; [the strengthened abstract counterexample](fusion-order-lemma.md) shows why that remaining limit step matters.

At \(s=r\), the column sums of the resulting \((i,A)\) array satisfy

\[
\sum_i r^{\lambda_i}
\overline{v_{iA}}e^{-tE_A}c_A(r)
=e^{-tE_A}|c_A(r)|^2\geq0.
\tag{12}
\]

For each \(A\), this is an absolutely convergent sum. The desired step would be to show that the sum of (12) over \(A\) is finite and equals (11). The first semigroup example cannot decide this strengthened question because it fails (4).

The subsequent [fusion-order construction](fusion-order-lemma.md) refutes this stronger abstract implication. It has finite source/spectral rows, so (4) and both sums in (10) hold by finite calculations. Its coordinate synthesis \(c(r)\) is already a Hilbert-space vector, holomorphically in logarithmic source coordinates, and the outer sum is absolutely and locally uniformly convergent. Nevertheless its value differs from \(\langle c(s),e^{-tD}c(r)\rangle\) by a nonzero boundary term and has a negative diagonal. Therefore even finiteness of the sum of (12) does not justify the required exchange. Full conformal intertwining and the common crossing-consistent CFT hierarchy remain essential restrictions absent from that construction.

## Conditional Mellin residue

Fix ordinary words \(B,W\), let \(0<q<q_0<1\), and put

\[
F_{B,W}(q)=B(B,U_{-\log q}W).
\]

For a fixed ordinary two-insertion word \(V\) separated from \(B\), its single-pair OPE gives a total radial expansion

\[
F_{B,V}(q)
=\sum_A q^{E_A}\overline{c_A(B)}c_A(V),
\tag{13}
\]

with the prescribed finite grouping and absolute scalar convergence on a permissible radial interval. This assertion uses only one fusion. If \(V\) contains finitely many source derivatives, the later [source-descendant theorem](descendant-convergence.md) supplies this convergence; no unrestricted higher-point spectator differentiation is being asserted.

The truncated Mellin transform has the convention

\[
M_{B,V}(s)=\int_0^{q_0}q^{-s}F_{B,V}(q)\,\frac{dq}{q}.
\tag{14}
\]

For (13), absolute convergence at a slightly larger permissible radius justifies termwise integration in a left half-plane. Local finiteness of the spectrum then gives the meromorphic continuation

\[
M_{B,V}(s)
=\sum_A
\overline{c_A(B)}c_A(V)
\frac{q_0^{E_A-s}}{E_A-s},
\]

normally on compact sets avoiding its poles. Its normalized residue is

\[
\mathcal R_E(B,V):=-\operatorname{Res}_{s=E}M_{B,V}(s)
=\sum_{A:E_A=E}\overline{c_A(B)}c_A(V).
\tag{15}
\]

Suppose the first source-pair expansion of \(W\) is \(W=\sum_i a_iV_i\), and that the expansions needed for each \(V_i\) are valid. If the Mellin residue commutes with this source OPE, then

\[
\begin{aligned}
\mathcal R_E(B,W)
&=\sum_i a_i\mathcal R_E(B,V_i)\\
&=\sum_{A:E_A=E}\overline{c_A(B)}
\sum_i a_ic_A(V_i)\\
&=\sum_{A:E_A=E}\overline{c_A(B)}c_A(W).
\end{aligned}
\tag{16}
\]

Only one residue/source-sum interchange is needed. The energy eigenspace is finite dimensional, and its inner source sums are exactly the genuine one-field probe identities. Equation (16) is a useful reduction: after residue continuity has been proved, the coefficient is fixed by actual CFT probes; no second resummed source-side OPE is needed.

A sufficient condition for the first line is normal convergence of the source Mellin series on a neighborhood of a contour around \(E\), with equality to the continued Mellin transform there. A more geometric sufficient condition is a summable weighted bound on the source-OPE tails after subtracting all finitely many radial powers below a chosen energy cutoff. Neither condition follows merely by writing (14).

For the original longer word, even existence of a left half-plane for (14) requires a growth estimate at the simultaneous cluster collision. The weak axioms supply analyticity for every \(q>0\), but this note has not derived the required polynomial growth at \(q=0\).

## Endpoint gap

The total collapse of three distinct source points is not a collision-free configuration. A conformal map sending one point to infinity transfers the remaining multiple collision to another multiple collision; the one-field insertion-at-infinity axiom does not turn it into a regular endpoint. Likewise, analyticity on compact subsets of \(q>0\) does not make integration down to \(q=0\), or a residue of that integration, continuous under the source-OPE limit.

In a configuration with one close pair inside a three-point cluster, there are two independent small parameters: the pair's relative size and the size of the whole cluster. The single-pair OPE controls the first at each fixed positive value of the second. It does not state a uniform bound at the corner where the whole cluster collapses. Mellin extraction addresses that corner. This is why replacing the missing interchange by associativity only names the desired identity unless the relevant convergence is proved.

Even meromorphy with the expected possible poles is insufficient by itself to recover a function from its residues. For example, the function \(e^{-1/q}\) is flat at \(q=0\), and its truncated Mellin transform is entire in \(s\). This is only an illustration of the Mellin information loss, not a CFT deformation: the uniqueness of the complete hierarchy from fixed OPE data remains valid. A residue proof must additionally control an entire Mellin remainder, for example through justified contour shifting and growth estimates.

A total-cluster Casimir projection has the same logical boundary. Ward identities give the differential action of the conformal generators, but do not supply a Hilbert-space spectral theorem on arbitrary longer words. A contour projector becomes useful only after its domain, spectrum, and continuity under the source OPE are established. A formal Casimir eigenvalue or a list of allowed energies does not identify the residue with (16).

## Exact completeness of the probe

There is nevertheless an unconditional all-point consequence of the one-field data.

**Lemma.** Let \(W\) be a fixed finite linear combination of ordinary primary/component point words, with any finite insertion counts. If

\[
c_A(W)=0\qquad\text{for every primary/descendant basis state }A,
\tag{17}
\]

then its pairing with every finite spectator word vanishes. Descendants are allowed in the spectator word.

**Proof.** For a fixed primary probe species, invert the coordinate at infinity into a regular local coordinate. Its correlator with \(W\), including the known conformal factor, is analytic near the origin of that chart. The descendant probes in (17) are all its Taylor coefficients, after the finite positive descendant Gram matrices are used to choose a basis. Null descendants already decouple by the all-point null-identity result in [the CFT consistency note](cft-specific-route.md). Thus every Taylor coefficient is zero. The one-probe correlator vanishes near infinity, and then throughout the connected complement of the finitely many insertion points by real analyticity.

Induct on the number of ordinary primary spectators. Choose a small ball containing two spectator insertions and excluding every point occurring in \(W\) and every other spectator. Apply the same single-pair OPE to those two spectators in each summand of \(W\). By induction, each lower-spectator correlator is identically zero as a function of all its spectator positions. Every finite derivative at the fusion center is therefore zero. The OPE sum is zero on this open fusion region, and analyticity extends the result to the full connected separated-point spectator domain. Finally differentiate the already established zero identity to include descendant spectators. No differentiated infinite OPE is used. \(\square\)

This strengthens exact-null decoupling in a specific direction: it applies to a finite ordinary word of arbitrary length whenever every one-field probe vanishes. It does not assert continuity in a Hilbert norm, nor does it apply automatically to a Mellin residue or an infinite source limit.

## Finite spectral support

**Corollary.** If an ordinary finite word combination \(W\) has only finitely many nonzero coefficients \(c_A(W)\), then, wherever both expressions have separated insertions, it is represented in correlators by the finite local primary/descendant combination

\[
\Phi(0)=\sum_A c_A(W)|A\rangle.
\tag{18}
\]

In particular,

\[
B(W,W)=\sum_A|c_A(W)|^2\geq0.
\tag{19}
\]

There is a derivative issue in applying the preceding lemma directly to \(W-\Phi\), because \(\Phi\) may contain descendants. It can be resolved without assuming differentiated scalar-OPE convergence.

First, Taylor reconstruction at infinity shows that \(W\) and \(\Phi\) have the same one-primary-probe correlators. Translate both objects together by a variable \(z\). Write

\[
\Phi(z)=\sum_{\ell=1}^L D_\ell\mathcal O_\ell(z),
\]

where the \(D_\ell\) are finite constant-coefficient differential operators and the \(\mathcal O_\ell\) are primaries. Suppose equality has been established with \(m\) ordinary spectators, as an identity in \(z\) and their positions. To add a spectator, fuse a pair of exterior spectators. Let \(f_N\) be the finite OPE partial sum with the translated ordinary word \(W_z\), and let \(g_{\ell,N}\) be the corresponding partial sum with the single primary \(\mathcal O_\ell(z)\). The induction hypothesis gives

\[
f_N=\sum_\ell D_\ell g_{\ell,N}.
\tag{20}
\]

The exterior OPE coefficients are independent of \(z\), so these finite differential operations commute. The literal primary OPE gives pointwise convergence of \(f_N\) and of all the \(g_{\ell,N}\) to their actual correlators.

Apply the pointwise differential-identity lemma proved in [the CFT consistency note](cft-specific-route.md) to this finite vector of analytic functions. Explicitly, Baire's theorem gives a nonempty open subregion on which the whole sequence is uniformly bounded; dominated convergence passes (20) in distributions there; analyticity extends the resulting differential identity throughout the connected configuration domain. This proves equality with \(m+1\) spectators. The induction establishes (18) in every correlator. Its reflected one-field pairing with \(W\) gives (19), and finite mixed sums have the same conclusion.

Hence a genuine finite word carrying only finitely many radial energies cannot have an additional negative residue invisible to its one-field coefficients. Any proposed invisible contribution must enter through an unproved completion or endpoint extraction. This does not settle the generic case, in which infinitely many energies occur and no uniform bound on their collective contribution has been obtained.
