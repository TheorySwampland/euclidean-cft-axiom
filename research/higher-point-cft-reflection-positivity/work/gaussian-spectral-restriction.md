# Mixed-field restrictions from Gaussian spectral support

Status: restrictions on mixed three-point and OPE data under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. A scalar with Gaussian self-four-point data has the generalized-free radial energy selection rule in every angular harmonic. Its OPE with any primary reaches at most two dimension classes modulo integers. A conserved vector with Gaussian tensor four-point data has zero internal charge on every local field. These statements do not assume a factorization of the full local algebra, and the general reflection-positivity proposition remains unresolved.

## Spectral support on every finite input

The [Gaussian smeared theorem](gaussian-smeared-bound.md) proves more than a bound by an ordinary test seminorm. Its construction gives

\[
\|\Phi(f)u\|\leq C\mathcal Q(f)\|(1+H_M)u\|,
\qquad
\mathcal Q(f)=\sum_k(1+2^{-k/2})b(f_k),
\tag{1}
\]

where \(b\) is the vacuum two-point seminorm and its adjoint version. The same fact holds for vector tests in [the spinning extension](spinning-gaussian-extension.md).

Let \(\mathcal V=\overline V_+\cup\overline V_-\) be the union of the forward and backward momentum cones. If \(\widehat f\) is supported away from \(\mathcal V\), every vacuum band norm in (1) vanishes. Thus \(\Phi(f)=0\) on \(\operatorname{Dom}H_M\). In particular, for arbitrary finite radial-energy states \(u,v\), the actual Minkowski coefficient

\[
F_{u,v}(X)=\langle u,\Phi(X)v\rangle
\]

has Fourier support in \(\mathcal V\). This is a restriction on transitions between arbitrary states, not merely on vacuum-to-state transitions. It uses the Gaussian commutator and the proved zero-frequency identification through (1).

We will use an elementary consequence. Suppose such a smooth coefficient has a time integral

\[
I(\boldsymbol x)=\int_{\mathbb R}F(T,\boldsymbol x)\,dT
\tag{2}
\]

which is continuous, tends to zero at spatial infinity, and is absolutely integrable in \(T\) after pairing with every spatial Schwartz test. Then

\[
I=0.
\tag{3}
\]

Indeed, pair \(F\) with a spatial test whose Fourier support is a compact set separated from zero. The resulting integrable time function has a continuous Fourier transform. The cone support makes that transform zero for sufficiently small time frequency, so its value at zero is zero. It follows that the spatial Fourier transform of \(I\) is supported at the origin. A tempered distribution with that support is a finite sum of delta derivatives, so \(I\) is a polynomial in space. Its decay forces it to vanish.

## Scalar-to-scalar transition

Let \(\psi\) be a real scalar of dimension \(\delta>1/2\) with exactly generalized-free self-four-point function. Let \(u\) and \(v\) be homogeneous rotation-scalar states, of radial energies \(E\) and \(h\). They may be scalar primaries or rotation-scalar descendants. Put

\[
\alpha=E-h,
\qquad c=\langle u|\psi(e)|v\rangle.
\]

Rotation covariance makes the angular coefficient constant. In the cylinder chart its Lorentzian coefficient is therefore \(c e^{i\alpha t}\). Write

\[
u_+=T+R,\qquad u_-=T-R,
\qquad A=1+u_+^2,\qquad B=1+u_-^2,
\qquad R=|\boldsymbol x|.
\]

With \(q=2/\sqrt{AB}\) and \(t=\arctan u_++\arctan u_-\), the original Minkowski coefficient is

\[
F_{u,v}(T,\boldsymbol x)=c\,q^\delta e^{i\alpha t}.
\tag{4}
\]

Set

\[
a=\frac{\delta+\alpha}{2},\qquad
b=\frac{\delta-\alpha}{2},\qquad
P=(1-iT)^2+R^2.
\]

