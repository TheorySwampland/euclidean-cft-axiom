# Radial-phase distribution criterion

Status: a complete sufficient criterion for the six-point milestone, derived on 2026-11-15; not independently reviewed. The criterion concerns a uniform Hilbert-valued distribution bound on coefficients computed from four-point functions. It is not known to follow from the locked weak axioms. The original all-point proposition remains unresolved.

The result permits smooth finite spectral cutoffs instead of the sharp canonical cutoffs in [the multichannel norm criterion](multichannel-route.md). This distinction matters: the smooth cutoff criterion applies to an explicit positive example whose sharp cutoff norms diverge at every radius.

The later [cylinder-boundary estimate](cylinder-boundary.md) gives Hilbert-valued time distributions for a field acting on each fixed finite-energy input space. Its constants depend on that input cutoff, and its spectral sum concerns outgoing energy. It does not establish the uniform incoming-pair phase condition below.

## Bounded replacement

Let \(W=A(x_1)B(x_2)C(x_3)\) be an ordinary triple. Contract a chosen source pair about an allowed center, and remove its known external scaling factor. With \(r=e^{-x}\), write its exact-energy-grouped expansion as

\[
\widetilde W(x)=\sum_{E\in\Lambda}e^{-xE}V_E,
\qquad x>a.
\tag{1}
\]

Every \(V_E\) is a finite linear combination of two-insertion words, possibly containing descendants. It is therefore a vector in the already established low-point Hilbert space \(\mathcal H\). Local finiteness makes each exact-energy group finite. The original single-pair convergence remains absolute after this finite aggregation.

Choose \(\chi\in C_c^\infty(\mathbb R)\) such that

\[
0\leq\chi\leq1,\qquad
\chi(u)=1\ \ (|u|\leq1),\qquad
\chi(u)=0\ \ (|u|\geq2).
\tag{2}
\]

Define the finite, smoothly filtered reduced words

\[
R_L(W;x)=\sum_E
\chi(E/L)e^{-xE}V_E.
\tag{3}
\]

**Replacement lemma.** If these vectors are bounded in \(\mathcal H\) as \(L\to\infty\), for every triple in an open seed family, that family has mixed reflection positivity jointly with all words of length at most two.

The proof of the sharp-cutoff criterion applies without change to these weights. For each fixed ordinary low-point probe \(Q\), absolute single-pair convergence and bounded convergence of the scalar series give

\[
\langle Q,R_L(W;x)\rangle\longrightarrow B(Q,\widetilde W(x)).
\tag{4}
\]

Density of the low-point probes and the assumed norm bound give a Hilbert weak limit \(v_W\). Differentiating the established identity \(B(Q,W)=\langle Q,v_W\rangle\) in \(Q\)'s coordinates includes all finite descendant probes. For another triple \(W'\) in the seed, the same one-pair OPE and Hermiticity then give

