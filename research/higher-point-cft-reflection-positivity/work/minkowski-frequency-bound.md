# Minkowski commutator and a frequency-gap bound

Status: a consequence of the exact weak axioms for an individual real scalar field, with a stronger conclusion when its self-four-point function is exactly Gaussian, obtained on 2026-11-15; not independently reviewed. The transported local commutator covers every pair in a common Minkowski chart. Schwartz smearings in that chart are well defined on the conformal orbit domain. Positive Minkowski translation energy then gives a multiplicity-independent operator bound for smearings supported a fixed distance from zero frequency. The unfiltered field bound and the unrestricted positivity proposition remain open.

## Pair coverage on the lifted cylinder

Write a cylinder point as \(x=(t,\Omega)\in\mathbb R\times S^{d-1}\), and let \(\theta(\Omega_1,\Omega_2)\in[0,\pi]\) be spherical distance. A standard Minkowski chart centered at \((t_0,\Omega_0)\) is the diamond

\[
\mathscr M(t_0,\Omega_0)
=\{(t,\Omega):|t-t_0|+\theta(\Omega,\Omega_0)<\pi\}.
\tag{1}
\]

Two points belong to a common such chart if and only if

\[
\boxed{
|t_1-t_2|+\theta(\Omega_1,\Omega_2)<2\pi.
}
\tag{2}
\]

Necessity follows from the two triangle inequalities relative to the chart center. For sufficiency, choose the time midpoint and a midpoint of a shortest spherical geodesic. Each point then has the same quantity \((|t_1-t_2|+\theta)/2<\pi\) in (1), including the antipodal case by choosing any shortest geodesic.

The family (1) is preserved by the connected conformal group on the cover. Each diamond is the chronological interval between \(p=(t_0-\pi,\Omega_0)\) and its central deck translate \((t_0+\pi,\Omega_0)\). Conformal maps preserve the chronological relation and commute with that deck translation. Their images are therefore diamonds of the same form.

Conversely, any two points in a common chart can be sent into an arbitrarily small common cylinder neighborhood. In the chart's ordinary Minkowski coordinates, first translate one point to the origin, then apply a sufficiently small positive dilation to both points. These are conformal transformations preserving that chart. Cylinder rotations and time translations identify its small neighborhood with one of the neighborhoods where the local result is known.

Consequently the union of conformal images of the local pair region in [the cylinder-boundary theorem](cylinder-boundary.md) is exactly the common-chart region (2). The [orbit-domain theorem](conformal-orbit-domain.md) therefore proves the generalized-free c-number quadratic-form commutator throughout (2), whenever the scalar self-four-point function is Gaussian. This includes every pair in any one fixed ordinary Minkowski spacetime. It does not identify different winding sectors of the cover.

The statement is distributional, including null-separated pairs. Equality on the open covering neighborhoods extends by a partition of unity to tests supported in (2); it is not merely a pointwise assertion away from the light cone.

## Schwartz tests in one chart

Choose the chart centered at \((0,e)\), write \(\Omega=(\boldsymbol n,\omega)\) with \(\omega=\Omega\cdot e\), and set

\[
q=\cos t+\omega,
\qquad
X^0=\frac{\sin t}{q},\qquad
\boldsymbol X=\frac{\boldsymbol n}{q}.
\tag{3}
\]

Inside the diamond, \(q>0\), and

\[
ds_M^2=q^{-2}ds_C^2,
\qquad d^dX=q^{-d}\,dt\,d\Omega.
\tag{4}
\]

For a scalar of dimension \(\delta\), define the transformed test

\[
(J_\delta f)(t,\Omega)
=q^{\delta-d}f(X(t,\Omega))
\tag{5}
\]

inside the diamond and zero outside it. This corresponds to \(\psi_M(X)=q^\delta\psi_C(t,\Omega)\).

**Test lemma.** Equation (5) is a continuous linear map from \(\mathcal S(\mathbb R^d)\) to the cylinder Schwartz test space. Its images are smooth, supported in the closed diamond, and flat on its boundary.

Here is an explicit bound controlling the corners as well as null infinity. With \(R=|\boldsymbol X|\),

\[
X^0\pm R=\tan\frac{t\pm\theta}{2},
\qquad
q^{-1}
=\tfrac12\sqrt{\bigl(1+(X^0+R)^2\bigr)
\bigl(1+(X^0-R)^2\bigr)}.
\tag{6}
\]