Using the continuous logarithms inherited from \(1-i u_\pm\), equation (4) becomes

\[
F_{u,v}=c\,2^\delta P^{-a}\overline P^{-b}.
\tag{5}
\]

This branch convention matters when the powers are not integers.

The absolute time integral of the profile in (4) is bounded by

\[
2^\delta\int_{\mathbb R}(AB)^{-\delta/2}\,dT.
\tag{6}
\]

It is finite for \(\delta>1/2\). Splitting the time line into neighborhoods of \(T=R\), \(T=-R\), and their complement gives, for large \(R\), the bounds

\[
\begin{cases}
C R^{1-2\delta},&1/2<\delta<1,\\
C R^{-1}\log(2+R),&\delta=1,\\
C(R^{-\delta}+R^{1-2\delta}),&\delta>1.
\end{cases}
\tag{7}
\]

For example, near \(T=R+s\), \(|s|\leq R/2\), one factor is at least a constant times \(R^2\), while the other is \(1+s^2\). The two other regions give the remaining power in (7). These estimates also show that (6) is globally bounded in \(R\), so absolute time integrability persists after any spatial Schwartz pairing.

If \(c\ne0\), the spectral consequence (3) requires the profile integral

\[
I_{\delta,\alpha}(R)
=2^\delta\int_{\mathbb R}P^{-a}\overline P^{-b}\,dT
\tag{8}
\]

to vanish identically. We next determine when that is possible.

## Exact coefficient of the time integral

The integral (8) is analytic in \(R^2\) for \(|R|<1\). The binomial expansions converge uniformly under an integrable majorant, because \(|(1\pm iT)^2|=1+T^2\). The coefficient of \(R^{2m}\) is

\[
2^\delta(-1)^m\sum_{j+k=m}
\frac{(a)_j(b)_k}{j!k!}
J(2a+2j,2b+2k),
\tag{9}
\]

where

\[
J(A_0,B_0)
=\int_{\mathbb R}(1-iT)^{-A_0}(1+iT)^{-B_0}\,dT
=\frac{2\pi\Gamma(A_0+B_0-1)}
{2^{A_0+B_0-1}\Gamma(A_0)\Gamma(B_0)}.
\tag{10}
\]

The identity follows first from the two Laplace representations: the time integral identifies their positive Laplace parameters, leaving a gamma integral. Analytic continuation gives the stated formula along \(A_0+B_0=2\delta+2m>1\). Both sides are entire in the difference of the two exponents; the original time integral is dominated uniformly on its compact sets.

Duplication of the gamma factors and the finite Vandermonde identity give

\[
\sum_{j+k=m}
\frac1{j!k!\Gamma(a+1/2+j)\Gamma(b+1/2+k)}
=\frac{(\delta+m)_m}
{m!\Gamma(a+1/2+m)\Gamma(b+1/2+m)}.
\tag{11}
\]

For example, after factoring \(m!\Gamma(a+1/2)\Gamma(b+1/2+m)\), the remaining sum is the terminating Vandermonde sum with parameters \(-m\), \(1-(b+1/2)-m\), and \(a+1/2\). Thus (9) is exactly

\[
\boxed{
[R^{2m}]I_{\delta,\alpha}(R)
=\frac{(-1)^m K_{\delta,m}}
{\Gamma(a)\Gamma(b)
\Gamma(a+1/2+m)\Gamma(b+1/2+m)},
}
\tag{12}
\]

with

\[
K_{\delta,m}
=\pi^2 2^{4-3\delta-4m}
\frac{\Gamma(2\delta+2m-1)(\delta+m)_m}{m!}>0.
\tag{13}
\]

If neither \(a\) nor \(b\) is a nonpositive integer, choose \(m\) large enough that \(a+1/2+m\) and \(b+1/2+m\) are positive. The corresponding coefficient in (12) is nonzero. Hence (8) can vanish identically only if

