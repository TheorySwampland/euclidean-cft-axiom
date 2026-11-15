# Removing the frequency gap for a Gaussian four-point field

Status: a field-specific energy bound under the exact weak axioms and an exact generalized-free scalar self-four-point function, obtained on 2026-11-15; not independently reviewed. For scaling dimension \(\delta>1/2\), the unfiltered Minkowski Schwartz field has a linear translation-energy bound. A possible zero-frequency remainder is excluded using decay of the actual finite-radial-energy matrix coefficients. The resulting smooth-translation-energy domain is invariant under this field, and its c-number commutator holds there as an operator identity. The subsequent radial and restricted higher-word consequences are linked below; the unrestricted positivity proposition remains open.

## Statement

Retain the closed Minkowski scalar field \(\Phi(f)\), positive translation Hamiltonian \(H=H_M\), radial finite-energy core \(\mathcal D\), and Gaussian self-four-point hypothesis of [the frequency-gap note](minkowski-frequency-bound.md). Assume \(\delta>1/2\). Then there are a finite integer \(N\) and a constant \(C\), independent of the incoming vector, such that

\[
\boxed{
\operatorname{Dom}H\subset\operatorname{Dom}\Phi(f),
\qquad
\|\Phi(f)u\|\leq C p_N(f)\|(1+H)u\|,
}
\tag{1}
\]

for \(f\in\mathcal S(\mathbb R^d)\), where one may use the Fourier Schwartz seminorm

\[
p_N(f)=\sup_p(1+|p|)^N|\widehat f(p)|
\tag{2}
\]

with any fixed integer \(N>\delta\), changing the constant accordingly. The norm \(|p|\) in (2) is Euclidean. Fourier normalization factors are absorbed into \(C\).

This is a bound for the original closed field, not only for a newly defined sum of frequency pieces. The proof of that identification is essential.

## Vacuum measure

The vacuum two-point function fixes a positive measure \(\mu_\delta\) on the forward cone. Write \(\nu=(d-2)/2\) and \(p^2=(p^0)^2-|\boldsymbol p|^2\). Up to a positive normalization,

\[
\begin{aligned}
d\mu_\delta(p)
&=\mathbf1_{p^0>0}\mathbf1_{p^2>0}
(p^2)^{\delta-d/2}\,d^dp,
&&\delta>\nu,\\
d\mu_\nu(p)
&=\mathbf1_{p^0>0}\delta(p^2)\,d^dp.
\end{aligned}
\tag{3}
\]

