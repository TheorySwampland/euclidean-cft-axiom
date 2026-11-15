# Gaussian tensor bound without finite species support

Status: an operator-norm extension of the earlier [Gaussian exclusion](crossing-realization.md), obtained on 2026-11-15; not independently reviewed. A finite-energy Wick field has a polynomial energy bound even when its state has infinite one-particle rank and uses infinitely many Gaussian species. Neither local finiteness of the ambient Fock spectrum nor finite one-particle support is needed. This excludes the corresponding growth mechanism in proper OPE-closed Wick subtheories as well as full invariant subtheories. It does not cover extensions whose fields are not Gaussian Wick tensors.

The fixed higher-point proposition remains unresolved. This note addresses one natural way of trying to give the [canonical static algebra model](canonical-algebra-model.md) a locally finite conformal realization.

## Setting

Let \(\mathfrak h\) be a countable orthogonal sum of positive scalar generalized-free one-particle conformal modules in \(d\geq3\), with dimensions at least

\[
\nu=(d-2)/2>0.
\]

Its radial Hamiltonian \(d_1\) satisfies \(d_1\geq\nu\). No local finiteness is assumed for the one-particle sum: infinitely many species may have the same low dimension. On bosonic Fock space put

\[
\mathcal H_F=\mathcal F_s(\mathfrak h),\qquad
D=d\Gamma(d_1),\qquad \nu N\leq D.
\tag{1}
\]

Let \(v\) be a finite-energy Wick-field state, supported in \(D\leq\delta\). It has the orthogonal particle-number decomposition

\[
v=\bigoplus_{k=0}^{K}v_k,\qquad
v_k\in\mathfrak h^{\odot k},\qquad
K=\lfloor\delta/\nu\rfloor.
\tag{2}
\]

In particular, finite particle number follows from the positive gap in (1), even if \(v_k\) has infinite tensor rank. Write \(\Psi_v\) for its normally ordered Gaussian field. For finite tensors this is the ordinary finite Wick-polynomial field. The uniform estimate below defines the infinite-rank extension by norm limits on energy cutoffs. A primary field is the special case where \(v\) has one energy and is killed by the special conformal generators.

We prove that, for every \(b>0\),

\[
\boxed{
\|e^{-bD}\Psi_v(e)P_{\leq E}\|
\leq C_{b,\delta,d}\|v\|(1+E)^{K(\delta+1)}.
}
\tag{3}
\]

There is also the two-sided cutoff estimate

\[
\boxed{
\|P_{\leq E}\Psi_v(e)P_{\leq E}\|
\leq C_{\delta,d}\|v\|(1+E)^{K(\delta+1)}.
}
\tag{4}
\]

The exponent is deliberately nonoptimal. The constants do not depend on the number of active species, their multiplicities, or the tensor rank of \(v\).

## One-particle evaluation map

The conformal-generator estimate in [the real-transfer note](real-transfer-quantity.md) gives, on each one-particle energy space,

\[
\|P_eP_F\|\leq F+1/2,
\qquad
\|K_eP_F\|\leq F+1/2.
\tag{5}
\]

The proof works in each positive irreducible module and is uniform, so direct sums preserve it even when the energy projections have infinite rank.

The creation evaluation map for a local Gaussian jet at the unit point is
\(J_+v=e^{P_e}v\), interpreted after damping or energy truncation. Since \(P_e\) raises energy by one,

\[
\left\|\frac{P_e^n}{n!}P_{\leq\delta}\right\|
\leq\frac{(\delta+1/2)_n}{n!}.
\tag{6}
\]

Consequently,

\[
\|e^{-bd_1}J_+P_{\leq\delta}\|
\leq\sum_{n\geq0}e^{-bn}\frac{(\delta+1/2)_n}{n!}
=(1-e^{-b})^{-\delta-1/2},
\tag{7}
\]

and

\[
\begin{aligned}
\|P_{\leq E}J_+P_{\leq\delta}\|
&\leq\sum_{0\leq n\leq\lfloor E\rfloor}
\frac{(\delta+1/2)_n}{n!}\\
&\leq C_\delta(1+E)^{\delta+1/2}.
\end{aligned}
\tag{8}
\]