\[
a\in\mathbb Z_{\leq0}\quad\text{or}\quad
b\in\mathbb Z_{\leq0}.
\]

Combining this with (3) proves the selection rule

\[
\boxed{
\langle u|\psi(e)|v\rangle\ne0
\quad\Longrightarrow\quad
E-h\in\{\pm(\delta+2n):n\geq0\}.
}
\tag{14}
\]

This is a necessary condition, not a claim that every permitted coefficient is present. At a permitted positive difference, \(b=-n\), the profile (5) is a polynomial times \(P^{-\delta-n}\); its Fourier support indeed lies in one cone. The negative differences give the opposite cone. This explains the discrete alternatives without assuming a Fock factorization of the full theory.

For scalar primaries \(A,B\), equation (14) constrains their actual mixed three-point constant \(C_{A^\dagger\psi B}\). In particular, the entire matrix of such constants between equal-dimension scalar primaries vanishes. At the free-scalar unitarity bound, the additional harmonic null equation reduces the allowed scalar-to-scalar differences to \(\pm\delta\), as already follows from the oscillator description. That also covers the three-dimensional \(\delta=1/2\) endpoint excluded from the time-integral argument.

## Every angular harmonic

The same calculation determines all angular transitions, including spinning incoming and outgoing states. For homogeneous finite-energy probes, write

\[
M_{u,v}(\Omega)=\langle u|\psi(\Omega)|v\rangle
=\sum_\ell M_{u,v;\ell}(\Omega),
\]

where the sum is finite by the rotation bound. Fix a nonzero degree-\(\ell\) component. Rotating both probes rotates the argument \(\Omega\), leaves their energies fixed, and gives other actual finite-state matrix coefficients with the same cone support. The finite-dimensional rotation orbit spans the irreducible harmonic space \(\mathcal Y_\ell\). Thus a finite linear combination of rotated coefficients isolates any chosen degree-\(\ell\) harmonic.

Because \(d\geq3\), choose a nonzero complex null vector \(\zeta\) lying entirely in the \((d-1)\)-dimensional Minkowski spatial plane. The harmonic \((\zeta\cdot\Omega)^\ell\) then becomes \(q^\ell(\zeta\cdot\boldsymbol x)^\ell\) in the chart, since \(\Omega_{\rm spatial}=q\boldsymbol x\). The isolated coefficient consequently has the profile

\[
(\zeta\cdot\boldsymbol x)^\ell
q^{\delta+\ell}e^{i\alpha t},
\qquad \alpha=E-h,
\tag{14a}
\]

up to a nonzero constant. Its time integral is the same spatial polynomial times \(I_{\delta+\ell,\alpha}(R)\). Estimate (7) shows that this product still tends to zero at infinity: for \(\ell\geq1\), its bound is \(C(R^{-\delta}+R^{1-2\delta-\ell})\). It is absolutely time integrable after every Schwartz pairing. The cone-support argument therefore makes it zero, and the nonzero spatial polynomial implies \(I_{\delta+\ell,\alpha}=0\).

Apply (12) with \(\delta\) replaced by \(\delta+\ell\). The result is

\[
\boxed{
M_{u,v;\ell}\ne0
\quad\Longrightarrow\quad
E-h\in\{\pm(\delta+\ell+2n):n\geq0\}.
}
\tag{14b}
\]

All probe spins and multiplicities are allowed. At the harmonic unitarity bound only \(n=0\) survives, by the already established null equation. In particular, every transition of this field raises or lowers radial energy by at least \(\delta\); there is no zero radial-energy transfer on any finite input space.

Take the incoming field to be a primary \(A\) and the outgoing probe to be any primary \(B\) appearing in \(\psi\times A\). A nonzero primary OPE constant gives a nonzero angular matrix coefficient. Equation (14b) therefore implies

\[
\boxed{
\Delta_B\in(\Delta_A+\delta+\mathbb Z)
\cup(\Delta_A-\delta+\mathbb Z).
}
\tag{14c}
\]

