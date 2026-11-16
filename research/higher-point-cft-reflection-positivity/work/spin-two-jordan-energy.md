# Energy bound for every four-dimensional spin-two charge

Status: a consequence of [the positive Jordan current structure](spin-two-jordan-structure.md) and [partial conformal energy positivity](partial-conformal-energy.md), obtained on 2026-11-15; not independently reviewed. Orthogonal idempotent currents have commuting conformal charge actions. The spectral frame of each real current therefore gives a linear geometric-energy bound for every one of its finite conformal-Killing-vector charges. The frame can depend on the current; no simultaneous commuting decomposition of the entire current algebra is asserted. The fixed higher-point reflection-positivity proposition remains unresolved.

The setting is exactly the four-dimensional weak-CFT one-field Hilbert space. All initial operators act on the algebraic finite-radial-energy domain \(\mathcal D\), and every local state used below is a finite vector in that positive Hilbert space. No higher-word positivity or local stress-tensor hypothesis is added.

## Input and projection

Let \(\mathcal J\) be the finite real conserved-spin-two primary space with positive current two-point form \(B\). The Jordan theorem supplies

\[
a\circ b=\frac18(D_ab+D_ba),
\qquad
B(a\circ b,c)=B(a,b\circ c),
\qquad
\Pi_{\mathcal J}D_ab=4a\circ b.
\tag{1}
\]

The last equation is a projection identity. The operator \(D_a\) is defined on the whole physical energy-four space and need not preserve \(\mathcal J\). Here \(\Pi_{\mathcal J}\) is its orthogonal primary-current projection, with the finite spin-two component convention understood.

The zero-charge subspace \(\mathcal I\) is an annihilator ideal. Its orthogonal complement \(\mathcal J_{\rm act}=\mathcal I^\perp\) is a finite-dimensional positive metrized Jordan algebra. Every real current has a spectral decomposition

\[
a=a_0+\sum_{i=1}^r\lambda_i e_i,
\qquad
a_0\in\mathcal I,
\qquad e_i\circ e_j=\delta_{ij}e_i,
\qquad\lambda_i\in\mathbb R.
\tag{2}
\]

For the zero active element take the sum empty. Define the active Jordan spectral norm by

\[
\|a\|_{\rm J}=\max_i|\lambda_i|,
\tag{3}
\]

with value zero for a zero-charge current. The charge map ignores \(a_0\).

Every idempotent \(e^2=e\) has normalized conformal charge closure by [self-charge closure](spin-two-self-closure.md). Consequently its self-adjoint dilation closure and geometric complement satisfy

\[
0\leq D_e\leq D,
\qquad
R_e(X):=G(X)-Q_e(X)
\text{ is a commuting positive conformal action}.
\tag{4}
\]

## Vanishing of a full current variation

Let \(e^2=e\) and \(e\circ b=0\), where \(b\) is any real current, not necessarily an idempotent. Since \(b\) is primary, (1) gives

\[
B(b,D_e b)=B(b,\Pi_{\mathcal J}D_e b)
=4B(b,e\circ b)=0.
\tag{5}
\]

The notation on the left means the physical one-field inner product, summed over a fixed finite orthonormal tensor component frame. Each summand is nonnegative because \(D_e\geq0\). Thus each component lies in \(\ker D_e\), and

\[
\boxed{\qquad D_e b=0
\quad\text{as a full local state, not only after projection.}\qquad}
\tag{6}
\]

The remaining partial generators also annihilate \(b\). Indeed, \([D_e,K_{e,\mu}]=-K_{e,\mu}\) would make a nonzero \(K_{e,\mu}b\) an eigenvector of positive \(D_e\) with eigenvalue \(-1\). Therefore \(K_{e,\mu}b=0\). The adjoint norm identity then gives

\[
\|P_{e,\mu}b\|^2
=\|K_{e,\mu}b\|^2+2\langle b,D_eb\rangle=0.
\tag{7}
\]

Finally \([K_{e,\mu},P_{e,\nu}]
=2\delta_{\mu\nu}D_e-2M_{e,\mu\nu}\) gives \(M_{e,\mu\nu}b=0\). Hence

\[
Q_e(X)b(0)=0
\qquad\text{for every conformal generator }X.
\tag{8}
\]

Geometric translation covariance transports this to every insertion point. The adjoint conformal action of a translation on a conformal Killing generator is a finite polynomial, so only the finitely many already vanishing variations in (8) enter. No infinite descendant sum is used. These finite local null identities hold inside all prescribed separated correlators by the established null-decoupling result.

The nested-flux commutator of \(Q_e(X)\) with \(Q_b(Y)\) is the flux of the local current variation \(Q_e(X)b\). It therefore vanishes:

\[
\boxed{\qquad e^2=e,\quad e\circ b=0
\quad\Longrightarrow\quad
[Q_e(X),Q_b(Y)]=0\text{ on }\mathcal D.\qquad}
\tag{9}
\]

This is a full mixed bracket conclusion for these particular labels. It is stronger than the symmetrized polarization formula and follows from full-state positivity, not from discarding components outside the primary-current space.

There is a parallel useful statement for \(e\circ b=b\). Physical energy is four on \(b\), so \(B(b,(D-D_e)b)=0\). Positivity of the complementary conformal action makes all its generators annihilate \(b\). Thus \(Q_e(X)b=G(X)b\). No corresponding invariance claim is made for the intermediate Jordan eigenspace.

## Spectral-frame energy comparison

For the idempotents in (2), equation (9) makes the normalized conformal charge copies pairwise commuting. Put

\[
e=\sum_i e_i,
\qquad D_i=D_{e_i}.
\tag{10}
\]

The current \(e\) is also an idempotent, so (4) gives

\[
\boxed{\qquad D_i\geq0,
\qquad \sum_iD_i=D_e\leq D.\qquad}
\tag{11}
\]

All these zero-grade Hermitian operators preserve each finite physical energy space. Their algebraic commutation therefore implies strong commutation of their self-adjoint direct-sum closures. Since \(Q_{a_0}=0\), joint spectral calculus gives

\[
\boxed{
|D_a|\leq\|a\|_{\rm J}D,
\qquad
0\leq D_{a^2}=\sum_i\lambda_i^2D_i
\leq\|a\|_{\rm J}^2D.
}
\tag{12}
\]

In particular, for every normalized finite local state of physical energy \(h\),

\[
|\langle u,D_au\rangle|\leq\|a\|_{\rm J}h.
\tag{13}
\]

Neither the number of frame elements nor the multiplicity of physical states enters these estimates. Spectral frames for different currents need not commute with one another. Their existence for each individual \(a\) is sufficient for (12).

## Charge bound

The exact self bracket, valid for every real current, now has a controlled noncentral right side:

\[
[K_{a,\mu},P_{a,\mu}]=2D_{a^2},
\qquad
\|P_{a,\mu}u\|^2-\|K_{a,\mu}u\|^2
\leq2\|a\|_{\rm J}^2E\|u\|^2
\tag{14}
\]

for inputs of physical energy at most \(E\). Gap-one noncentral energy descent applies to the adjointable finite maps and their closures. With \(n=\lfloor E\rfloor\), it gives

\[
\begin{aligned}
\|K_{a,\mu}P_{\leq E}^D\|^2
&\leq\|a\|_{\rm J}^2 n(2E-n-1),\\
\|P_{a,\mu}P_{\leq E}^D\|^2
&\leq\|a\|_{\rm J}^2(n+1)(2E-n).
\end{aligned}
\tag{15}
\]

The exact energy shifts make images of distinct input energies orthogonal. Hence

\[
\boxed{
\|K_{a,\mu}u\|\leq\|a\|_{\rm J}\|Du\|,
\qquad
\|P_{a,\mu}u\|\leq\|a\|_{\rm J}\|(D+1)u\|.
}
\tag{16}
\]

The idempotent-sector rotation bounds \(|iM_{e_i,\mu\nu}|\leq D_i\), together with commutation across the frame, likewise give

\[
|iM_{a,\mu\nu}|\leq\|a\|_{\rm J}D.
\tag{17}
\]

Equations (12), (16), and (17) provide a linear physical-energy bound for every real spin-two conformal-Killing-vector charge. Every fixed real skew charge generator consequently has finite-energy analytic vectors and an essentially skew-adjoint closure, by the same finite-band estimate used in [the partial-conformal note](partial-conformal-energy.md). For a general current these generators need not themselves obey a normalized conformal algebra; that assertion is reserved for the idempotents.

## Scope

This supplies a concrete non-Gaussian commutator mechanism: the entire finite spin-two charge family has a one-sided form bound controlled by geometric energy, despite the possible extra sectors in general mixed-label brackets. In a separate field-commutator argument that closes onto these charge forms with controlled test coefficients, (12)–(17) provide numerical incoming-energy bounds without assuming them.

The result concerns finite current flux modes. It does not yet bound every spacetime smearing or the local point current, because the finite conformal-Killing-vector multiplet does not include all current modes. It also does not establish a global product factorization of the prescribed hierarchy. The new conclusion is the uniform linear control of every four-dimensional conserved-spin-two charge, obtained without assuming that its dilation action preserves the primary current space.