Thus \(q^{-1}\leq C(1+|X|)^2\). The distance parameter \(\rho=\pi-|t|-\theta\) is comparable to \((1+|X^0|+R)^{-1}\) near the boundary. Every cylinder derivative of (5) is a finite sum of derivatives of \(f\), multiplied by factors of at most polynomial growth in \(|X|\). Arbitrarily rapid Schwartz decay therefore bounds each such derivative by \(C_N\rho^N\), for every \(N\). This proves flat extension and continuity using finitely many Schwartz seminorms for each derivative bound. Nonintegral \(\delta\) causes no problem because its power multiplies a flat function.

Let \(T_h\) denote the closed cylinder field from [the orbit-domain construction](conformal-orbit-domain.md). Define

\[
\Phi(f)=T_{J_\delta f}.
\tag{7}
\]

The common orbit domain \(\mathcal D_{\rm orb}\) lies in every domain in (7), and \(f\mapsto\Phi(f)u\) is Hilbert-valued tempered for each \(u\in\mathcal D_{\rm orb}\). Poincare transformations and positive dilations preserve the chart; the closed-operator covariance theorem gives their covariance for (7).

For a Gaussian self-four-point function, the commutator identity on compactly supported Minkowski tests extends to all Schwartz tests by (5) and approximation in Schwartz topology. Hence

\[
\begin{aligned}
&\langle\Phi(\overline f)u,\Phi(g)v\rangle
-\langle\Phi(\overline g)u,\Phi(f)v\rangle\\
&\qquad=\sigma_\delta(f,g)\langle u,v\rangle,
\qquad u,v\in\mathcal D_{\rm orb},
\end{aligned}
\tag{8}
\]

where \(\sigma_\delta\) is the standard generalized-free Minkowski commutator pairing. No successive operator product is asserted in (8).

## Positive Minkowski energy

The self-adjoint generator of Minkowski time translations in the chart (3) is

\[
H_M=D+B,
\qquad
B=\tfrac12(P_e+K_e).
\tag{9}
\]

This normalization follows from the cylinder vector field \((1+\cos t\,\omega)\partial_t+\sin t\,V_e\) for unit Minkowski time translation, using the generator formulas in [the orbit-domain note](conformal-orbit-domain.md).

Its positivity follows directly from the positive radial representation. Put \(A=(P_e-K_e)/2\), so \(A\) is skew-adjoint and

\[
[A,D]=-B,\qquad[A,B]=-D.
\]

On the analytic finite-energy core,

\[
e^{sA}De^{-sA}=D\cosh s-B\sinh s.
\tag{10}
\]

Multiply by \(2e^s\) and let \(s\to-\infty\). Positivity of every conjugate of \(D\) gives \(D+B\geq0\) as a quadratic form on the core. Its essentially self-adjoint generator closure is consequently nonnegative. Lorentz covariance then gives the usual forward-cone joint spectrum for the translation subgroup.

The same finite-band generator estimates give

\[
\|H_Mu\|\leq C\|(D+1)u\|,
\qquad u\in\mathcal D.
\tag{11}
\]

The Minkowski generator need not have discrete spectrum. No assertion of local finiteness for \(H_M\) is made.

## A common core with bounded translation energy

For \(u\in\mathcal D_{\rm orb}\), closed-field covariance under Minkowski time translations shows that

\[
t\longmapsto\bigl(e^{itH_M}u,\Phi(f)e^{itH_M}u\bigr)
\tag{12}
\]

is graph-continuous and has at most polynomial growth for each fixed Schwartz test \(f\). The reason is the same as for radial time in the orbit-domain proof: translate the test and use its continuous action on the fixed orbit vector.

If \(\chi\in C_c^\infty(\mathbb R)\), the Fourier integral for \(\chi(H_M)u\) therefore converges in the graph norm of every specified finite list of fields. Define

\[
\mathcal C
=\operatorname{span}\{\chi(H_M)u:
\chi\in C_c^\infty(\mathbb R),\ u\in\mathcal D_{\rm orb}\}.
\tag{13}
\]

It is a dense common domain of bounded Minkowski energy. Finite Riemann approximations in (12) lie in \(\mathcal D_{\rm orb}\), so adjointness and the quadratic-form identity (8) extend to \(\mathcal C\). For every \(L>0\), the vectors in (13) with spectral support strictly below \(L\) are dense in \(P_{[0,L)}^{H_M}\mathcal H\).

Translation covariance also gives the usual energy-transfer support on this core. Use the Fourier convention

\[
\widetilde f(\omega,\boldsymbol X)
=\int e^{i\omega X^0}f(X^0,\boldsymbol X)\,dX^0.
\tag{14}
\]

