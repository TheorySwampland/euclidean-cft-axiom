# Cylinder boundary values on finite-energy inputs

Status: an unconditional finite-input distribution construction, with a further local commutator consequence for an exact generalized-free scalar four-point function, obtained on 2026-11-15; not independently reviewed. The outgoing transition estimate extends to arbitrary spinning primary/descendant inputs at any fixed energy cutoff. It defines Hilbert-valued time distributions and two-field quadratic-form boundary values on that finite-input domain. The constants are not controlled as the input cutoff grows. Neither global operator commutators nor the unrestricted higher-point positivity proposition are proved.

## Finite-input transition estimate

Let \(\psi\) be a real scalar primary of dimension \(\delta>0\). Let \(\mathcal H\) be the established positive one-field Hilbert space, \(D\) its radial Hamiltonian, and

\[
\mathcal E_H=P_{[0,H]}\mathcal H.
\tag{1}
\]

This space is finite dimensional, contains all primary spins and descendant components below the cutoff, and is invariant under rotations. Write \(\mathcal D=\bigcup_H\mathcal E_H\). For a unit vector \(\Omega\in S^{d-1}\), use the canonical matrix notation

\[
M_{Au}(\Omega)=\langle A|\psi(\Omega)|u\rangle,
\qquad D|A\rangle=E_A|A\rangle,
\quad u\in\mathcal D.
\tag{2}
\]

The undamped expression \(\psi(\Omega)u\) is not assumed to be a Hilbert vector.

**Estimate.** For every fixed \(H\), there is \(C_H<\infty\) such that

\[
\boxed{
\sum_{E_A\leq\Lambda}|M_{Au}(\Omega)|^2
\leq C_H(1+\Lambda)^{2\delta}\|u\|^2,
\qquad u\in\mathcal E_H,
}
\tag{3}
\]

uniformly in \(\Omega\). No bound on the dependence of \(C_H\) on \(H\) is asserted.

The proof is the crossed-collision argument of [the transition-bound note](conformal-bound.md), with its restriction to incoming scalar primaries removed. Choose a homogeneous orthonormal basis \(u_i\) of \(\mathcal E_H\), with energies \(h_i\). The positive matrix

\[
S_{ij}(t;\Omega)
=\sum_A\overline{M_{Au_i}(\Omega)}M_{Au_j}(\Omega)e^{-tE_A}
\tag{4}
\]

is a two-word Gram matrix. For \(r=e^{-t}\), its entries equal

\[
r^{h_j+\delta}
\langle u_i^\dagger(\infty)\psi(\Omega)\psi(r\Omega)u_j(0)\rangle.
\tag{5}
\]

The probes in (5) use the standard primary/descendant chart at infinity. The \(\psi\psi\) OPE has a finite dimension-zero coefficient \(a_\psi\). Its other accessible energies have a positive gap above zero. When the probes are descendants, [low-point complex normality](low-point-normality.md) justifies their finite spectator derivatives in this four-point OPE, with absolute convergence at each fixed nonzero separation. At a fixed reference separation, the same homogeneous-power domination as in the scalar-primary proof therefore applies.

It follows, in matrix norm on this fixed finite space, that

\[
t^{2\delta}S(t;\Omega)\longrightarrow Q_H,
\qquad
(Q_H)_{ij}
=\langle u_i^\dagger(\infty)a_\psi(\Omega)u_j(0)\rangle.
\tag{6}
\]

The dimension-zero field is position independent. No unique-vacuum assumption is needed. In the normalized identity-only channel, \(Q_H=I_{\mathcal E_H}\). Rotation covariance conjugates \(S(t;\Omega)\) by a unitary matrix on \(\mathcal E_H\), so the operator-norm bound obtained at one \(\Omega\) is uniform on the sphere.

For \(\Lambda\geq1\), positivity gives

\[
\sum_{E_A\leq\Lambda}|M_{Au}(\Omega)|^2
\leq e\,\langle u,S(1/\Lambda;\Omega)u\rangle.
\tag{7}
\]

Equations (6)–(7), enlarging the finite constant on bounded \(\Lambda\), prove (3). The positive Tauberian proof in the earlier note also extends the normalized cumulative asymptotic to this entire finite input space. That stronger asymptotic is not needed below.

## Hilbert-valued time distribution

For a homogeneous input \(u\) of energy \(h\), define the Lorentzian cylinder notation

\[
\psi_L(t,\Omega)u
\sim\sum_A e^{it(E_A-h)}M_{Au}(\Omega)|A\rangle.
\tag{8}
\]

This is a distributional definition. Use

