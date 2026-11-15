# Conformal covariance on an orbit domain

Status: an individual-field domain result under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. The cylinder distribution of a real scalar primary has a globally covariant closed realization. Every conformal transform of a finite-energy vector belongs to its minimal closed domain, with graph convergence of smooth finite-energy cutoffs. This permits transport of the local Gaussian quadratic-form commutator to conformal images of its known neighborhood. It does not give a common domain invariant under field products, establish every winding sector of the cylinder commutator, or settle higher-point positivity.

The subsequent [finite-component extension](spinning-gaussian-extension.md) verifies this construction for bosonic tensor multiplets: the spin Ward term is a finite analytic matrix, and ambient tensor components supply analytic cylinder test sections. Its general closed-field statement precedes the additional Gaussian four-point assumption used later in that note.

## Field and completion

Let \(\mathcal H\) be the positive one-field Hilbert space and \(\mathcal D\) its algebraic finite-energy domain. Write

\[
\widehat{\mathcal D}=\prod_E\mathcal H_E,
\qquad
\mathcal D\subset\mathcal H\subset\widehat{\mathcal D},
\tag{1}
\]

with the product topology. Energy spaces are finite dimensional, but energies need not be integral or uniformly separated.

Let \(\psi\) be a real scalar primary of dimension \(\delta>0\), and use the test space

\[
\mathscr T=\mathcal S\bigl(\mathbb R_t;C^\infty(S^{d-1})\bigr).
\tag{2}
\]

The [cylinder-boundary construction](cylinder-boundary.md) defines continuous maps

\[
T_f^0:\mathcal D\longrightarrow\mathcal H,
\qquad f\in\mathscr T,
\tag{3}
\]

with

\[
\langle T_f^0u,v\rangle=\langle u,T_{\overline f}^0v\rangle.
\tag{4}
\]

Thus \(T_f^0\) is closable. Distinguish its minimal closure \(T_f=\overline{T_f^0}\) from the maximal adjoint extension

\[
T_f^{\max}=(T_{\overline f}^0)^*.
\tag{5}
\]

The corresponding coordinatewise extension, defined on all of \(\mathcal H\), is

\[
\langle a,\Phi_f\xi\rangle
=\langle T_{\overline f}^0a,\xi\rangle,
\qquad a\in\mathcal D,
\tag{6}
\]

and takes values in \(\widehat{\mathcal D}\). It is jointly continuous in \((f,\xi)\in\mathscr T\times\mathcal H\), coordinate by coordinate. Its value is in \(\mathcal H\) precisely when \(\xi\) belongs to the domain in (5).

## Group and test action

The positive conformal modules integrate to a unitary representation \(U\) of the universal cover \(G\) of the connected Lorentzian conformal group. One may see the needed analytic-vector property directly. For every real infinitesimal generator \(X\), its skew-adjoint representation \(\pi(X)\) has energy bandwidth at most one and satisfies

\[
\|\pi(X)P_{\leq E}\|\leq C_X(E+c_X).
\tag{7}
\]

The uniform translation and rotation estimates used in [the real-transfer note](real-transfer-quantity.md) give (7). Therefore, for \(u\in\mathcal E_H\),

\[
\|\pi(X)^n u\|\leq C_X^n(H+c_X)_n\|u\|.
\tag{8}
\]

Every finite-energy vector is analytic for these generators, with an analytic radius independent of its energy cutoff even though its norm bound depends on that cutoff. The same estimate holds for mixed products of generators from a fixed bounded set, so these vectors are analytic for the Lie group, not just for one generator at a time. Their finite-energy restrictions are essentially skew-adjoint, and their exponentials give the stated unitary representation. Nonintegral dimensions are accommodated by the universal cover.

The group acts by real-analytic conformal diffeomorphisms of the lifted Einstein cylinder \(\mathbb R\times S^{d-1}\). Let \(\beta_\delta(g)\) denote the usual pushforward action on scalar tests with field weight \(\delta\), including the volume Jacobian. Explicitly, if \(g^*ds^2=j_g(x)^2ds^2\), then

\[
(\beta_\delta(g)f)(y)
=j_g(g^{-1}y)^{\delta-d}f(g^{-1}y).
\tag{9}
\]

It is a continuous representation on \(\mathscr T\). A lifted conformal map changes the time coordinate by a bounded periodic function; its conformal factor and all coordinate derivatives are bounded on a fundamental cylinder region. The same holds locally uniformly in the group parameters, so polynomial time decay and all Schwartz seminorms are preserved.

