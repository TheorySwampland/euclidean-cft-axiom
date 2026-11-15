# Gaussian multiplets with spin

Status: an extension of the Gaussian field bound and rigidity argument to bosonic tensor multiplets, obtained on 2026-11-15; not independently reviewed. The additional ingredients are a finite-component cylinder construction, the matrix vacuum spectral measure, and an explicit bound on the conformal frame boost at Minkowski infinity. The unrestricted CFT proposition remains unresolved.

## Statement

Let \(F=(F_a)_{a=1}^r\) be an adjoint-closed finite collection of bosonic primary components of one positive scaling dimension \(\delta\). It may contain a tensor representation and its conjugate-reflected partner. Assume its complete tensor four-point function is Gaussian:

\[
\begin{aligned}
\langle F_a(x_1)F_b(x_2)F_c(x_3)F_d(x_4)\rangle
={}&C_{ab}(x_1,x_2)C_{cd}(x_3,x_4)\\
&+C_{ac}(x_1,x_3)C_{bd}(x_2,x_4)\\
&+C_{ad}(x_1,x_4)C_{bc}(x_2,x_3),
\end{aligned}
\tag{1}
\]

for every component choice, where \(C\) is its prescribed positive two-point kernel. Gaussianity of one selected component projection alone is not the hypothesis.

Then every component satisfies a polynomial radial interval bound

\[
\|e^{-bD}F_a(e)P_{[L,L+1)}\|
\leq C_{a,b}(1+L)^M,
\qquad b>0,
\tag{2}
\]

and every doubly damped component and fixed descendant is bounded on the full one-field Hilbert space. All prescribed correlators built only from this multiplet are Wick sums of \(C\), at every insertion number. In addition, words with any number of its components and at most two arbitrary other insertions have mixed reflection positivity, including descendants and the requested compact smearing.

One may use any collection of multiplets satisfying (1) in the positivity assertion: [bounded-insertion positivity](bounded-insertion-positivity.md) only needs their individual bounds. Their cross-multiplet correlators are not assumed to be jointly Gaussian. The rigidity assertion here concerns the components within a multiplet satisfying the full joint hypothesis (1).

## Spin size and the unitarity margin

Let \(\kappa\) be the largest first highest-weight component among the finitely many \(SO(d)\) representations in \(F\). Equivalently, it is the largest eigenvalue in magnitude of a compact one-plane rotation generator, in the usual integer tensor convention. Analytic continuation of that rotation to a Lorentz boost gives

\[
\|\rho(\Lambda_\eta)\|\leq C_\rho e^{\kappa|\eta|}.
\tag{3}
\]

Every nontrivial bosonic unitary conformal primary satisfies

\[
\delta>\kappa.
\tag{4}
\]

