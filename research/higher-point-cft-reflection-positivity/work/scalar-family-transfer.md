# Transfer bound for a fixed scalar family

Status: complete unconditional estimate for one fixed scalar conformal family, derived on 2026-11-15; not independently reviewed. It controls all descendant levels of that family after sufficiently large input and output radial margins. It does not give a bound uniform over primary labels, and it does not settle the fixed all-point positivity proposition.

The subsequent [general family-transfer theorem](family-transfer.md) extends the result to arbitrary primary spin and shortening by a Casimir argument. It also derives a common sufficient outgoing margin from the identity OPE. The explicit scalar-frame eigenvalues below remain a sharper representation-specific calculation.

The proof uses only the positive one- and two-insertion Hilbert space, scalar conformal representation theory, and the real analyticity of four-point functions. In particular, it does not posit a Hilbert vector for a three-insertion word.

## Statement

Let \(A\) be a fixed normalized scalar primary of positive dimension \(\Delta\), and let \(\mathcal H_A\) be its complete positive descendant module after null quotient. Write \(P_A\) for its orthogonal projection in the one-field Hilbert space \(\mathcal H\), and \(P_{A,n}\) for its level-\(n\) projection. Let \(\psi(e)\) be a fixed field component at a unit vector \(e\), with radial adjoint component \(\psi^\sharp(e)\).

For every \(b>0\), there is \(a_0<\infty\), depending on \(A,\psi,b\), such that

\[
e^{-bD}\psi^\sharp(e)e^{-aD}P_A
\tag{1}
\]

extends from finite descendants to a Hilbert–Schmidt operator whenever \(a>a_0\). Its adjoint is the bounded extension of the finite matrix

\[
L_{A;a,b}=P_Ae^{-aD}\psi(e)e^{-bD}.
\tag{2}
\]

Consequently, for \(\beta>b\), any \(u\in\mathcal H\), and finite input-energy cutoffs \(N<\Lambda\),

\[
\boxed{
\left\|P_Ae^{-aD}\psi(e)P_{(N,\Lambda]}e^{-\beta D}u\right\|
\leq \|L_{A;a,b}\|e^{-(\beta-b)N}\|u\|.
}
\tag{3}
\]

This is a bound in the entire output family \(\mathcal H_A\), not just in a finite output-energy space. The projection includes all scalar-primary descendants, including their nonzero spins.

The same result holds for a finite set of fixed scalar primaries, after increasing \(a_0\) and summing finitely many Hilbert–Schmidt bounds. No uniformity over an infinite primary set is claimed.

## Scalar coherent frame

Put \(\nu=(d-2)/2>0\). Scalar unitarity gives \(\Delta\geq\nu\), apart from the dimension-zero sector. At level \(n\), define

\[
v_n(\omega)=\frac{(\omega\cdot P)^n}{n!}|A\rangle,
\qquad \omega\in S^{d-1}.
\tag{4}
\]

The scalar two-point kernel gives

\[
\langle A|e^{u\cdot K}e^{v\cdot P}|A\rangle
=(1-2u\cdot v+u^2v^2)^{-\Delta}.
\tag{5}
\]

Setting \(u=t\omega\), \(v=s\eta\) and comparing powers of \(ts\) yields

\[
\langle v_n(\omega),v_n(\eta)\rangle
=C_n^\Delta(\omega\cdot\eta).
\tag{6}
\]

