# Conformal noise model obstruction

Status: research derivation, 2026-11-15; not independently reviewed. The ordinary finite-moment Lévy convolution and nonderivative AdS contact-cumulant routes examined here do **not** yield a counterexample to the fixed CFT proposition. Flat-space dilation covariance fails, the naive hyperbolic noise two-point integral diverges at separated points, and a repaired exact contact hierarchy fails the ordinary discrete single-pair OPE. The subsequent [finite Gaussian-prefix theorem](wick-prefix-closure.md) removes the former extra composite-closure hypothesis: a first nonzero contact cumulant at any even order produces the contradiction in a mixed four-point function of forced local fields.

## Source and hypothesis boundary

The authoritative target is [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), with the source boundary in [the input guide](../input/README.md). Section 2.3 of [the locked Kravchuk–Qiao–Rychkov source](../input/arxiv-2104.02090v2/source/paper2.tex) requires ordinary primary fields of real dimension, their ordinary derivatives, finitely many primary dimensions in every bounded interval, and pointwise absolute single-pair OPE convergence after the prescribed finite grouping. The argument below uses that exact grouping and does not assume simultaneous OPE convergence or full reflection positivity.

This is a new model exclusion, separate from the position-independent auxiliary and Wick constructions in [the earlier hierarchy note](hierarchy-model.md). It concerns one homogeneous convolution kernel in flat space, or one equal-weight nonderivative bulk-to-boundary kernel on hyperbolic space. It does not exclude every nonlocal stochastic construction, derivative interaction, renormalized boundary prescription, or nonperturbatively resummed AdS model.