These operator-norm estimates use the triangle inequality for the translation series, not a trace over one-particle states. They have no degeneracy factor.

The annihilation evaluation map has the same cutoff bound. To see this without imposing a lower bound on a near-null descendant norm, use radial adjoint transport of the local jet at \(e\). On scalar generalized-free jets, its finite inversion formula is the anti-linear map

\[
\mathcal R_e=e^{K_e}R_e\mathcal C,
\tag{9}
\]

where \(R_e\) reflects the tensor jet indices in the plane normal to \(e\), and \(\mathcal C\) is the real-field conjugation. The formula follows first on a primary and then by differentiating the inversion law; for example it sends a first derivative to \(R_{e,\mu\nu}P_\nu v-2\Delta e_\mu v\). It is the same prescribed radial adjoint, not a new choice of field conjugation.

On \(P_{\leq\delta}\mathfrak h\), the exponential in (9) terminates, since every \(K_e\) lowers energy by one and \(d_1\geq\nu\). Equation (5) gives

\[
\|\mathcal R_eP_{\leq\delta}\|\leq e^{\delta+1/2},
\qquad
\mathcal R_eP_{\leq\delta}\mathfrak h\subset P_{\leq\delta}\mathfrak h.
\tag{10}
\]

The annihilation kernel is the creation kernel of the radially adjointed jet. Thus \(J_-=J_+\mathcal R_e\), with the usual anti-linearity of annihilation, and

\[
\|P_{\leq E}J_-P_{\leq\delta}\|
\leq C_\delta'(1+E)^{\delta+1/2}.
\tag{11}
\]

In particular, normalized descendants near a shortening point cause no inverse Gram-matrix constant in this argument. Only bounded-energy conformal generators appear.

## Wick kernel estimate

Begin with a finite tensor \(v_k\). Every leg lies in \(P_{\leq\delta}\mathfrak h\), because the total one-particle energy is at most \(\delta\) and all individual energies are nonnegative. The Wick field is a finite sum of terms with \(r\) annihilation legs and \(c=k-r\) creation legs. After splitting the symmetric tensor between these two groups, its kernel is a Hilbert–Schmidt map

\[
\mathfrak h^{\odot r}\longrightarrow\mathfrak h^{\odot c}.
\]

Symmetrization and Wick combinatorial factors are bounded by constants depending only on \(k\). Its initial Hilbert–Schmidt norm is therefore at most \(C_k\|v_k\|\), independently of tensor rank.

For an input of total energy at most \(E\), every annihilated one-particle energy is at most \(E\). Hence those legs may be replaced by \(P_{\leq E}J_-\). Commute the outgoing damping through the creators, replacing each creation leg by \(e^{-bd_1}J_+\). The remaining Fock damping is a contraction. Equations (7) and (11) bound the resulting kernel by

\[
\|K_{c,r}\|_{\rm HS}
\leq C_{b,\delta,k}\|v_k\|
(1+E)^{r(\delta+1/2)}.
\tag{12}
\]

A normal-ordered \(r\)-to-\(c\) kernel acts on the \(n\)-particle sector with norm at most

\[
\frac{\sqrt{n!\,(n-r+c)!}}{(n-r)!}\,
\|K_{c,r}\|_{\rm op}
\leq C_k(n+k)^{k/2}\|K_{c,r}\|_{\rm HS},
\tag{13}
\]

with the action zero for \(n<r\). This is the tensor-operator estimate before symmetrization; orthogonal symmetrization cannot increase the norm. In particular, it does not sum the absolute values of the Schmidt coefficients of the kernel.

By (1), \(n\leq E/\nu\) on the input. Combining (12)–(13), each Wick term is bounded by

\[
C_{b,\delta,k}\|v_k\|
(1+E)^{r(\delta+1/2)+k/2}
\leq C_{b,\delta,k}\|v_k\|(1+E)^{k(\delta+1)}.
\tag{14}
\]