The Gegenbauer connection formula [DLMF 18.18.16](https://dlmf.nist.gov/18.18.E16), with \(\ell=n-2k\), is

\[
C_n^\Delta(t)
=\sum_{k=0}^{\lfloor n/2\rfloor}
\frac{\nu+n-2k}{\nu}
\frac{(\Delta)_{n-k}}{(\nu+1)_{n-k}}
\frac{(\Delta-\nu)_k}{k!}
C_{n-2k}^\nu(t).
\tag{7}
\]

Take normalized sphere measure. The degree-\(\ell\) spherical harmonic multiplicity is

\[
d_\ell=\frac{\ell+\nu}{\nu}C_\ell^\nu(1).
\]

The addition theorem and (7) therefore identify the nonzero eigenvalues of the coherent frame

\[
\mathcal S_n=\int_{S^{d-1}}
|v_n(\omega)\rangle\langle v_n(\omega)|\,d\omega
\tag{8}
\]

as

\[
\lambda_{n,k}
=\frac{(\Delta)_{n-k}}{(\nu+1)_{n-k}}
\frac{(\Delta-\nu)_k}{k!}.
\tag{9}
\]

One way to see the normalization is to first diagonalize the integral Gram kernel (6) on spherical harmonics. Its eigenvalue at spin \(\ell\) is the coefficient of \(C_\ell^\nu\) times \(C_\ell^\nu(1)/d_\ell\); this cancels the first factor in (7). The integral Gram operator and the finite-rank frame operator have the same nonzero eigenvalues. The vectors (4) span the whole level because powers of real linear forms span homogeneous symmetric tensors, followed by the conformal null quotient.

If \(\Delta>\nu\), put \(\alpha=\Delta-\nu>0\). Fixed-parameter gamma-ratio estimates give, uniformly for \(0\leq k\leq n/2\),

\[
\lambda_{n,k}\asymp_{A,d}
(n-k+1)^{\alpha-1}(k+1)^{\alpha-1}.
\tag{10}
\]

In particular,

\[
\mathcal S_n\geq c_A(n+1)^{-2}P_{A,n}
\quad\text{for some }c_A>0.
\tag{11}
\]

The exponent two is a convenient bound, not an optimal one. If \(\alpha\geq1\), the two factors in (10) are bounded below by positive constants. If \(0<\alpha<1\), they are bounded below by a constant times \((n+1)^{2\alpha-2}\), which is at least a constant times \((n+1)^{-2}\).

At the free-scalar endpoint \(\Delta=\nu\), only \(k=0\) survives the null quotient and

\[
\lambda_{n,0}=\frac{\nu}{\nu+n}.
\tag{12}
\]

Thus (11) also holds in the shortened module. A dimension-zero scalar has only its finite level-zero sector and causes no difficulty in the transfer statement.

## Analytic pair map

On finite descendants of \(A\), the expression

\[
T_b=e^{-bD}\psi^\sharp(e)
\]

is defined as a two-insertion Hilbert vector. To estimate it, consider the geometric pair-state map

\[
\Phi(y)=e^{-bD}\psi^\sharp(e)A(y)|0\rangle
\tag{13}
\]

near \(y=0\). This notation denotes the actual two-field configuration, not an application of an unproved closed operator to an infinite vector. After the common radial contraction, its two insertion points are strictly inside the unit ball and remain separated for small \(y\).

Explicitly, with \(\rho=e^{-b}\), define it as \(\rho^{\Delta_\psi+\Delta}|\psi^\sharp(\rho e)A(\rho y)\rangle\). No Hilbert state with a point insertion on the unit sphere is used before damping. Its \(n\)-th Taylor coefficient has the factor \(\rho^{\Delta_\psi+\Delta+n}\), which is precisely the finite-descendant matrix convention for \(T_bv_n\).

The scalar Gram kernel of \(\Phi(y)\) and \(\Phi(y')\) is a separated four-point function. It is positive and real analytic. The standard Hilbert-valued analytic-kernel argument recorded in [the multichannel note](multichannel-route.md) therefore gives a holomorphic extension of \(\Phi\) to a complex neighborhood of \(0\).

In particular, there are \(R>0\) and \(M<\infty\) such that

\[
\sup_{\omega\in S^{d-1},\,|t|\leq R}
\|\Phi(t\omega)\|\leq M.
\tag{14}
\]

Shrink \(R\) once so the closed complex circles lie inside the neighborhood. The Hilbert derivatives of this pair map coincide with descendant insertions by finite differences of its known low-point Gram kernel. Vector-valued Cauchy estimates thus give

\[
\|T_bv_n(\omega)\|\leq M R^{-n}
\qquad(n\geq0,\ \omega\in S^{d-1}).
\tag{15}
\]

Only a single fixed field label \(A\) is being varied through its descendants here. The existence of \(R,M\) does not assert common constants for different primary labels.

## Operator estimate

For each finite-dimensional level, combine (11) with (15). Taking the trace of \(T_b\mathcal S_nT_b^*\) gives

\[
\begin{aligned}
\|T_bP_{A,n}\|_{\mathrm{HS}}^2
&\leq c_A^{-1}(n+1)^2
\int\|T_bv_n(\omega)\|^2\,d\omega\\
&\leq c_A^{-1}M^2(n+1)^2R^{-2n}.
\end{aligned}
\tag{16}
\]

All operators in this line have a finite-dimensional input, so the trace operation requires no prior global boundedness of \(T_b\).

Since distinct levels are orthogonal,

\[
\|T_be^{-aD}P_A\|_{\mathrm{HS}}^2
\leq c_A^{-1}M^2e^{-2a\Delta}
\sum_{n\geq0}(n+1)^2(e^{-a}/R)^{2n}.
\tag{17}
\]

The right side is finite whenever \(e^{-a}<R\). This proves (1). Low-point radial Hermiticity identifies its adjoint matrix with (2) on finite-energy states, so (2) has the claimed bounded extension.

Finally, on finite input cutoffs,

\[
P_Ae^{-aD}\psi(e)P_{(N,\Lambda]}e^{-\beta D}u
=L_{A;a,b}\,
e^{-(\beta-b)D}P_{(N,\Lambda]}u.
\tag{18}
\]

The spectral bound on the right proves (3). No exchange of two infinite OPE sums is involved.

## Radial-phase consequence

Let \(u\) be an actual two-field state and let its contracted source be \(e^{-\beta D}u\), with \(\beta>b\). The complete scalar-family projection of the candidate triple coefficients, after the outgoing margin \(a\), is the genuine Hilbert vector

\[
c_A(t)=L_{A;a,b}
e^{-(\beta-b)D}e^{-itD}u.
\tag{19}
\]

Its components equal the original one-field probe coefficients by the single-pair OPE and (18). Moreover,

\[
\sup_{t\in\mathbb R}\|c_A(t)\|
\leq\|L_{A;a,b}\|\|u\|,
\tag{20}
\]

and (3) makes the canonical source tails converge in this entire output module uniformly in \(t\). Thus the Hilbert-tempered phase condition of [the radial-phase criterion](radial-phase-criterion.md) holds after projection onto any fixed finite collection of scalar primary modules, provided the outgoing radial margin is chosen sufficiently large for that collection.

This improves the earlier finite-output-energy estimate: infinitely many descendants are now controlled at once. The proof in this note does not prove the phase condition on the full output Hilbert space. The later general theorem removes the spin restriction and makes the sufficient margin primary independent; the uncontrolled infinite primary sum remains.

The result therefore does not remove the central uniformity problem. It does rule out attributing the unresolved scalar-family estimate merely to the number of descendant levels of one fixed scalar primary. Any completion mechanism must remain compatible with (3) and (20), in addition to the earlier fixed-energy estimates and the exact conformal descendant intertwiners.