\[
B(W',W)
=\lim_L B(W',R_L(W))
=\lim_L\langle v_{W'},R_L(W)\rangle
=\langle v_{W'},v_W\rangle.
\tag{5}
\]

The factor used to normalize (1) is a positive real separable factor and does not change positivity. Mixed analytic-kernel continuation, finite differences, and compact smearing give the same extensions as in the earlier criterion. No simultaneous double OPE has been assumed.

This argument works for any uniformly bounded finite spectral weights tending to one group by group. The particular smooth weights (2) admit a useful sufficient analytic condition.

## Coefficients on a radial-phase line

Fix \(\sigma>a\). Let \(q\) be any finite linear combination of normalized homogeneous one-field states. The four-point function with this probe supplies

\[
f_q(t)
=\sum_E e^{-\sigma E}e^{-itE}
       \langle q,V_E\rangle,
\qquad t\in\mathbb R.
\tag{6}
\]

For each fixed \(q\), this scalar series is absolutely and uniformly convergent on the whole real \(t\) axis. Its absolute majorant is exactly the source expansion at the real abscissa \(\sigma\). Finite descendant probes are covered by the already proved low-point differentiation theorem.

Equation (6) is the scalar Dirichlet continuation in imaginary radial time. Its definition does not assume a global geometric complexification of the higher-point correlator, or a Hilbert vector for the triple.

The following is an explicit additional condition:

**Hilbert-tempered phase condition.** There is a continuous complex-linear map

\[
\mathcal F_\sigma:\mathcal S(\mathbb R)\longrightarrow\mathcal H
\tag{7}
\]

such that, for every such \(q\) and every Schwartz test function \(\phi\),

\[
\langle q,\mathcal F_\sigma(\phi)\rangle
=\int_{\mathbb R}\phi(t)f_q(t)\,dt.
\tag{8}
\]

Equivalently, there are a finite integer \(m\) and \(C<\infty\) such that

\[
\left|\int\phi(t)f_q(t)\,dt\right|
\leq C\|q\|\,
\max_{0\leq j\leq m}
\sup_t(1+|t|)^m|\phi^{(j)}(t)|
\tag{9}
\]

for all finite one-field \(q\) and all \(\phi\). The bound uniform in the Hilbert norm of \(q\) is the substantive requirement. A separate temperedness bound for each fixed field label does not imply (9).

The equivalence follows from the Riesz representation theorem and the finite-seminorm definition of continuity on Schwartz space. Each scalar functional is already defined by (6), so there is no ambiguity concerning the weak components of (7).

## Smoothing theorem

**Theorem.** If (7)–(8) hold at \(\sigma\), then for every \(\varepsilon>0\), the vectors

\[
R_L(W;\sigma+\varepsilon)
=\sum_E\chi(E/L)e^{-(\sigma+\varepsilon)E}V_E
\tag{10}
\]

converge strongly in \(\mathcal H\).

In particular, the condition at one radial-phase line supplies bounded reduced approximants after any additional positive radial contraction. It requires no gap or spectral density bound.

### Proof

Use the Fourier convention

\[
\widehat\phi(E)=\int_{\mathbb R}e^{-itE}\phi(t)\,dt.
\]

Choose a smooth function \(\eta\) equal to zero on \((-\infty,-1]\) and to one on \([0,\infty)\), and set

\[
g_\varepsilon(E)=\eta(E)e^{-\varepsilon E}.
\tag{11}
\]

This is a Schwartz function on the whole real line. So is

\[
g_{\varepsilon,L}(E)=g_\varepsilon(E)\chi(E/L),
\]

and

\[
g_{\varepsilon,L}\longrightarrow g_\varepsilon
\quad\text{in }\mathcal S(\mathbb R).
\tag{12}
\]

For example, on the changing cutoff region \(E\asymp L>0\), every derivative is bounded by an exponential \(e^{-\varepsilon L}\) times a fixed polynomial in \(L\); the negative part is eventually unchanged. This verifies every Schwartz seminorm in (12).

Let \(\phi_L,\phi\) be their inverse Fourier transforms. Fourier inversion is continuous on Schwartz space, so \(\phi_L\to\phi\) there. Continuity of (7) gives

\[
\mathcal F_\sigma(\phi_L)\longrightarrow
\mathcal F_\sigma(\phi)
\quad\text{in }\mathcal H.
\tag{13}
\]

For each fixed \(q\), the absolutely convergent scalar series (6) may be integrated against \(\phi_L\): its uniform absolute majorant times \(\|\phi_L\|_1\) is finite. Hence

\[
\begin{aligned}
\langle q,\mathcal F_\sigma(\phi_L)\rangle
&=\sum_Ee^{-\sigma E}\widehat\phi_L(E)
       \langle q,V_E\rangle\\
&=\sum_E\chi(E/L)e^{-(\sigma+\varepsilon)E}
       \langle q,V_E\rangle.
\end{aligned}
\tag{14}
\]

Only finitely many energies occur on the last line. Since the finite one-field states are dense, it identifies \(\mathcal F_\sigma(\phi_L)\) with the finite vector (10). Equation (13) proves the theorem.

The components of its limit are the actual probe coefficients at \(\sigma+\varepsilon\), by dominated convergence in (6). This norm identification has been derived from (7), rather than inserted as a multi-insertion Hilbert-space axiom.

## Six-point consequence and scope

Suppose the Hilbert-tempered phase condition holds for each radial triple family in an open geometric seed, at some allowed \(\sigma\). Apply the smoothing theorem after further contraction and the replacement lemma to any finite collection of these families. Their mixed Gram kernel is positive on the corresponding small radial intervals. Analytic continuation along their separated radial paths extends it to the target configurations; the same finite-label argument used in [pair-cover positivity](pair-cover-positivity.md) permits different starting abscissae for the finitely many families.

If this condition is available for arbitrary triple labels and geometries, it proves the unrestricted three-insertion milestone, including descendants, the empty word, and compact smearing. The proof does not require that the sharp canonical source cutoffs be norm bounded.

All scalar data in (6) are computed from four-point functions and the common pair OPE. The unproved step is a bound uniform over normalized one-field probes, as in (9). Ordinary fixed-field Wightman temperedness, pointwise Euclidean analyticity, and separate scalar absolute convergence do not state such a bound. Thus this is a new sufficient four-point criterion, not a consequence currently established for every weak CFT.

A simple sufficient version is a strongly measurable Hilbert-valued function \(F_\sigma(t)\) with the components (6) and

\[
\|F_\sigma(t)\|\leq C(1+|t|)^N.
\tag{15}
\]

Integration against Schwartz functions then defines (7). A uniformly bounded Hilbert-valued radial-phase continuation is the case \(N=0\). Condition (7) is more flexible: it allows an actual Hilbert-valued distribution rather than requiring pointwise Hilbert vectors on the whole line.

## Strict distinction from sharp cutoff control

The earlier sharp-cutoff bound implies the present condition after an arbitrarily small extra contraction. Indeed, suppose

\[
B(T)=\sum_{E\leq T}e^{-x_0E}V_E,
\qquad \sup_T\|B(T)\|\leq M.
\]

For \(z=\varepsilon+it\), \(\varepsilon>0\), vector-valued summation by parts gives

\[
\sum_E e^{-(x_0+\varepsilon+it)E}V_E
=z\int_0^\infty e^{-zu}B(u)\,du.
\tag{16}
\]

The Bochner integral converges absolutely in norm and is bounded by \(M|z|/\varepsilon\). The boundary term for a finite cutoff is \(e^{-zT}B(T)\), which vanishes as \(T\to\infty\). Thus a bounded sharp sequence gives at most linear Hilbert growth along every slightly more contracted phase line.

There is an explicit positive abstract example satisfying (15), while every fixed-radius sharp source sequence has unbounded norms. Let \((e_n)\) be an orthonormal basis and set

\[
\epsilon_n=e^{-3n^2},\qquad C_n=e^{n^2},\qquad
V_{n,+}=C_ne_n,\qquad V_{n,-}=-C_ne_n,
\]

with respective source energies \(n\) and \(n+\epsilon_n\). The Hilbert coordinate sum is

\[
F(z)=\sum_{n\geq1}
C_n\bigl(e^{-nz}-e^{-(n+\epsilon_n)z}\bigr)e_n,
\qquad \Re z>0.
\tag{17}
\]

For \(\Re z=\sigma>0\),

\[
|1-e^{-\epsilon_nz}|
=\left|\int_0^{\epsilon_n}z e^{-uz}\,du\right|
\leq\epsilon_n|z|.
\]

Consequently

\[
\|F(\sigma+it)\|
\leq|\sigma+it|
\left(\sum_{n\geq1}e^{-4n^2-2n\sigma}\right)^{1/2}.
\tag{18}
\]

Thus (15) holds with at most linear growth, and (17) is locally Hilbert-holomorphic. The corresponding Gram kernel \(\langle F(z),F(w)\rangle\), with the usual conjugation in its first argument, is positive.

However, a sharp energy cutoff at \(n\), before including \(n+\epsilon_n\), has an \(e_n\) component of magnitude

\[
C_ne^{-\sigma n}=e^{n^2-\sigma n}\longrightarrow\infty.
\tag{19}
\]

All preceding pairs may already have canceled; they cannot remove this orthogonal component. The sharp-cutoff sufficient bound therefore fails at every \(\sigma>0\), whereas the smoothing theorem applies. This example concerns freely chosen coefficient vectors, not actual conformal OPE data.

## Test against the negative construction

The [open fusion counterexample](fusion-order-lemma.md) has a Hilbert-holomorphic coordinate vector \(c(z)\) and a scalar kernel

\[
K(z,w;\tau)=
\langle c(z),e^{-\tau D}c(w)\rangle
+g(z)g(w)t(\tau).
\tag{20}
\]

For a fixed \(\tau>0\) with \(t(\tau)\ne0\), the phase family
\(e^{-\tau D/2}c(\sigma+it)\) cannot define a tempered distribution with values in its output Hilbert space, for any \(\sigma>0\).

Otherwise the smoothing theorem, applied to the finite source vectors \(e^{-\tau D/2}v_i\), would give norm-convergent smoothly filtered source sums at every larger abscissa. The construction's exact finite-row fusion identity and absolute outer convergence would then identify its prescribed kernel with the Hilbert pairing on that open region, contradicting the nonzero last term in (20). The same conclusion holds after the [common selfadjoint-field doubling](pair-operator-extension.md), which preserves the coordinate vector and scalar defect.

Thus local graph holomorphy and Hilbert-valued coordinate synthesis do not secretly supply (7). The new condition tests a global radial-phase growth property which those abstract negative constructions necessarily violate. Whether the complete conformal and mixed-channel identities enforce this property for actual pair sources remains a concrete unresolved question.

## Completion of the probe space

There is an exact weak-to-strong formulation of the missing uniformity. For any \(q\in\mathcal H\), including infinite one-field superpositions, define a locally finite scalar distribution on the source-energy axis by

\[
\mu_q(g)=\sum_E e^{-\sigma E}\langle q,V_E\rangle g(E),
\qquad g\in C_c^\infty(\mathbb R).
\]

The sum is finite, so its definition requires no extension of a CFT correlator to infinite field labels.

**Lemma.** The Hilbert-tempered phase condition is equivalent to the assertion that \(\mu_q\) extends to a tempered distribution for every \(q\in\mathcal H\). Under that assertion, no uniform bound need be stipulated separately: Baire's theorem supplies it.

To prove the nontrivial direction, let \(p_m\) be the increasing Schwartz seminorm appearing in (9), now in the energy variable, and put

\[
F_{m,k}=\{q\in\mathcal H:
|\mu_q(g)|\leq k p_m(g)
\text{ for every }g\in C_c^\infty(\mathbb R)\}.
\]

Each \(F_{m,k}\) is closed in the Hilbert norm, because each compactly supported test involves a finite vector of coefficients. Individual temperedness for every \(q\) says that the countable union of these sets covers \(\mathcal H\). Baire gives a ball contained in some \(F_{m,k}\). Subtract the estimates for its center and a point in a smaller concentric ball, then rescale. This gives one constant \(C\) such that

\[
|\mu_q(g)|\leq C\|q\|p_m(g)
\quad(q\in\mathcal H,\ g\in C_c^\infty).
\]

The Riesz representation theorem bounds the finite vector \(\sum_Ee^{-\sigma E}g(E)V_E\) by \(Cp_m(g)\). Density of compactly supported smooth functions in Schwartz space extends this vector map continuously to all Schwartz tests. Fourier transformation gives (7)–(8). The converse follows by applying a continuous Hilbert probe to that vector distribution.

For finite-energy \(q\), the scalar distribution \(\mu_q\) is already a finite-variation measure by the original absolute OPE. This alone is insufficient: the algebraic finite-energy span is dense but is not the complete Hilbert space on which the Baire argument operates. Thus failure of the phase criterion entails at least one Hilbert probe with an untempered energy distribution, even though every finite truncation of that probe has a tempered scalar distribution.

The subsequent [full-family transfer bound](family-transfer.md) controls all descendants of any finite collection of primary multiplets, of arbitrary spin, at one common sufficient outgoing radial margin. The remaining completion problem concerns the entire output Hilbert space; neither a finite set of field labels nor separate bounds for each such set supplies the necessary conclusion.
