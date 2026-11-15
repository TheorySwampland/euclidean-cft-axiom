# Poisson sphere model obstruction

Status: a candidate-family exclusion, obtained on 2026-11-15; not independently reviewed. The finite-intensity conformal Poisson sphere model has a nonzero \(|y|^3\) cusp in a neutral four-point character correlator at separated points. The obstruction persists in every \(d\geq3\) and in every adjoint-closed character sector containing a nontrivial character, including finite cyclic charge restrictions. The same argument excludes visible jumps in symmetric infinitely divisible ball noise; its Gaussian alternative forces a dimension-one vector primary and violates the input unitarity bound. These character correlators cannot be completed to the fixed weak-CFT class while retaining their values. This is not a counterexample to the proposition.

The model and its two-dimensional nonanalyticity were studied by Freivogel–Kleban, [*A Conformal Field Theory for Eternal Inflation*, Sections 2, 4, and 6](https://arxiv.org/html/0903.2048v1). The new points recorded here are an exact dimensional-restriction formula, a direct geometric derivation of the cubic cusp, and its nonvanishing for a character and its adjoint. These remove the possible repairs of increasing the dimension or retaining only finitely many charges.

## Model

Put a Poisson process on Euclidean balls \(B(c,R)\), with total intensity

\[
\gamma\,d\mu_d(c,R),\qquad
d\mu_d=\frac{d^dc\,dR}{R^{d+1}},\qquad \gamma>0.
\tag{1}
\]

Give each ball an independent sign \(\sigma=\pm1\) with equal probability. Formally, \(N(x)\) is the signed number of balls containing \(x\), and \(V_\beta(x)=e^{i\beta N(x)}\). With ultraviolet and infrared cutoffs, the Poisson characteristic-functional identity is

\[
\log\left\langle\prod_iV_{\beta_i}(x_i)\right\rangle
=\gamma\int\left[
\cos\left(\sum_i\beta_i1_{x_i\in B}\right)-1
\right]d\mu_d(B).
\tag{2}
\]

Local multiplicative normalization removes the ultraviolet factors. The neutral condition \(\sum_i\beta_i\in2\pi\mathbb Z\) removes the infrared contribution of balls covering every insertion. The resulting candidate correlators are conformally covariant. Their reality involution is \(V_\beta^\dagger=V_{-\beta}\).

The full continuously charged family already has an unsuitable bounded continuum of scaling dimensions. Restricting to finitely many charges can avoid that immediate objection, and increasing \(\gamma\) can raise its nonzero scalar dimensions. The obstruction below is independent of both issues.

## Restriction to a plane

Fix a two-dimensional affine plane. Decompose a ball center as \(c=(u,v)\), with \(u\in\mathbb R^2\) and \(v\in\mathbb R^{d-2}\). A ball meeting the plane cuts out a disk centered at \(u\), of radius

\[
r=\sqrt{R^2-|v|^2}.
\]

For fixed \(v\), \(R=\sqrt{r^2+|v|^2}\) and \(dR=(r/R)\,dr\). Consequently its image intensity is

\[
\begin{aligned}
d^2u\,r\,dr
\int_{\mathbb R^{d-2}}
\frac{d^{d-2}v}{(r^2+|v|^2)^{(d+2)/2}}
&=\kappa_d\frac{d^2u\,dr}{r^3},\\
\kappa_d&=\frac{\pi^{(d-2)/2}}{\Gamma((d+2)/2)}>0.
\end{aligned}
\tag{3}
\]

Thus the restrictions of the signed balls form exactly the two-dimensional signed-disk Poisson process with intensity \(\gamma_{\rm eff}=\gamma\kappa_d\). Balls not meeting the plane contribute nothing to any character on it.

For the finite geometric difference used below there is no cutoff issue: its measure is finite, so (3) applies directly by Tonelli's theorem. For renormalized neutral correlators, induced disk cutoffs give the same nonlocal finite part; changes of local normalization do not remove a cusp in the separated cross-ratio dependence.

## Direct cubic cusp calculation

In the plane put two points at \(0\) and \(1\), and a third at \(z=x+iy\), with fixed \(0<x<1\). Let \(J_{01z}\) be the inclusive measure of disks covering all three points. It is logarithmically divergent at large radius, but

\[
\mathcal D_x(y)=J_{01}-J_{01z}
\tag{4}
\]

is the finite measure of disks containing \(0,1\) but not \(z\). At \(y=0\), convexity makes \(\mathcal D_x(0)=0\). Reflection gives \(\mathcal D_x(-y)=\mathcal D_x(y)\).

Here is a direct integral for \(y>0\). Write the disk center as \((u,v)\), and introduce its clearances at the two endpoints,

\[
a=R^2-u^2-v^2,\qquad
b=R^2-(u-1)^2-v^2.
\]

Containing both endpoints is equivalent to \(a,b\geq0\). Moreover,

\[
u=\frac{b-a+1}{2},\qquad
R^2=K(a,b)+v^2,\qquad
K(a,b)=a+\frac{(b-a+1)^2}{4}.
\tag{5}
\]

The clearance at \(z\) is

\[
R^2-|z-(u+iv)|^2
=L_x(a,b)+2vy-y^2,
\qquad
L_x(a,b)=(1-x)a+xb+x(1-x).
\tag{6}
\]

The change of variables gives
\(du\,dv\,dR/R^3=da\,db\,dv/[4(K+v^2)^2]\).
Excluding \(z\), and setting \(w=-v\), therefore yields

\[
\mathcal D_x(y)
=\frac14\int_0^\infty\!da\int_0^\infty\!db
\int_{(L_x-y^2)/(2y)}^\infty
\frac{dw}{(K+w^2)^2}.
\tag{7}
\]

For small positive \(y\), the lower integration limit is positive. Rescale \(w=L_xs/(2y)\). Then

\[
\frac{\mathcal D_x(y)}{y^3}
=2\int_0^\infty\!da\int_0^\infty\!db\,L_x^{-3}
\int_{1-y^2/L_x}^\infty
\frac{ds}{\left(s^2+4y^2K/L_x^2\right)^2}.
\tag{8}
\]

Since \(L_x\geq x(1-x)>0\), the lower limit is bounded away from zero uniformly in \(a,b\) for small \(y\). The inner integral is uniformly bounded, and

\[
\int_0^\infty\!da\int_0^\infty\!db\,L_x^{-3}
=\frac1{2x^2(1-x)^2}<\infty.
\tag{9}
\]

Dominated convergence, using \(\int_1^\infty s^{-4}ds=1/3\), gives

\[
\boxed{
\mathcal D_x(y)
=\frac{|y|^3}{3x^2(1-x)^2}+O(|y|^5).
}
\tag{10}
\]

The stated remainder can also be controlled directly: \(K/L_x^2\) is uniformly bounded on the quadrant, because \(K\leq C(1+a+b)^2\) and \(L_x\geq c_x(1+a+b)\). The last integral in (8), including its lower endpoint, therefore has a uniformly convergent expansion in \(y^2\) near zero, dominated by a constant times \(L_x^{-3}\). In fact \(\mathcal D_x(y)=|y|^3F_x(y^2)\) there, with \(F_x\) analytic and \(F_x(0)\) given by (10).

Thus the finite part of \(J_{01z}\) has a genuine cubic cusp. This derivation does not assume a conformal-block expansion or use the closed dilogarithm formula for the overlap integral.

## The cusp survives charge restriction

Expand the cosine in (2) into products of point-membership indicators. The coefficient of a triple inclusive overlap is

\[
c_{123}
=\cos(\beta_1+\beta_2+\beta_3)
-\sum_{i<j\leq3}\cos(\beta_i+\beta_j)
+\sum_{i=1}^{3}\cos\beta_i-1.
\tag{11}
\]

Consider the neutral four-point function with charges \((\beta,-\beta,\beta,-\beta)\), at \((z,0,1,\infty)\). After the fourth insertion is sent to infinity with its conformal normalization, the shape-dependent non-pairwise term in its logarithm is \(\gamma_{\rm eff}c_{123}J_{01z}\). The remaining terms are analytic functions of the nonzero pair distances near \(0<x<1,y=0\). This is also the inclusive-overlap reduction in [Freivogel–Kleban, equation (4.15)](https://arxiv.org/html/0903.2048v1#S4).

For these charges the coefficient simplifies to

\[
c_{123}=4\cos\beta-\cos(2\beta)-3
=-2(1-\cos\beta)^2.
\tag{12}
\]

It is nonzero for every nontrivial character \(\beta\notin2\pi\mathbb Z\). Combining (3), (10), and (12), the four-point function has the form

\[
\begin{aligned}
G_4(x,y)
&=A(x,y)\exp\left[
\frac{2\gamma\kappa_d(1-\cos\beta)^2}
{3x^2(1-x)^2}|y|^3+O(|y|^5)
\right],
\end{aligned}
\tag{13}
\]

where \(A\) is a nonzero real-analytic prefactor near the chosen configuration. Its one-sided third derivatives differ by

\[
\partial_y^3G_4(x,0^+)-\partial_y^3G_4(x,0^-)
=\frac{8\gamma\kappa_d(1-\cos\beta)^2}
{x^2(1-x)^2}G_4(x,0)\ne0.
\tag{14}
\]

All insertions remain separated. Infinity is an allowed conformal chart in the source axioms; alternatively a fixed conformal transformation moves all four points to finite separated positions and multiplies the correlator by smooth nonzero analytic factors. Restriction of a real-analytic \(d\)-dimensional correlator to this planar coordinate family would be real analytic. Equations (13)–(14) contradict that required property.

In particular, the \(\mathbb Z_2\) choice \(\beta=\pi\) already fails: \(c_{123}=-8\). More generally, every adjoint-closed character sector containing \(V_\beta\) also contains \(V_{-\beta}\), so it contains this four-point test. Increasing intensity, discarding all other charges, or adding further local operators cannot repair the fixed nonanalytic correlator. The claim is about these character sectors; it does not classify every possible modified observable or interacting sphere process.

## Symmetric infinitely divisible extension

The cusp is not limited to unit Poisson jumps. Consider an independently scattered symmetric infinitely divisible random measure on ball space with control measure \(\mu_d\) and characteristic exponent

\[
\Psi(t)=-\frac{\sigma^2}{2}t^2
+\int_{\mathbb R\setminus\{0\}}(\cos(tj)-1)\,\Lambda(dj),
\tag{15}
\]

where \(\Lambda\) is a symmetric Lévy measure satisfying \(\int\min(1,j^2)\Lambda(dj)<\infty\). Replace the integrand in (2) by \(\Psi(\sum_i\beta_i1_{x_i\in B})\), with any overall intensity absorbed into \(\Psi\). This states the model explicitly; convergence and renormalization are understood wherever its candidate neutral character correlators are defined.

For the same charge tuple, the triple-overlap coefficient becomes

\[
\begin{aligned}
4\Psi(\beta)-\Psi(2\beta)
&=-2\int(1-\cos(\beta j))^2\,\Lambda(dj)\leq0.
\end{aligned}
\tag{16}
\]

The Gaussian term cancels exactly. The integral in (16) is finite: near zero the integrand is \(O(j^4)\), and away from zero the Lévy measure has finite mass. If the chosen character sees any jumps, the integral is strictly positive, and the geometric cusp (10) survives. Infinite jump activity therefore does not cure the separated-point nonanalyticity.

If (16) vanishes, then \(e^{i\beta j}=1\) for \(\Lambda\)-almost every jump. The jump part is consequently invisible to every integer multiple of that character. The correlators generated by \(V_\beta,V_{-\beta}\) then reduce to their Gaussian component. With \(\sigma=0\) this character is trivial. The nontrivial Gaussian case fails for a different reason.

## Gaussian vertex obstruction

The neutral Gaussian character correlators have the form

\[
\left\langle\prod_i V_{q_i}(x_i)\right\rangle
=\prod_{i<j}|x_i-x_j|^{\lambda q_iq_j},
\qquad \sum_iq_i=0,\qquad \lambda>0.
\tag{17}
\]

Rescale one nontrivial character's charge to one. Write \(V_\pm\) for that character and its adjoint, and let their common dimension be \(\delta>0\), so that the exponent in (17) is \(2\delta\sum_{i<j}q_iq_j\log|x_i-x_j|\) for \(q_i=\pm1\).

At three separated points \(x,y,z\), form the normalized dipole

\[
\mathcal D_\epsilon(x,n)
=\epsilon^{2\delta}V_+(x+\epsilon n)V_-(x),
\qquad |n|=1.
\tag{18}
\]

Its four-point function with \(V_+(y)V_-(z)\) follows directly from (17):

\[
\begin{aligned}
\langle\mathcal D_\epsilon(x,n)V_+(y)V_-(z)\rangle
=\langle V_+(y)V_-(z)\rangle\Bigg[
1+2\delta\epsilon\,n\cdot
\left(\frac{x-y}{|x-y|^2}-\frac{x-z}{|x-z|^2}\right)
+O(\epsilon^2)\Bigg].
\end{aligned}
\tag{19}
\]

The coefficient at order \(\epsilon\) is a nonzero vector harmonic for generic separated \(x,y,z\). In an admissible completion, the literal single-pair OPE of the two sources in (18) is an absolutely convergent generalized-power series in \(\epsilon\), with exponents \(E=\Delta_k+n\). Uniqueness of that locally finite expansion forces a nonzero exact-energy-one coefficient matching (19).

There are only finitely many fields at this energy. The scalar-scalar source and its degree-one angular dependence require a vector output. A level-one descendant of a dimension-zero field is null, and higher descendant levels would require negative primary dimension. A scalar primary at dimension one has a degree-zero source coefficient and cannot produce this vector harmonic. Hence the required term contains a vector primary of dimension one.

For \(d\geq3\), positivity of its conformal descendant module requires \(\Delta\geq d-1\). The forced dimension \(1\) violates that bound. Equivalently, the divergence descendant of such a positively normalized vector has norm proportional to \(\Delta-d+1=2-d<0\).

Thus even if the original vertex dimension \(\delta\) is chosen above the scalar unitarity bound, its ordinary common OPE closure cannot satisfy the positive local-module axiom. This argument needs only \(V_+\), its adjoint, their four-point function, and the required single-pair OPE. It does not assume that a dimension-zero logarithmic field has been included as a local operator.

Together, (16) and (19) exclude every nontrivial character sector of this symmetric independently scattered ball construction: either a visible jump gives the separated-point cusp, or the visible Gaussian component forces the forbidden vector. This is not a classification of arbitrary conformal random fields.

## Covariant scalar profile

There is also an obstruction to the direct repair that replaces a sharp ball contribution by a nonnegative scalar conformal profile and sums those profiles linearly. A ball-point pair has only its inside/outside orbit type under the conformal group. In embedding coordinates, a sphere is represented by a unit spacelike vector \(S\), a boundary point by a null ray \(X\), and a scalar profile of weight \(\delta\) is therefore proportional, on either orbit, to \(|S\cdot X|^{-\delta}\). In an ordinary sphere chart this is

\[
K_\delta(B(c,R),x)
=C_{\pm}\left(\frac{2R}{\bigl||x-c|^2-R^2\bigr|}\right)^\delta,
\tag{20}
\]

with constants on the two sides. This local statement follows by dividing by the displayed covariant weight: the quotient is invariant, and the stabilizer of a sphere is transitive on each side. A nonzero positive-weight profile cannot be made smooth at the sphere while preserving this scalar covariance and introducing no additional data.

Suppose the profile coefficients are nonnegative and not both zero, and drive a linear sum of these profiles by nontrivial independent Poisson or symmetric Lévy jumps. If all jump moments exist, its even connected \(n\)-point coefficient is a positive multiple of

\[
\int \prod_{i=1}^nK_\delta(B,x_i)\,d\mu_d(B).
\tag{21}
\]

Choose \(n\) distinct points on one finite sphere \(B_0\), so every factor is singular at the same sphere parameter. Ball parameter space has dimension \(d+1\), and its measure has a smooth positive density near \(B_0\). On a small open cone obtained by increasing the radius, all points move to the same inside side; decreasing it gives the outside cone. Choose a side with nonzero coefficient. On that cone each denominator in (20) is bounded above and below by a positive constant times the distance \(\rho\) to \(B_0\). The local contribution to (21) is therefore bounded below by

\[
c\int_0^\epsilon\rho^{d-n\delta}\,d\rho,
\tag{22}
\]

which diverges when \(n\delta\geq d+1\). For any \(\delta>0\), an even \(n\) with this property exists. Nonzero jumps have a strictly positive even cumulant at that order; a missing required jump moment is already an obstruction to defining all correlators.

This is a divergence at a separated cospherical configuration and at finite sphere radius, not a coincident-insertion or ultraviolet/infrared endpoint divergence. If the two-point normalization is already finite and nonzero, a local multiplicative field normalization cannot remove it. Thus this nonnegative-profile shot-noise repair does not supply the required all-point regularity either. Sign-changing or complex profiles require additional analysis; the positive-divergence conclusion here is not asserted for an independently prescribed cancellation or distributional renormalization.

## Scope

The failure occurs at the input's separated-point regularity axiom, before one needs to decide higher-point reflection positivity. The continuously charged model also has spectral and low-dimension problems, but the finite-charge exclusion above does not rely on them.

This closes the independent signed-sphere character candidate, its stated symmetric infinitely divisible extension, and the direct nonnegative scalar-profile shot-noise repair. Correlating the events or introducing further geometric data changes the construction and requires a new covariance, OPE, spectrum, and positivity analysis. No such modification is asserted to satisfy the weak axioms.