There is a dense set of tests for which the group orbit is analytic in \(\mathscr T\): finite sums of Hermite functions in time times spherical harmonics. For a one-parameter group \(g_s\), its coordinate action and conformal factor extend holomorphically in \(s\) to a common small neighborhood of every real \(s_0\), uniformly on the compact cylinder quotient. The lifted time is \(t\) plus a uniformly bounded complex displacement there. A Gaussian times a polynomial, evaluated at that time, retains uniform rapid decay with every derivative. Spherical harmonics are restrictions of polynomials. These bounds prove holomorphy of \(s\mapsto\beta_\delta(g_s)f\) into the full Schwartz test space. No integrality of \(\delta\) is required: the positive real conformal factor fixes its local holomorphic power.

## Infinitesimal covariance

The actual three-point descendant identities give

\[
[\pi(X),T_f^0]u=T_{b_Xf}^0u,
\qquad u\in\mathcal D,
\tag{10}
\]

initially as an identity in \(\widehat{\mathcal D}\), where \(b_X\) is the infinitesimal action in (9). The source identities continue globally in cylinder time at the level of each finite matrix coefficient: its time dependence is a single energy-difference exponential, and the coordinate generator coefficients are periodic analytic functions. Equation (10) then follows by smearing. Generators have finite energy bandwidth, so they act continuously on the product completion (1).

For example, set \(c=\Omega\cdot e\) and \(V_e=\nabla_{S^{d-1}}c\cdot\nabla_{S^{d-1}}\). On the scalar cylinder field, the real generators \(P_e-K_e\) and \(i(P_e+K_e)\) act respectively by

\[
\begin{aligned}
&-2\sin t\,c\,\partial_t+2\cos t\,V_e-2\delta\cos t\,c,\\
& 2\cos t\,c\,\partial_t+2\sin t\,V_e-2\delta\sin t\,c.
\end{aligned}
\tag{11}
\]

Their dual test actions preserve \(\mathscr T\). The other generators are time translation and sphere rotations.

Both terms on the right of

\[
\pi(X)T_f^0u=T_f^0\pi(X)u+T_{b_Xf}^0u
\tag{12}
\]

belong to \(\mathcal H\). Essential skew-adjointness on \(\mathcal D\) therefore puts \(T_f^0u\) in the domain of the closed generator \(\pi(X)\). This is the generator-domain fact used in the integration step; no field-energy bound has been assumed.

## Integration before closure