For clarity, if the initial equal highest-weight plateau has length \(p\), the non-scalar bound is \(\delta\geq\kappa+d-p-1\). When the plateau exhausts the rank, this reads \(\delta\geq\kappa+r-1\) for \(d=2r\), including the two chiral signs, and \(\delta\geq\kappa+r\) for bosonic \(d=2r+1\). Each margin is positive in \(d\geq3\). These are the level-one bounds in [Dolan, Appendix C, equations (C.17)–(C.19)](https://arxiv.org/pdf/hep-th/0508031). A nontrivial scalar has \(\kappa=0\) and \(\delta\geq(d-2)/2>0\).

In particular, every non-scalar multiplet has \(\delta>1/2\). The only positive scalar endpoint not covered by the infrared summation below is \(d=3,\delta=1/2\); it is covered by the earlier harmonic theorem. A dimension-zero scalar has the already established finite central action and is not needed in the argument here.

## Finite-component cylinder construction

The scalar cylinder construction extends to this tensor setting before using (1). The details relevant to its domains are as follows.

First, sum the positive pair Gram matrices over a finite component frame. The crossed \(F^\dagger F\) identity-channel OPE has leading power \(t^{-2\delta}\) and a finite matrix of dimension-zero coefficients. Four-point spectator differentiation is already justified for spinning primary and descendant probes by the low-point normality theorem. The same positive Laplace estimate therefore gives, for each finite incoming cutoff \(H_0\),

\[
\sum_a\sum_{E_A\leq\Lambda}
|\langle A|F_{C,a}(0,\Omega)u\rangle|^2
\leq C_{H_0}(1+\Lambda)^{2\delta}\|u\|^2,
\qquad u\in P_{\leq H_0}\mathcal H.
\tag{5}
\]

Changes between the finitely many tensor frames are bounded with their derivatives on the compact sphere. Rotation covariance consequently makes this estimate uniform in \(\Omega\). Smearing in cylinder time gives a Hilbert-valued tempered distribution on each finite input space.

One may describe its tests as finite-component Schwartz sections on \(\mathbb R\times S^{d-1}\). There is no required global tangent frame on the sphere: realize the tensor representation in a finite tensor power of the ambient vector space and use the radial direction plus its tangent projector. The Euclidean-to-Lorentzian change in the radial direction is analytic in \(\Omega\); in the ambient vector realization it is represented by \(I+(i-1)\Omega\Omega^{\mathsf T}\), with the corresponding tensor powers and irreducible projections. Thus the bundle can be handled by finite ambient components with analytic projection matrices. The source's adjoint fixes the induced antilinear test involution once; no second tensor-reflection rule is applied.

The infinitesimal Ward operator on tests is the scalar first-order operator plus a finite-dimensional, analytic zeroth-order spin matrix. Under a fixed real conformal transformation of the cylinder, the conformal factor and spin matrix are bounded with all derivatives and are periodic in the lifted time variable. For small complex group parameters they remain analytic on a common neighborhood of the real compact cylinder. Projected finite Hermite functions in time times spherical polynomials therefore give a dense set of tests with analytic group orbits in the Schwartz topology.

These are exactly the properties used by [the orbit-domain proof](conformal-orbit-domain.md). Its coordinatewise completion argument, equality of the Ward Taylor coefficients, and smooth \(D\)-cutoff graph approximation apply to the finite vector of field components. They give globally covariant minimal closed smearings on a common conformal orbit domain. The proof uses the already positive one-field conformal modules; it does not invoke an all-point spinning Lorentzian continuation theorem.

The geometric proof that \(H_M=D+(P_0+K_0)/2\geq0\), and the bound \(\|H_Mu\|\leq C\|(1+D)u\|\) on the finite-energy core, concern the state representation and are independent of the inserted field's spin.

## Gaussian pair regularity and the commutator

Let \(\mathcal H_1(F)\) be the one-particle conformal module determined by the multiplet's two-point kernel. Hypothesis (1) identifies the positive pair kernel with the vacuum plus \(\operatorname{Sym}^2\mathcal H_1(F)\), including its component dependence. After subtracting \(C_{ab}(z,0)I\), the pair state has the same coefficients as

\[
\sqrt2\,\operatorname{Sym}\bigl(e^{z\cdot P}v_a\otimes v_b\bigr).
\tag{6}
\]

At energy \(2\delta+N\), these coefficients are homogeneous polynomials of degree \(N\) in \(z\). There are finitely many external component choices. The polynomial complexification and cross argument in [the scalar pair-regularity proof](gaussian-four-point-route.md) therefore applies componentwise with a common radius, including arbitrary fixed spectators. It proves that

\[
F_a(x+z)F_b(x)-C_{ab}(x+z,x)I
\tag{7}
\]

has the same all-point analytic remainder through coincidence as in that proof. This statement is about the prescribed hierarchy, not an assumed Fock representation of other fields.

The two orderings of (7) have equal local boundary values; only the vacuum contraction contributes to their difference. Thus the cylinder quadratic-form commutator is the matrix vacuum commutator times the identity on a common local pair neighborhood. The orbit-domain construction transports it. The geometric common-chart condition is unchanged by spin, so it covers all pairs in ordinary Minkowski space.

For a vector test \(f\), let \(\Phi(f)=\sum_a\Phi_a(f_a)\), and let \(f^\dagger\) denote its prescribed adjoint test. The positive-energy band induction from [the frequency theorem](minkowski-frequency-bound.md) consequently gives

\[
\|\Phi(f)P_{[0,E]}^{H_M}\|^2
\leq\lfloor E/\epsilon\rfloor
\|\Phi(f^\dagger)\Omega\|^2
\tag{8}
\]

when the smearing lowers energy by at least \(\epsilon\), together with the creation bound. It only uses the scalar norm identity for this single vector smearing, so a finite component space introduces no incoming-state multiplicity factor.

## The matrix measure and infrared sum

The covariant Minkowski two-point distribution is of positive type. Its Fourier transform is a positive matrix-valued tempered measure \(\mu\), supported in the forward cone by the positive translation representation. This is the matrix version of the spectral measure construction, or equivalently the positive-type distribution theorem applied to every finite component combination. In particular, \(\operatorname{tr}\mu\) is locally finite.

Dilation covariance gives

\[
\mu(tA)=t^{2\delta}\mu(A),\qquad t>0.
\tag{9}
\]

The forward-cone portion of a bounded energy interval is compact in momentum space. Hence pushing \(\operatorname{tr}\mu\) to \(\omega=p^0\) gives a locally finite homogeneous measure, necessarily

\[
d\overline\mu_{\rm tr}(\omega)
=c\,\omega^{2\delta-1}\,d\omega,
\qquad \omega>0.
\tag{10}
\]

There is no atom at zero: homogeneity of positive degree excludes it, and the forward cone has no other point of zero energy. This reasoning includes measures supported on null mass shells and does not require writing a possibly singular tensor projector in momentum space.

Define

\[
b(f)^2=\|\Phi(f)\Omega\|^2+
\|\Phi(f^\dagger)\Omega\|^2.
\tag{11}
\]

The symmetric matrix measure, and its trace, bound this quadratic form by a finite-dimensional Fourier norm. On a dyadic time-frequency band \(\epsilon\leq|p^0|\leq4\epsilon\), the low-frequency estimate is \(b(f_\epsilon)\leq C p_N(f)\epsilon^\delta\); the high-frequency estimate has the same additional Schwartz decay as before. The gapped graph estimate contributes \(1+\epsilon^{-1/2}\). Therefore the dyadic sum converges for \(\delta>1/2\), defining a map bounded from \(\operatorname{Dom}H_M\) to \(\mathcal H\).

This still requires identifying its zero-frequency part with the original field. That is the reason for the next estimate.

## Explicit frame decay at Minkowski infinity

Write \(X=(T,R\widehat x)\), and set

\[
u=T+R,\qquad v=T-R,\qquad
A=1+u^2,\qquad B=1+v^2.
\]

In the standard cylinder chart,

\[
t=\arctan u+\arctan v,
\qquad
\theta=\arctan u-\arctan v,
\qquad q=\frac2{\sqrt{AB}}.
\tag{12}
\]

In the radial time-space two-plane, differentiation gives \(\partial_Tt=1/A+1/B\), \(\partial_Rt=1/A-1/B\), with the two entries interchanged for \(\theta\). Their determinant is \(4/(AB)=q^2\). After removing the conformal factor, the orthonormal frame change is therefore a boost with

\[
e^{|\eta|}=\sqrt{\max(A/B,B/A)}.
\tag{13}
\]

The remaining changes are compact rotations and fixed Wick-rotation conventions. Combining (3), (12), and (13),

\[
\begin{aligned}
q^\delta\|\rho(\Lambda_\eta)\|
&\leq C\,\max(A,B)^{(\kappa-\delta)/2}
\min(A,B)^{-(\kappa+\delta)/2}\\
&\leq C'(1+|X|)^{-(\delta-\kappa)}.
\end{aligned}
\tag{14}
\]

Here \(\min(A,B)\geq1\) and \(\max(|u|,|v|)=|T|+R\). Formula (14) is uniform, including approach to null infinity, where the boost is largest.

Between two finite radial-energy probes, the cylinder one-field coefficient is a finite sum of bounded time phases and smooth bounded angular components. Equations (4) and (14) therefore imply

\[
|\langle w,\Phi_a(X)u\rangle|
\leq C_{u,w}(1+|X|)^{-(\delta-\kappa)}
\longrightarrow0.
\tag{15}
\]

The same matrix factors and all their derivatives grow at most polynomially in \(X\). Thus the scalar flat-extension argument also carries vector Schwartz tests to smooth cylinder tests flat at the chart boundary. The positive conformal powers and their derivatives cannot overcome Schwartz decay.

The zero-frequency identification from [the smeared theorem](gaussian-smeared-bound.md) now applies verbatim to vector tests. On one nonzero-frequency band, the field matrix coefficient is continuous in the vacuum matrix-measure seminorm. Riesz representation and the absolutely continuous marginal (10) imply decay under large time translation. The dyadic bounds make that decay summable. The actual finite-radial-probe coefficient also decays by (15). Their tempered difference is supported at zero time frequency, hence is a polynomial in the translation parameter; its decay makes it zero.

Consequently the original closed field satisfies

\[
\|\Phi(f)(1+H_M)^{-1}\|\leq C p_N(f).
\tag{16}
\]

Differentiating time covariance gives the invariant smooth-\(H_M\) domain and the component commutator as an operator identity there, exactly as for the scalar.

## Radial reproduction with a fixed spin offset

Compact-chart localization, followed by cylinder time translations and rotations, converts (16) to a finite vector-test seminorm bound

\[
\|T_f u\|\leq C s(f)\|(1+D)u\|.
\tag{17}
\]

For a component matrix coefficient between energies \(h,E\), rotation equivariance bounds its spherical harmonic degree by

\[
\ell\leq E+h+c_\rho,
\tag{18}
\]

where \(c_\rho\) is fixed by the chosen finite component frame. In the original radial Cartesian convention one may take the largest first weight of the field representation. If the analytic radial Wick frame is used, its fixed polynomial factors can instead be absorbed into a larger fixed \(c_\rho\). No state multiplicity enters this bound.

In the reproducing test of [the radial scalar proof](gaussian-radial-bound.md), replace the angular cutoff radius by

\[
R=\omega+2L+c_\rho+4.
\tag{19}
\]

For \(h\in[L,L+1)\) and \(\omega=E-h\), this is greater than the right side of (18). Choose the component test selecting the desired evaluation at \(e\), with the fixed finite frame conversion included if needed. The same exponential frequency factor gives the identity

\[
T_{f_{L,a}}P_{[L,L+1)}
=e^{-bD}F_a(e)e^{b(D-L)}P_{[L,L+1)}.
\tag{20}
\]

All vector-test seminorms grow only polynomially in \(L\). The proof uses a finite-dimensional spherical kernel and a fixed finite component conversion; both add only polynomial factors. Equation (17) therefore proves (2). Fixed angular and time derivatives give the corresponding descendant bounds.

## Higher products and scope

The bounded-insertion theorem now applies to these components, with the tensor adjoint and reflection factors already fixed by the source conventions. It proves the stated restricted mixed positivity and identifies the canonical annular products with the original hierarchy.

The rigidity proof then extends with vector tests. The central matrix commutator gives Wick Minkowski vacuum products, dyadic graph convergence removes the frequency cutoff, and the radial test estimate supplies a common cylinder smooth-energy product domain. Finite intermediate \(D\)-cutoffs give positive frequency support in all successive time differences. Equality of the two distributions in a small Minkowski chart determines their Fourier–Laplace transforms by the same uniqueness lemma. Bounded annular products identify those transforms with the prescribed Euclidean tensor correlators on a nested open set. Finite component frame conversions are analytic and invertible there, so analytic uniqueness gives the Wick tensor hierarchy everywhere.

The entire argument handles the spin changes explicitly. In particular it does not borrow the postponed spinning reconstruction theorem from the locked KQR paper. The new restriction on a potential negative test is that its uncontrolled insertions cannot all be replaced by components of multiplets satisfying (1). Three arbitrary non-Gaussian multiplets remain outside the theorem, just as three arbitrary non-Gaussian scalars did before it.