There are finitely many terms and \(k\leq K\). Cauchy–Schwarz on the finite particle-number decomposition proves (3).

For (4), the outgoing cutoff also permits truncating every created leg to one-particle energy at most \(E\). Apply (8) instead of (7). All \(k\) legs together cost at most \((1+E)^{k(\delta+1/2)}\), and the particle factor contributes \((1+E)^{k/2}\). This proves the same exponent in (4).

## Infinite-rank field

Approximate \(v\) by finite tensors within \(D\leq\delta\). The bounds apply to differences of the approximants with the same constants. Therefore, for each \(b,E>0\), the damped cutoff field converges in operator norm, and the limit satisfies (3). The two-sided cutoff limit similarly satisfies (4). This defines the infinite-rank Wick field consistently on the finite-energy domain.

If \(v\) is a homogeneous primary, one may truncate entire species modules before taking its fixed-energy component. Those projections commute with the conformal generators, so the approximants preserve the primary condition. The uniform finite-energy estimates pass covariance and the prescribed adjoint to the limit. This argument does not require each approximating field to use a number of species bounded independently of the approximation.

Polynomial growth in (3) implies that

\[
e^{-bD}\Psi_v(e)e^{-aD}
\tag{15}
\]

is bounded for every \(a,b>0\), by summing unit energy intervals with their exponential input damping. Equation (4) also gives a polynomial bound on every heavy-heavy-light primary coefficient of this fixed normalized field, with no dependence on heavy-state multiplicity.

## OPE-closed subtheory

Let \(\mathcal H_{\rm sub}\subset\mathcal H_F\) be a closed sum of conformal modules generated by chosen finite-energy Wick fields. Suppose it is closed under their Gaussian pair states: the two-field OPE has no component outside \(\mathcal H_{\rm sub}\). This is the relevant OPE-closure condition; the subtheory need not be the full fixed-point space of a symmetry group.

Each bounded transfer (15) preserves \(\mathcal H_{\rm sub}\). On its algebraic one-field domain this follows from pair closure; boundedness then extends it to the Hilbert completion. Finite radially separated products of the chosen fields consequently define vectors in \(\mathcal H_{\rm sub}\), by splitting each strict radial gap into positive damping margins. The same estimates give norm limits of the finite-tensor approximants on such configurations. Their reflected Gram matrices remain positive.

When the subtheory's own primary spectrum is locally finite, its pair expansions against these word vectors are the prescribed conformal primary-and-level expansions. Absolute scalar convergence follows from orthogonal Hilbert projections and Cauchy–Schwarz. Covariance and local norm analyticity extend the correlators from radial ordering regions to separated Euclidean configurations. Thus the restricted Gaussian hierarchy supplies the required positive all-point OPE system. Any other analytic weak-CFT hierarchy with the same closed field space and the same two- and three-point data agrees with it by [hierarchy uniqueness](counterexample-route.md).

This closes the earlier finite-support loophole for a proper generated Wick subalgebra at the level needed here. It does not prove that its fields have finite one-particle support; it proves that such support is unnecessary for the energy bound or positivity argument. A genuine extension by fields not represented as finite-energy Wick tensors remains outside the result.

## Consequence for the research route

The subsequent [Gaussian four-point note](gaussian-four-point-route.md) addresses a weaker premise: one scalar has the Gaussian self-four-point function, but a common Wick realization is not given. That premise proves pair-collision regularity with arbitrary spectators. It does not yet justify using the present Fock-space estimate on the full one-field Hilbert space.

The primary-interval quantities for a fixed field in this class have a polynomial upper bound obtained from (3), since their finite seed energies are at most \(m+1+2(d-1)\). Neither a thermal trace nor a bound on the ambient number of primary families enters the proof.

An attempted lift of the static negative common algebra cannot therefore obtain the missing growth merely by distributing a fixed field over infinitely many positive Gaussian species or by passing to a proper OPE-closed Wick subtheory. The surviving construction would have to change the field realization or its common interacting OPE data, not just increase Gaussian multiplicities.