If \(\operatorname{supp}\widetilde f\subset\{\omega\leq-\epsilon\}\), then \(\Phi(f)\) lowers the input translation energy by at least \(\epsilon\). This support statement can be proved by inserting smooth input and output spectral multipliers into (12): the two Fourier integrations leave only differences \(E_{\rm out}-E_{\rm in}\) in the support (14). Their Schwartz kernels and the graph-growth bound justify the integrations. In particular,

\[
\Phi(f)\mathcal C_{<L}
\subset P_{[0,L-\epsilon)}^{H_M}\mathcal H.
\tag{15}
\]

This does not claim that the image lies back in \(\mathcal C\).

## Frequency-gap operator estimate

Assume the Gaussian self-four-point hypothesis, and take a Schwartz test satisfying the support condition above, with \(\epsilon>0\). Set

\[
a=\Phi(f),\qquad a^+=\Phi(\overline f),
\qquad c_f=\|a^+\Omega\|^2.
\tag{16}
\]

Positive energy gives \(a\Omega=0\). Equation (8), evaluated also on the vacuum, gives on \(\mathcal C\)

\[
\|a^+u\|^2-\|au\|^2=c_f\|u\|^2,
\qquad c_f\geq0.
\tag{17}
\]

**Operator estimate.** Both closed fields are defined on every bounded translation-energy subspace, and

\[
\boxed{
\begin{aligned}
\|aP_{[0,E]}^{H_M}\|^2
&\leq \left\lfloor E/\epsilon\right\rfloor c_f,\\
\|a^+P_{[0,E]}^{H_M}\|^2
&\leq \bigl(\left\lfloor E/\epsilon\right\rfloor+1\bigr)c_f.
\end{aligned}
}
\tag{18}
\]

There is no multiplicity or state-count factor in (18).

To prove it, begin with \(u\in\mathcal C_{<\epsilon}\). Equation (15) gives \(au=0\), and (17) bounds \(a^+u\) by \(\sqrt{c_f}\|u\|\). Suppose the creation bound \(\|a^+v\|^2\leq(k-1)c_f\|v\|^2\) is known below energy \((k-1)\epsilon\). For \(u\in\mathcal C_{<k\epsilon}\), its image \(au\) lies below \((k-1)\epsilon\). Pair it with the dense core vectors \(v\) in that lower subspace. Adjointness gives

\[
|\langle v,au\rangle|
=|\langle a^+v,u\rangle|
\leq\sqrt{(k-1)c_f}\,\|v\|\|u\|.
\tag{19}
\]

Taking the supremum over the dense lower subspace proves the annihilation bound. Equation (17) then proves the creation bound \(kc_f\). Closedness extends each bound from the dense core to the entire subspace below \(k\epsilon\). Choosing \(k=\lfloor E/\epsilon\rfloor+1\) proves (18), including possible spectral atoms at the cutoff.

The argument never assumes that \(au\) is in the domain of a second field: (19) uses only adjointness against the already controlled lower-energy test vectors. As a corollary, a frequency-gapped test with \(c_f=0\) gives the zero closed field. Its vacuum two-point norm is therefore a complete norm control for that gapped smearing.

## A useful decay statement and the remaining limit

For fixed finite-energy radial probes \(u,v\in\mathcal D\), the one-field cylinder matrix coefficient is a finite sum of functions

\[
e^{it(h_u-h_v)}M_{uv}(\Omega),
\tag{20}
\]

with bounded smooth angular factors. Equation (5) consequently gives an ordinary smooth Minkowski coefficient satisfying

\[
|\langle u|\psi_M(X)|v\rangle|
\leq C_{u,v}q(X)^\delta
\leq C'_{u,v}(1+|X|)^{-\delta}.
\tag{21}
\]

In particular, these scalar coefficients vanish at Minkowski infinity. This is a fixed-probe statement; it is not an operator-norm bound on the point field.

The estimate (18) is the first bound here that controls all incoming vectors in an energy subspace without a multiplicity factor, but it concerns a frequency-gapped smearing and the Minkowski generator \(H_M\). Its constants deteriorate as \(\epsilon\downarrow0\). Passing to the unfiltered field requires a convergent low-frequency decomposition and identification of its limit with the original field, including any possible contribution supported at zero energy transfer. The decay (21) supplies a concrete constraint for that identification. A further step would relate the resulting smeared estimate to the radially damped point-field criterion used for higher-point positivity.