\[
\widehat f(\omega)=\int_{\mathbb R}e^{it\omega}f(t)\,dt,
\]

and set

\[
\psi_L(f,\Omega)u
=\sum_A\widehat f(E_A-h)M_{Au}(\Omega)|A\rangle,
\qquad f\in\mathcal S(\mathbb R).
\tag{9}
\]

For any real \(s>\delta\), dyadic summation of (3) gives

\[
\sum_A(1+E_A)^{-2s}|M_{Au}(\Omega)|^2
\leq C_{H,s}\|u\|^2,
\qquad u\in\mathcal E_H.
\tag{10}
\]

For homogeneous \(u\), the inequality \(1+E_A\leq(1+h)(1+|E_A-h|)\) then yields

\[
\|\psi_L(f,\Omega)u\|
\leq C_{H,s}'\|u\|
\sup_\omega(1+|\omega|)^s|\widehat f(\omega)|.
\tag{11}
\]

There are only finitely many input energy values below \(H\), so decomposing a general \(u\in\mathcal E_H\) into its energy components proves the same estimate after changing \(C_{H,s}'\). Thus (9) defines a continuous map from Schwartz tests to \(\mathcal H\), uniformly for normalized inputs in any fixed \(\mathcal E_H\). Its frequency support is bounded below by \(-H\) in the convention (8).

The sphere variable causes no new spectral-density assumption. The bound is uniform in \(\Omega\), so smooth angular smearing is allowed by a Bochner integral. Angular derivatives insert rotation generators on the output and on the fixed finite input space. Their norms on output energy \(E\) grow at most polynomially in \(E\), by the positive conformal-module spin bound. Rapid Fourier decay in (9) therefore also permits any finite angular derivative. This gives the corresponding Hilbert-valued distribution on the cylinder.

For \(\Re z>0\), the vector

\[
F_u(z,\Omega)
=e^{zh}\sum_Ae^{-zE_A}M_{Au}(\Omega)|A\rangle
\tag{12}
\]

is holomorphic and, near \(\Re z=0\), obeys

\[
\|F_u(z,\Omega)\|
\leq C_H''e^{H\Re z}(\Re z)^{-\delta}\|u\|.
\tag{13}
\]

Its boundary at \(z=\epsilon-it\) is (8)–(9) in the Hilbert-valued tempered-distribution sense. This follows directly from the spectral sum and (10), rather than from an assumed all-point Lorentzian reconstruction.

## Two-field quadratic-form boundary

For homogeneous inputs \(u,v\) with energies \(h_u,h_v\), define

\[
\begin{aligned}
W^>_{u,v}(t,\Omega)
&=e^{ih_ut}\sum_A e^{-iE_At}
\overline{M_{Au}(\Omega)}M_{Av}(e),\\
W^<_{u,v}(t,\Omega)
&=e^{-ih_vt}\sum_A e^{iE_At}
\overline{M_{Au}(e)}M_{Av}(\Omega),
\end{aligned}
\tag{14}
\]

where \(e\) is fixed on the unit sphere. These are the weak products corresponding to the two field orders with one cylinder point fixed at \((0,e)\).

The cross measure has total variation bounded by

\[
\sum_{E_A\leq\Lambda}
|M_{Au}(\Omega_1)M_{Av}(\Omega_2)|
\leq C_H(1+\Lambda)^{2\delta}\|u\|\|v\|,
\tag{15}
\]

by Cauchy–Schwarz and (3). Hence both sums in (14) define tempered distributions, uniformly on each fixed finite input space. A Fourier-decay seminorm of order strictly greater than \(2\delta\) suffices. The two-time version follows by restoring the external energy phases and the time difference; angular smearing is again permitted.

For real \(\tau>0\), their first holomorphic ordering is

\[
e^{h_u\tau}\sum_A e^{-E_A\tau}
\overline{M_{Au}(\Omega)}M_{Av}(e).
\tag{16}
\]

It equals the actual Euclidean four-point function with the cylinder fields at \((\tau,\Omega)\) and \((0,e)\), and the local probes at infinity and zero. For \(\tau<0\), the second ordering is

\[
e^{-h_v\tau}\sum_A e^{E_A\tau}
\overline{M_{Au}(e)}M_{Av}(\Omega).
\tag{17}
\]

This is the same Euclidean correlator in its other radial ordering. The boundary values at imaginary \(\tau\) are exactly (14).

Equations (14)–(17) define sesquilinear quadratic-form distributions on \(\mathcal D\). They do not assert that \(\psi_L(f)\psi_L(g)u\) is a Hilbert vector or that \(\psi_L(g)u\) belongs to the operator domain of a second field.

## Local c-number commutator under Gaussian four-point data

Now normalize \(\psi\)'s two-point function to \(|x-y|^{-2\delta}\), and assume its actual self-four-point function is exactly Gaussian. [Pair regularity](gaussian-four-point-route.md) gives

\[
\langle u|\psi(e+z)\psi(e)|v\rangle
=(z^2)^{-\delta}\langle u,v\rangle+R_{u,v}(z),
\tag{18}
\]

where \(R_{u,v}\) is holomorphic on a common small complex source polydisk. Its radius is independent of the finite-energy probe labels \(u,v\). The branch of the identity term initially agrees with \(|z|^{-2\delta}\) at nonzero real \(z\).

For completeness, the common radius also applies to descendant probes here: four-point spectator differentiation gives an absolute polynomial source series for each fixed pair of such probes at every real point of a common OPE cube. The homogeneous-polynomial complexification lemma then uses the same geometric radius, although its bound varies with the probes. No common complex neighborhood in the probe positions is required for this step.

Put \(e+z=e^\tau\Omega\) and multiply (18) by the cylinder factor \(e^{\delta\tau}\). The regular remainder is holomorphic for \(\tau\) and \(\Omega\) in a fixed complex neighborhood of \((0,e)\), independently of \(u,v\). The identity term becomes

\[
C_\delta(\tau,c)=\bigl[2(\cosh\tau-c)\bigr]^{-\delta},
\qquad c=\Omega\cdot e.
\tag{19}
\]

On the real positive and negative \(\tau\) sides, the two spectral orderings (16)–(17) equal this same Euclidean correlator. Their regular remainders therefore continue to the same holomorphic germ across \(\tau=0\). Taking their already established distributional boundary values proves

\[
\boxed{
W^>_{u,v}(t,\Omega)-W^<_{u,v}(t,\Omega)
=\Delta_\delta(t,\Omega\cdot e)\langle u,v\rangle
}
\tag{20}
\]

on one fixed real neighborhood of \((t=0,\Omega=e)\), for every \(u,v\in\mathcal D\). Here

\[
\Delta_\delta(t,c)
=\lim_{\epsilon\downarrow0}
\bigl[C_\delta(\epsilon+it,c)-C_\delta(\epsilon-it,c)\bigr]
\tag{21}
\]

is the ordinary generalized-free cylinder commutator distribution. The limits use the branches fixed by the positive Euclidean half-plane. Finite sums of homogeneous probes give (20) for the whole core.

Time translations and rotations preserve finite-energy input spaces, so the same local statement holds around any common cylinder point, with the corresponding translated and rotated tests. This proves a local c-number commutator as a quadratic-form distribution. It is stronger than a statement only about analytic scalar germs, and it uses no higher-word positivity.

## Remaining boundary

The constants \(C_H\) in (3) and (11) may grow without any established control as \(H\to\infty\). Thus the construction does not give the uniform completed-Hilbert-probe bound required in [the radial-phase criterion](radial-phase-criterion.md), nor a bound on a fixed field acting on an actual infinite pair source.

The spectral variables must also be distinguished. Here the controlled sum runs over outgoing energies after \(\psi\) acts on a finite input. The triple-source criterion phases the incoming pair expansion before a further field acts. Replacing one sum by the other would assume the missing field-domain or incoming-growth statement.

Equation (20) is a quadratic-form statement. The subsequent [conformal orbit-domain theorem](conformal-orbit-domain.md) resolves its infinite-descendant input issue: individual smeared-field closures are globally covariant, and smooth energy cutoffs converge in their graph norms on conformal transforms of finite-energy vectors. The [Minkowski-chart analysis](minkowski-frequency-bound.md) then identifies its transported region with all pairs sharing a chart and proves a frequency-gap field bound there. Other winding sectors and an unfiltered field-product domain remain separate questions.

The result does not invoke the spinning version of KQR's global four-point continuation theorem, which the locked source postpones. It constructs only the radial-cylinder boundary values with finite local probes at zero and infinity. This scope supplies a concrete intermediate step for the Gaussian rigidity route while leaving the unrestricted incoming-primary and higher-point problems open.

The subsequent [energy-balance consequence](local-commutator-balance.md) smears the local commutator to obtain exact weighted upward/downward transition identities and a finite-cutoff flux formula. Combining one term with the primary descendant relation constrains a heavy scalar diagonal coupling by its lowering transitions. The remaining bound must control those terms and near-equal energies without replacing operator norms by a multiplicity-dependent trace.