The first expression is the homogeneous Kallen–Lehmann weight for the conformal two-point function; see, for example, [Dutsch–Rehren, Section 2.2](https://arxiv.org/pdf/math-ph/0209035). Only the vacuum two-point measure is used here, not a Fock realization of the complete theory.

Integrating spatial momenta at fixed \(p^0=\omega>0\) gives

\[
d\overline\mu_\delta(\omega)
=c_{d,\delta}\omega^{2\delta-1}\,d\omega,
\qquad c_{d,\delta}>0.
\tag{4}
\]

For \(\delta>\nu\), set \(\boldsymbol p=\omega\boldsymbol r\) in the unit ball; the remaining beta integral is finite because \(\delta-d/2>-1\). At \(\delta=\nu\), integration over the massless shell gives the same power. Thus the energy marginal is absolutely continuous, has no atom at zero, and has mass \(O(\epsilon^{2\delta})\) below energy \(\epsilon\).

Use the symmetric measure \(\lambda_\delta=\mu_\delta+\mu_\delta\circ(-1)\), and define

\[
b_\delta(f)^2
=\int|\widehat f(p)|^2\,d\lambda_\delta(p)
=\|\Phi(f)\Omega\|^2+\|\Phi(\overline f)\Omega\|^2.
\tag{5}
\]

## From a frequency band to the Hamiltonian graph norm

Suppose \(\widehat f\) vanishes for \(|p^0|<\epsilon\). Split it into its positive- and negative-frequency parts; both are Schwartz because of the gap. The creation and annihilation bounds already proved imply

\[
\|\Phi(f)P_{[0,E]}^H\|
\leq \sqrt2\,\sqrt{1+E/\epsilon}\,b_\delta(f).
\tag{6}
\]

This controls an entire spectral subspace, without its dimension entering.

For \(u\in\operatorname{Dom}H\), decompose it into the subspace below energy one and the dyadic intervals \([2^j,2^{j+1})\), \(j\geq0\). Equation (6) bounds the sum of the image norms by a constant times

\[
(1+\epsilon^{-1/2})b_\delta(f)
\left(\|P_{<1}^Hu\|
+\sum_{j\geq0}2^{j/2}\|P_{[2^j,2^{j+1})}^Hu\|\right).
\]

Cauchy–Schwarz bounds the sum by \(C\|(1+H)u\|\), using \(\sum_j2^{-j}<\infty\). The original closed field contains each finite spectral truncation by the frequency-gap theorem. Closedness then gives

\[
\boxed{
\|\Phi(f)u\|
\leq C(1+\epsilon^{-1/2})b_\delta(f)\|(1+H)u\|,
\qquad u\in\operatorname{Dom}H.
}
\tag{7}
\]

## Summing low and high frequencies

Choose a real even smooth dyadic partition \(\sum_{k\in\mathbb Z}\chi_k(\omega)=1\) for \(\omega\ne0\), with bounded overlap and

\[
\operatorname{supp}\chi_k
\subset\{2^{k-1}\leq|\omega|\leq2^{k+1}\}.
\]

Define \(\widehat f_k(p)=\chi_k(p^0)\widehat f(p)\). Equations (3)–(4) give

\[
\begin{aligned}
b_\delta(f_k)&\leq C p_N(f)2^{k\delta},&&k\leq0,\\
b_\delta(f_k)&\leq C p_N(f)2^{k(\delta-N)},&&k\geq0.
\end{aligned}
\tag{8}
\]

For the high-frequency estimate, the cone support implies \(|p|\geq|p^0|\). For the low-frequency estimate, it implies \(|\boldsymbol p|\leq|p^0|\), so only a bounded momentum region is sampled.

Consequently

\[
\mathcal Q_\delta(f)
:=\sum_k(1+2^{-k/2})b_\delta(f_k)
\leq C_{d,\delta,N}p_N(f)<\infty
\tag{9}
\]

when \(\delta>1/2\) and \(N>\delta\). The strict low-frequency exponent is \(\delta-1/2\).

Equation (7) therefore defines an absolutely convergent sum

\[
A(f)u=\sum_k\Phi(f_k)u,
\qquad u\in\operatorname{Dom}H,
\tag{10}
\]

in operator norm from \(\operatorname{Dom}H\), equipped with \(\|(1+H)u\|\), to \(\mathcal H\). It is linear and continuous in \(f\), with bound \(C\mathcal Q_\delta(f)\). This does not yet identify it with \(\Phi(f)\) at zero frequency.

## Identification of the zero-frequency remainder

Fix \(u,v\in\mathcal D\). Such vectors belong to \(\operatorname{Dom}H\), by the finite-band formula for \(H_M\). The scalar functional

\[
Z_{u,v}(f)=\langle v,\Phi(f)u-A(f)u\rangle
\tag{11}
\]

is tempered. If \(\widehat f\) vanishes in a neighborhood of \(p^0=0\), the dyadic sum converges to \(f\) in Schwartz topology, and the original finite-input field continuity gives \(Z_{u,v}(f)=0\). Thus its Fourier support is contained in the hyperplane \(p^0=0\).

A tempered distribution supported on that hyperplane has finite order in its normal variable. Equivalently, it is a finite sum of normal derivatives of \(\delta(p^0)\) with tempered coefficients in \(\boldsymbol p\). This follows by retaining the finite normal Taylor jet of a test function at the hyperplane. Therefore, for a translated test \(f_t(X)=f(X-te_0)\),

\[
t\longmapsto Z_{u,v}(f_t)
\tag{12}
\]

is a polynomial. We show it tends to zero.

First consider one fixed nonzero-frequency band. The bound (7) makes

\[
g\longmapsto\langle v,\Phi(g)u\rangle
\tag{13}
\]

continuous in the norm \(b_\delta(g)\) for tests in that band. Riesz representation on the closure of their restrictions in \(L^2(\lambda_\delta)\) writes (13) as an integral of \(\widehat g\) against a fixed \(L^2\) vector. For \(g=(f_k)_t\), its integrand is an \(L^1(\lambda_\delta)\) function times the phase \(e^{ip^0t}\). The absolutely continuous energy marginal (4) makes the pushforward an \(L^1\) function of \(p^0\). Riemann–Lebesgue therefore gives

\[
\langle v,\Phi((f_k)_t)u\rangle\longrightarrow0
\qquad(|t|\to\infty).
\tag{14}
\]

The summable bound (9) is unchanged by translation phases. Dominated convergence over the dyadic sum gives the same decay for \(\langle v,A(f_t)u\rangle\).

Second, the actual one-field coefficient between these radial finite-energy probes is a bounded smooth function that vanishes at Minkowski infinity, by equation (21) of [the preceding note](minkowski-frequency-bound.md). Integrating it against the translated Schwartz test and using dominated convergence gives

\[
\langle v,\Phi(f_t)u\rangle\longrightarrow0.
\tag{15}
\]

The polynomial (12) consequently vanishes identically. At \(t=0\), this proves \(Z_{u,v}(f)=0\). Density of \(\mathcal D\) in the testing vector \(v\) yields

\[
\Phi(f)u=A(f)u,\qquad u\in\mathcal D.
\tag{16}
\]

Finally, \(\mathcal D\) is a core for the self-adjoint generator \(H\). Approximate any \(u\in\operatorname{Dom}H\) in its graph norm by vectors in \(\mathcal D\). Equation (10) gives convergence of the field images, and closedness of the original \(\Phi(f)\) identifies their limit. This proves (1) on the entire Hamiltonian domain. In particular, no additional zero-transfer operator has been discarded.

## An invariant domain for this field

Set

\[
\mathcal D_\infty(H)=\bigcap_{n\geq0}\operatorname{Dom}H^n.
\tag{17}
\]

It contains the vacuum and the finite radial-energy core. Closed-field time covariance and (1) show, for \(u\in\operatorname{Dom}H^2\), that

\[
H\Phi(f)u=\Phi(f)Hu+i\Phi(\partial_0 f)u.
\tag{18}
\]

One need not assume the left side exists: differentiate \(e^{itH}\Phi(f)u=\Phi(f_t)e^{itH}u\). The right side is strongly differentiable because \(e^{itH}u\) is differentiable in the \(H\)-graph norm and the field is bounded from that graph norm to \(\mathcal H\). This proves membership in \(\operatorname{Dom}H\) and (18).

Iteration gives, for every \(n\),

\[
\|(1+H)^n\Phi(f)u\|
\leq C_n\sum_{j=0}^{n}\mathcal Q_\delta(\partial_0^j f)
\|(1+H)^{n+1}u\|.
\tag{19}
\]

Thus \(\mathcal D_\infty(H)\) is invariant under all Schwartz smearings of this scalar field. The global Minkowski quadratic-form commutator extends from the finite radial core by its \(H\)-graph density and (1). Since both successive products now exist on (17), it is an actual c-number operator commutator on this domain.

This domain concerns \(\psi\) and its smearings. No corresponding energy bound or invariant-domain assertion for every other CFT field has been established. Nor does construction of these positive operator products by itself identify every prescribed higher Euclidean correlator with them.

## The endpoint is a different energy question

The strict condition \(\delta>1/2\) is not merely a cosmetic loss in the summation. In the ordinary positive free scalar theory in \(d=3\), \(\delta=1/2\), a generic spacetime smearing need not satisfy (1) with the Minkowski Hamiltonian.

Let \(v\) be its one-particle smearing vector, nonzero at zero momentum, and let \(\omega=p^0\). The massless energy measure has constant density near zero. Set

\[
I_R=\int_{e^{-R}\leq\omega\leq1}\frac{|v|^2}{\omega}\,d\mu
\sim cR,
\qquad
h_R=\sqrt{E_*/I_R}\,
\frac{\mathbf1_{[e^{-R},1]}(\omega)v}{\omega},
\tag{20}
\]

with fixed \(E_*>0\). Each \(h_R\) is a legitimate one-particle vector. For its normalized coherent vector \(\mathrm e(h_R)\), the Fock identities give

\[
\begin{aligned}
\|(1+H)\mathrm e(h_R)\|^2
&=(1+E_*)^2+\frac{E_*}{I_R}
\|\mathbf1_{[e^{-R},1]}v\|^2,\\
\langle\mathrm e(h_R),\Phi(f)\mathrm e(h_R)\rangle
&=2\sqrt{E_* I_R}.
\end{aligned}
\tag{21}
\]

The first expression stays bounded and the second diverges. Hence no bound of the form (1) holds for that smearing at the endpoint. This is an admissible positive free theory, not a counterexample to reflection positivity. Its radial point-field bound is supplied separately by [the harmonic free-scalar argument](free-scalar-transfer.md); radial and Minkowski translation energy cannot be interchanged in this infrared question.

## Radial continuation

The subsequent [radial point-field theorem](gaussian-radial-bound.md) completes the frequency-and-angular reproducing-test step: the doubly damped point field is bounded, with a polynomial incoming-interval estimate and no multiplicity factor. The [bounded-insertion theorem](bounded-insertion-positivity.md) then uses the original single-pair OPE to identify positive Hilbert products with every prescribed word containing at most two insertions outside the controlled field class. The later [rigidity theorem](gaussian-rigidity.md) determines the scalar-only correlators to be Gaussian. Mixed words with three unrestricted insertions remain outside these results.