The primary literature supplies useful motivation but no admissible negative model. Albeverio–Gottschalk–Wu construct complete elementary-field moment hierarchies from convoluted Lévy noise and identify positivity failures; their equation (19), Proposition 3.9 and equation (31) give the cumulant formula used below. Their massive kernels are not conformal models. [Original paper, math-ph/0409056](https://arxiv.org/pdf/math-ph/0409056). The later Albeverio–Gottschalk positive-metric no-go theorem is a theorem about its stated noise-derived relativistic fields; it does not verify the target CFT field closure, spectrum or OPE. [Original paper, 1506.01329v2](https://arxiv.org/abs/1506.01329v2).

## Flat-space scaling obstruction

Let \(\eta\) be a centered independently scattered Lévy noise with translation-invariant control measure \(dy\), all required finite moments, Gaussian variance \(\sigma^2\), and positive Lévy measure \(\nu\). Let

\[
\phi(x)=\int_{\mathbb R^d}K(x-y)\,\eta(dy),
\qquad K(\lambda x)=\lambda^{-\beta}K(x).
\]

Assume that the following separated-point cumulant integrals exist without a scale-dependent subtraction:

\[
S_n^T(x_1,\ldots,x_n)
=c_n\int_{\mathbb R^d}\prod_{i=1}^nK(x_i-y)\,dy,
\quad
c_2=\sigma^2+\int s^2\nu(ds),
\quad c_4=\int s^4\nu(ds).
\tag{1}
\]

The moment hierarchy is obtained by summing products of these cumulants over set partitions. A change of integration variable gives

\[
S_n^T(\lambda x_1,\ldots,\lambda x_n)
=\lambda^{d-n\beta}S_n^T(x_1,\ldots,x_n).
\tag{2}
\]

If \(\phi\) were a scalar primary of dimension \(\Delta\), covariance of its moments would imply covariance of every cumulant, because every term in the moment–cumulant relation has the same total number of external fields. Every nonzero cumulant in (2) would therefore require

\[
\Delta=\beta-\frac d n.
\tag{3}
\]

For a nonzero positive Lévy measure with finite fourth moment, \(c_2>0\) and \(c_4>0\). For example, for the usual positive Riesz kernel, both corresponding separated-point integrals are nonzero whenever they converge. The requirements from \(n=2\) and \(n=4\) contradict each other for every \(d>0\). More generally the same conclusion holds whenever both integrals in (1) are nonzero. A fixed intensity parameter cannot fix (3); allowing that parameter to transform would compare different theories instead of proving covariance of one theory.

Thus removing the mass from the known massive indefinite-metric examples does not by itself produce a conformal hierarchy. A kernel family, scale-dependent noise, or a nontrivial limiting prescription would be a different construction requiring its own all-point covariance and OPE verification.

## Hyperbolic two-point obstruction

The hyperbolic upper half-space offers a natural way to make every contact cumulant conformally covariant. Write

\[
d\mu(X)=z^{-d-1}\,dz\,d^dy,
\qquad
K_\Delta(X;x)=\left(\frac z{z^2+|y-x|^2}\right)^\Delta,
\qquad X=(z,y),\quad z>0,
\]

and define

\[
D_{n,\Delta}(x_1,\ldots,x_n)
=\int_{\mathbb H^{d+1}}d\mu(X)\prod_{i=1}^nK_\Delta(X;x_i).
\tag{4}
\]

Hyperbolic isometries induce boundary conformal transformations, and the measure is invariant, so a convergent integral (4) has the covariance of \(n\) scalar primaries of dimension \(\Delta\). The standard four-point contact integral and this unnormalized kernel are given in equations (8)–(10) of [Rastelli–Zhou, 1710.05923v2](https://arxiv.org/html/1710.05923v2).

However, a direct bulk white-noise integral \(\phi(x)=\int K_\Delta(X;x)\eta(dX)\) would have covariance \(c_2D_{2,\Delta}\), which diverges even when \(x_1\ne x_2\). For a simple lower bound, restrict to \(0<z<\epsilon\) and \(y=x_1+zu\), \(|u|<1\). Then, uniformly for this bounded \(u\)-region,

\[
K_\Delta(X;x_1)
=z^{-\Delta}(1+|u|^2)^{-\Delta},
\qquad
K_\Delta(X;x_2)
\sim z^\Delta|x_1-x_2|^{-2\Delta},
\]

while \(d\mu=z^{-1}dz\,d^du\). Consequently

\[
D_{2,\Delta}(x_1,x_2)
\geq C|x_1-x_2|^{-2\Delta}\int_0^\epsilon\frac{dz}{z}
=+\infty
\qquad(\Delta>0).
\tag{5}
\]

This endpoint estimate works for every positive \(\Delta\). For \(2\Delta\leq d\), there is also divergence on generic boundary patches away from the external points. Equation (5) is a separated-point failure, so changing distributions supported only at coincident boundary insertions cannot remove it.

This conclusion concerns the direct integral (4). It must not be confused with a Gaussian bulk Green covariance and a local bulk interaction. Gottschalk–Thaler use that latter construction, with a prescribed covariance subtraction, and prove conditional preservation of reflection positivity when the cutoff limit exists; they do not supply the needed negative example. [Original paper, math-ph/0611006v2, Theorem 2](https://arxiv.org/html/math-ph/0611006v2).

## Repaired contact hierarchy

Give the noise route the favorable repair of replacing its divergent second cumulant by an ordinary generalized free covariance,

\[
\kappa_2(x_1,x_2)=C(x_1,x_2)=|x_1-x_2|^{-2\Delta},
\quad
\kappa_{2m}=c_{2m}D_{2m,\Delta}\quad(m\geq2),
\quad
\kappa_{2m+1}=0.
\tag{6}
\]

Define every elementary-field moment by the finite set-partition formula

\[
G_N(x_1,\ldots,x_N)
=\sum_{\pi\in\operatorname{Part}(N)}
\prod_{B\in\pi}\kappa_{|B|}(x_B),
\qquad \kappa_1=0.
\tag{7}
\]

Take \(\Delta>d/4\), and, to satisfy the elementary scalar descendant bound, also \(\Delta\geq(d-2)/2\). All even integrals used in (6) then converge at distinct points. Indeed the generic boundary condition is \(n\Delta>d\), and the condition near a single external endpoint is \((n-2)\Delta>0\); the remaining region follows by inversion or direct decay. The integrals are real-analytic away from collisions. Thus (6)–(7) are a substantial all-point elementary-field ansatz with permutation invariance and conformal covariance, rather than an isolated prescribed six-point function. No claim is made that this repair remains a probability law.

Already at four points it gives

\[
G_4=C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}
+c_4D_{4,\Delta}.
\tag{8}
\]

**Contact obstruction.** For every \(\Delta>d/4\) and \(c_4\ne0\), (8) cannot be extended to a complete system satisfying the ordinary locally finite absolutely convergent single-pair OPE of the target source. This assertion does not require any assumption about positivity of its composite fields.

### Collision calculation

Fix distinct nonzero \(a,b\in\mathbb R^d\) and a unit vector \(e\). As \(r\downarrow0\),

\[
D_{4,\Delta}(0,re,a,b)
=A_{d,\Delta}|a|^{-2\Delta}|b|^{-2\Delta}
\log\frac1r+O(1),
\tag{9}
\]

where

\[
A_{d,\Delta}
=\int_{S^d_+}\omega_z^{4\Delta-d-1}\,d\omega
=\frac{\pi^{d/2}\Gamma(2\Delta-d/2)}{\Gamma(2\Delta)}
>0.
\tag{10}
\]

Here the kernel has exactly the unnormalized convention in (4). To derive (9), set \(s=(z^2+|y|^2)^{1/2}\), \(\omega_z=z/s\), and choose \(R\) smaller than a fixed fraction of \(|a|\) and \(|b|\). On the annulus \(2r<s<R\),

\[
d\mu\prod_{i=1}^4K_\Delta(X;x_i)
=|a|^{-2\Delta}|b|^{-2\Delta}
\omega_z^{4\Delta-d-1}\frac{ds}{s}\,d\omega
\left[1+O\!\left(\frac r s+s\right)\right].
\tag{11}
\]

The error integrates to \(O(1)\), whereas the leading radial integral is \(\log(R/(2r))\). The angular integral is finite exactly when \(4\Delta>d\), and the beta integral gives (10). The inner region \(s<2r\) is \(O(1)\) after \((z,y)=r(u,v)\); local integrability at each of the two rescaled external points uses \(\Delta>0\), and generic-boundary integrability uses \(4\Delta>d\). The region \(s>R\) has an integrable bound uniform for small \(r\), so it also contributes \(O(1)\). This proves the stated asymptotic without a Mellin representation.

The disconnected terms in (8) satisfy

\[
C_{12}C_{34}=r^{-2\Delta}|a-b|^{-2\Delta},
\qquad C_{13}C_{24}+C_{14}C_{23}=O(1).
\]

Consequently, after the leading identity power is subtracted,

\[
G_4(0,re,a,b)-r^{-2\Delta}|a-b|^{-2\Delta}
=c_4A_{d,\Delta}|a|^{-2\Delta}|b|^{-2\Delta}
\log\frac1r+O(1).
\tag{12}
\]

### OPE contradiction

Expand the pair at \(x_1=0,x_2=re\) about \(x_0=0\). At fixed primary label \(k\) and descendant degree \(n\), the source's finite sum over tensor structures, tensor indices and derivative multiindices has the exact homogeneous form

\[
g_{k,n}(r)=a_{k,n}(e;a,b)\,r^{\Delta_k+n-2\Delta}.
\tag{13}
\]

The coefficient is independent of \(r\). This is just ordinary dilation covariance of the OPE coefficient, with spectator correlators evaluated at the fixed point \(0\). The source requires

\[
\sum_{k,n}|a_{k,n}|r_0^{\Delta_k+n-2\Delta}<\infty
\tag{14}
\]

for every sufficiently small fixed \(r_0>0\). The exponent set \(\{\Delta_k+n-2\Delta\}\) is bounded below and locally finite. Grouping equal exponents is therefore finite and permitted; no extra infinite regrouping is used.

An elementary consequence of (14) is that a nonzero such generalized power series has a lowest nonvanishing exponent \(p\), and

\[
F(r)=a_p r^p+o(r^p),\qquad a_p\ne0.
\tag{15}
\]

To prove this, divide by \(r^p\) and apply dominated convergence to the tail, using absolute convergence at \(r_0\). Local finiteness also provides a positive gap above \(p\). In particular, a series of this kind which is only \(O(\log(1/r))\) cannot have a negative lowest exponent; if all its exponents are nonnegative, it has a finite limit. Hence it cannot equal \(A\log(1/r)+O(1)\) for \(A\ne0\).

Subtracting the explicit leading power in (12) adds or changes only one coefficient of the generalized power series. Equations (12)–(15) are therefore incompatible. This proves the contact obstruction. Choosing additional primaries with shifted dimensions cannot repair the exact function: an infinite sequence accumulating at exponent zero would violate local finiteness, while a genuine shifted lowest dimension would give a power instead of the logarithm.

For finite-moment non-Gaussian positive Lévy noise, \(c_4=\int s^4\nu(ds)>0\). Thus its fourth cumulant cannot be tuned away while retaining a nonzero Poisson part. Arbitrary signed formal cumulants with \(c_4=0\) are outside the positive Lévy noise model. The next section excludes their natural Wick-composite closure under an explicit additional construction hypothesis.

## First signed contact cumulant

Suppose the centered even hierarchy (6)–(7) has

\[
c_4=\cdots=c_{2n-2}=0,
\qquad c_{2n}\ne0,
\qquad n\geq3,
\qquad 2n\Delta>d.
\tag{16}
\]

The coefficients may be signed; no probability measure is assumed. All elementary moments of order less than \(2n\) are exactly Gaussian. Suppose a complete weak-CFT realization exists. The [finite Gaussian-prefix theorem](wick-prefix-closure.md), with \(m=n-1\), then forces its original local-field space to contain the monic fields

\[
W_j(x)=:\!\phi(x)^j\!:\,,\qquad 0\leq j\leq n-1,
\quad W_0=\mathbf1,\quad W_1=\phi,
\tag{17}
\]

and forces their mixed correlators to obey the recursive point-split rule obtained by subtracting Gaussian contractions within each composite. Thus these are actual finite local-field combinations with that correlation rule, not merely labels attached to elementary correlators. In particular their two-point functions are

\[
\langle W_j(x)W_j(y)\rangle=j!\,C(x,y)^j
=j!\,|x-y|^{-2j\Delta},\qquad j<n.
\tag{18}
\]

The monic Wick fields are scalar primaries of dimension \(j\Delta\). The new derivation of their existence uses the positive pair Gram kernel, its polynomial fixed-energy coefficients, and the literal all-point OPE. Once these fields and their point-splitting rule are established, positivity is not needed for the logarithmic contradiction below. This section originally treated (17) as an extra construction hypothesis; that hypothesis has now been discharged for the stated exact hierarchy.

Put \(k=n-1\). The mixed four-point function has exactly \(2n\) elementary constituents before subtraction, and hence

\[
\begin{aligned}
&\langle W_k(x_1)\phi(x_2)W_k(x_3)\phi(x_4)\rangle\\
&\quad=G^{\mathrm{G}}_{W_k\phi W_k\phi}(x_1,x_2,x_3,x_4)
+c_{2n}D_{k\Delta,\Delta,k\Delta,\Delta}(x_1,x_2,x_3,x_4),
\end{aligned}
\tag{19}
\]

where \(G^{\mathrm{G}}\) is the ordinary Gaussian Wick-composite correlation function and

\[
D_{\mu_1,\mu_2,\mu_3,\mu_4}(x_i)
=\int d\mu(X)\prod_{i=1}^4K_{\mu_i}(X;x_i).
\]

To see (19), the only non-Gaussian partition at total order \(2n\) is the single \(2n\)-element block. Every Wick subtraction reduces the elementary order by at least two and therefore affects only Gaussian terms. The contact block survives with coefficient one, because the monic coincident product satisfies \(K_\Delta(X;x)^k=K_{k\Delta}(X;x)\). There is no extra factorial in this contribution. The mixed contact integral is finite: its generic-boundary condition is \(2n\Delta>d\), and at its heaviest external endpoint the strict integrability margin is \(2n\Delta-2k\Delta=2\Delta>0\). These margins also make the indicated merging limits finite.

The pair weights in each of the pairs \((1,2)\) and \((3,4)\) sum to \(n\Delta\). The annulus calculation (11) therefore gives

\[
\begin{aligned}
D_{k\Delta,\Delta,k\Delta,\Delta}(0,re,a,b)
&=A^{(n)}_{d,\Delta}|a|^{-2k\Delta}|b|^{-2\Delta}
\log\frac1r+O(1),\\
A^{(n)}_{d,\Delta}
&=\frac{\pi^{d/2}\Gamma(n\Delta-d/2)}{\Gamma(n\Delta)}>0.
\end{aligned}
\tag{20}
\]

Specifically the radial powers cancel, while the angular factor is \(\omega_z^{2n\Delta-d-1}\). The inner region is bounded after rescaling and the exterior region is uniformly integrable, with the same reasoning as for (9).

If the left side of (19) satisfied the source OPE for the pair \(W_k(0),\phi(re)\), it would be an absolutely convergent sum of pure powers with exponent set \(\{\Delta_p+\ell-n\Delta\}\), locally finite and bounded below. The Gaussian mixed four-point function has its usual ordinary convergent Wick OPE. Subtracting the latter preserves absolute convergence and local finiteness: the union of the two exponent sets is still locally finite. The resulting function would thus obey the elementary asymptotic property (15). Equation (20) contradicts that property because \(c_{2n}\ne0\).

Consequently moving the first nonzero contact cumulant to arbitrarily high even order does not evade the obstruction. No separate Wick-composite closure assumption is needed. For example, when \(c_4=0\), \(c_6\ne0\), the forced four-point function of \(W_2,\phi,W_2,\phi\) contains \(D_{2\Delta,\Delta,2\Delta,\Delta}\), whose leading collision coefficient is \(\pi^{d/2}\Gamma(3\Delta-d/2)/\Gamma(3\Delta)\). It cannot have the required ordinary discrete OPE when \(6\Delta>d\).

The previously missing induction is proved in [wick-prefix-closure.md](wick-prefix-closure.md). At step \(j<n\), the mixed pair Gram kernel uses only \(2j\) elementary constituents and is Gaussian. Subtracting \((j-1)C(r)W_{j-2}\) leaves homogeneous polynomial energy coefficients. Polynomial complexification and the cross theorem give the regular limit against arbitrary spectators; its constant coefficient is a finite primary of dimension \(j\Delta\) and norm squared \(j!\). Thus changing the proposed primary realization does not evade this exclusion. The result remains restricted to the exact contact cumulants (6)–(7), without a renormalized or resummed replacement.

## Perturbative boundary

The collision logarithm in (9) is the elementary position-space counterpart of the overlapping Mellin poles of a contact diagram. Rastelli–Zhou discuss that mechanism and its interpretation as a perturbative anomalous dimension in Section 3.2, equations (35) and (38)–(40), and give the constant contact Mellin amplitude in equation (41). [Primary source](https://arxiv.org/html/1710.05923v2).

The obstruction concerns treating (8) as an **exact** finite-coupling correlation function. A perturbative ordinary CFT can contain logarithms in each perturbative coefficient because

\[
r^{p+\gamma(g)}
=r^p\left[1+g\gamma_1\log r+O(g^2)\right]
\]

when \(\gamma(g)=g\gamma_1+O(g^2)\). An infinite completion can resum those terms into genuine powers. Accordingly this note does not infer that ordinary holographic CFTs are logarithmic CFTs. Allowing Jordan blocks for the dilation operator would instead change the target field convention; giving up two-point positivity alone would not remove the discrete-power contradiction.

The convergent range \(\Delta>d/4\) is part of the theorem. At or below that threshold, the bare four-point integral already diverges, and a renormalized prescription needs a separate analysis. Likewise, exact cancellations among several derivative/contact/exchange contributions or a nonperturbative resummation are outside the single-kernel contact hierarchy examined here. Such a candidate would have to demonstrate the actual ordinary discrete OPE for all fields and all spectator words before any negative Gram test became relevant.

The strongest conclusion is therefore an explicit failure of this natural conformal-noise construction at a required input axiom, rather than a negative answer to the CFT proposition. No admissible negative hierarchy or finite negative Gram test has been obtained by this route.