All its descendant energies have the same two possible fractional parts. The exact-energy spectrum accessible to each pair \(\psi\times A\) is thus uniformly separated. This is now a consequence of Gaussian self-four-point data, not a new spectral assumption. The [separated-spectrum spectator theorem](separated-spectrum-cft.md) consequently applies to every such pair, and the repeatable pair-replacement argument gives another proof of its restricted all-length positivity family.

## A Gaussian conserved current has no local charge

Now let \(J_\mu\) be a conserved vector primary of dimension \(d-1\), in an adjoint-closed multiplet whose full tensor four-point kernel is Gaussian. Its sphere-flux action on local fields is finite by [the charge theorem](current-charge.md). Choose the conventional factor of \(i\) making its internal charge \(Q\) Hermitian; the argument is unchanged by that fixed normalization.

The rank-zero conformal Killing tensor is constant, so this charge commutes with the geometric conformal action. It preserves each finite primary multiplicity space and commutes with its rotations. Its restriction there is Hermitian, by the radial charge-adjoint theorem. Choose a primary multiplet \(A_i\), \(i=1,\ldots,s\), on which \(Q\) has eigenvalue \(q_A\), and average its diagonal current coefficient over an orthonormal component basis.

The averaged cylinder coefficient is invariant under \(SO(d)\) and has zero radial time frequency. Its tangent vector component is zero, and its time component is a constant \(c_A\). Integrating that time component over the sphere identifies \(c_A\) with a fixed nonzero normalization times \(q_A\), by the finite flux identity. After the conformal frame change, its Minkowski time component is

\[
\frac1s\sum_i
\langle A_i|J_M^0(T,\boldsymbol x)|A_i\rangle
=c_A q^{d-1}\cosh\eta
=c_A 2^{d-2}\frac{A+B}{(AB)^{d/2}}.
\tag{15}
\]

Here \(A,B,q,\eta\) are the chart quantities above and in the spinning extension. All terms are actual finite-state coefficients, so their average has the cone support established in (1).

The profile multiplying \(c_A\) in (15) is strictly positive. Its time integral is finite and continuous, and tends to zero at spatial infinity. In fact the same split into neighborhoods of \(T=\pm R\) gives

\[
\int_{\mathbb R}
\frac{A+B}{(AB)^{d/2}}\,dT
\leq C(1+R)^{2-d},
\qquad d\geq3.
\tag{16}
\]

Near either peak the numerator is \(O(R^2)\), the large denominator factor is of order \(R^d\), and the remaining integral of \((1+s^2)^{-d/2}\) is bounded. Away from the peaks the decay is stronger. Thus the time-integral consequence (3) forces \(c_A=0\), hence \(q_A=0\).

Every primary multiplicity space is finite, so diagonalization exhausts its charge action. Commutation with translations then extends the conclusion to descendants. Therefore

\[
\boxed{Q A=0\quad\text{for every local primary or descendant }A.}
\tag{17}
\]

This does not set the current field itself to zero. A generalized-free conserved vector can exist while all its local sphere charges vanish. The argument uses \(d\geq3\) in the spatial decay (16), and makes no assertion about two-dimensional current algebras.

## Remaining mode question

Equation (14b) gives the full generalized-free radial creation/annihilation spectrum on arbitrary incoming modules. A remaining step is to extract the global cylinder mode commutator from the known common-chart commutator and this two-class time spectrum. It would then permit the finite-energy oscillator decomposition used at the harmonic endpoint. That global commutator, the Fock-factor decomposition on arbitrary incoming primary modules, and an all-point residual-algebra factorization have not been proved in this note.

The established restrictions already involve arbitrary external field labels. They show that the successful Gaussian field bound constrains mixed OPE data more sharply than a polynomial estimate alone, but do not control the general non-Gaussian triple needed for the original six-point milestone.