The analytic-vector argument follows the method of Raymond–Tanimoto–Tener, [Lemma 3.5](https://link.springer.com/article/10.1007/s00220-022-04431-9). Their theorem is chiral; the preceding cylinder test-space verification is needed here.

For an analytic test and \(u\in\mathcal D\), compare

\[
u_1(s)=\Phi_fU(g_{-s})u,
\qquad
u_2(s)=U(g_{-s})T_{\beta_\delta(g_s)f}^0u.
\tag{13}
\]

Both are holomorphic into \(\widehat{\mathcal D}\) near the real axis: use (6) for the first, and pair the second with finite-energy analytic vectors. Equations (10)–(12) give

\[
u_1^{(n)}(0)=\Phi_f(-\pi(X))^nu
=u_2^{(n)}(0).
\tag{14}
\]

The identity theorem gives equality for all real \(s\). The same comparison applies in analytic group coordinates: both expressions are holomorphic into the product completion, and iterated Ward identities identify every mixed Taylor coefficient at the identity. Group analyticity of finite-energy vectors and the verified analytic test orbits supply the common local domains. Connectedness then gives equality on all of \(G\), without assuming that every group element is one exponential. Density of analytic tests and continuity in \(f\) extend the identity to \(\mathscr T\). Its right side is a Hilbert vector, giving

\[
\Phi_fU(g)u
=U(g)T_{\beta_\delta(g^{-1})f}^0u\in\mathcal H,
\qquad u\in\mathcal D,\quad g\in G.
\tag{15}
\]

At this stage the statement concerns the maximal extension. It must still be related to the minimal closure before transporting a quadratic-form commutator by finite-core approximation.

## Smooth energy cutoffs give graph convergence

Define the common conformal orbit space

\[
\mathcal D_{\rm orb}
=\operatorname{span}\{U(g)u:g\in G,\ u\in\mathcal D\}.
\tag{16}
\]

It is invariant under \(U\). Equation (15) shows that \(\Phi_f\xi\in\mathcal H\) for every \(\xi\in\mathcal D_{\rm orb}\), continuously in \(f\in\mathscr T\). The same formula and the group law extend the covariance relation to all inputs in \(\mathcal D_{\rm orb}\).

In particular, time-translation covariance gives

\[
\Phi_f e^{itD}\xi
=e^{itD}\Phi_{\tau_{-t}f}\xi,
\qquad \xi\in\mathcal D_{\rm orb},
\tag{17}
\]

with the corresponding translated test \(\tau_{-t}f\). The right side is continuous in \(t\) in Hilbert norm and grows at most polynomially in \(|t|\): translating a fixed Schwartz test has polynomial growth in each of the finitely many seminorms needed for the map \(f\mapsto\Phi_f\xi\).

Choose \(\chi\in C_c^\infty(\mathbb R)\) with \(\chi(0)=1\), and let

\[
\xi_L=\chi(D/L)\xi.
\tag{18}
\]

Local spectral finiteness gives \(\xi_L\in\mathcal D\). The spectral functional calculus writes (18) as

\[
\xi_L=\int k_L(t)e^{itD}\xi\,dt,
\qquad k_L(t)=Lk(Lt),\quad k\in\mathcal S(\mathbb R),
\quad\int k(t)\,dt=1.
\tag{19}
\]

By (17), this integral converges in the graph norm of the closed maximal operator (5). Consequently

\[
T_f^0\xi_L=\int k_L(t)\Phi_f e^{itD}\xi\,dt.
\tag{20}
\]

The approximate identity in (19), graph continuity at \(t=0\), and the polynomial growth bound give

\[
\boxed{
\xi_L\longrightarrow\xi,
\qquad T_f^0\xi_L\longrightarrow\Phi_f\xi
\quad\text{in }\mathcal H.
}
\tag{21}
\]

Thus \(\mathcal D_{\rm orb}\subset\operatorname{Dom}T_f\), and the minimal and maximal values agree there. The same cutoff sequence works for any specified finite list of tests. Sharp spectral cutoffs are not asserted to converge in graph norm.

This is not an application of uniform boundedness to all of \(\mathcal H\). The polynomial bound in (17) is established for each orbit vector using its explicit finite representation (16), and may depend on that vector.

## Covariance of the closed field

Equation (15), now with the minimal closures, gives on \(\mathcal D\)

\[
U(g)T_fU(g)^{-1}u=T_{\beta_\delta(g)f}^0u.
\tag{22}
\]

Taking closures yields one inclusion of closed operators. Apply the same inclusion to \(g^{-1}\) and \(\beta_\delta(g)f\) to obtain the reverse inclusion. Therefore

\[
\boxed{
U(g)T_fU(g)^{-1}=T_{\beta_\delta(g)f}
}
\tag{23}
\]

as an equality of closed operators and their domains. In particular, the restriction to \(\mathcal D_{\rm orb}\) is adjointable. This can also be checked by (21) for a finite list containing \(f\) and \(\overline f\), passing the finite-core adjoint identity to the limit.

The domain \(\mathcal D_{\rm orb}\) is common to these individual smeared fields and invariant under the conformal group. It has not been shown invariant under the fields themselves.

## Transport of the local Gaussian form identity

Suppose in addition that \(\psi\)'s self-four-point function is exactly Gaussian. For tests \(f_1,f_2\) whose support product lies in the local neighborhood from [the cylinder note](cylinder-boundary.md), the known commutator is

\[
\begin{aligned}
&\langle T_{\overline{f_1}}u,T_{f_2}v\rangle
-\langle T_{\overline{f_2}}u,T_{f_1}v\rangle\\
&\qquad=\sigma_\delta(f_1,f_2)\langle u,v\rangle,
\qquad u,v\in\mathcal D,
\end{aligned}
\tag{24}
\]

where \(\sigma_\delta\) is the generalized-free commutator pairing. Applying (21) simultaneously to the four tests extends (24) to \(u,v\in\mathcal D_{\rm orb}\).

For any \(g\in G\), use these extended input vectors \(U(g)^{-1}u,U(g)^{-1}v\), then (23). This proves the same identity for the transformed tests \(\beta_\delta(g)f_1,\beta_\delta(g)f_2\), with the corresponding covariant generalized-free pairing. Hence the commutator identity holds on every conformal image of the established local pair neighborhood.

This resolves the infinite-descendant input problem for that transport. The subsequent [Minkowski-chart analysis](minkowski-frequency-bound.md) identifies the union of these images as \(|t_1-t_2|+\theta(\Omega_1,\Omega_2)<2\pi\), precisely the pairs sharing a chart. Thus every pair in a fixed ordinary Minkowski spacetime is covered. Other winding sectors are not identified with this region, and the transport does not define two successive field products as Hilbert vectors. Equation (24) remains a quadratic-form identity.

The fixed all-point proposition is therefore still open. The new conclusion is a globally covariant closed realization of each scalar smeared field, a concrete conformal orbit domain with smooth-cutoff graph approximation, and legitimate transport of the available local quadratic-form identities.
