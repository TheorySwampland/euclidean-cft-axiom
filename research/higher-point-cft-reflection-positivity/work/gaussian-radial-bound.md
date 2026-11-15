# A radial point bound from the Gaussian smeared estimate

Status: a field-specific radial operator bound under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. A real scalar with an exact generalized-free self-four-point function has polynomial radially damped point-field norms on incoming energy intervals, with no state-count factor. This holds also at the scalar unitarity bound, using the separate harmonic argument there. The unrestricted higher-point proposition is not settled.

## Statement

Let \(\psi\) be a real scalar primary, with positive normalized two-point function and exactly generalized-free self-four-point function. Let \(D\) be radial energy on the positive one-field Hilbert space, \(\mathcal D\) its algebraic finite-energy domain, and \(e\in S^{d-1}\). For every \(b>0\), the canonical matrix map \(T_b=e^{-bD}\psi(e)\), initially on \(\mathcal D\), satisfies

\[
\boxed{
\|T_b P_{[L,L+1)}\|\leq C_b(1+L)^M,
\qquad L\geq0.
}
\tag{1}
\]

The exponent \(M\) can be chosen independently of \(b\), while \(C_b\) is locally bounded for \(b>0\). Consequently, for every \(a,b>0\),

\[
\boxed{e^{-bD}\psi(e)e^{-aD}\text{ extends to a bounded operator on }\mathcal H.}
\tag{2}
\]

The same conclusion holds for every fixed finite descendant of \(\psi\). The bounds concern arbitrary incoming primaries, spins, descendants and multiplicities, not only the \(\psi\)-generated subspace.

For \(\delta>1/2\), the input is [the unfiltered Minkowski smeared estimate](gaussian-smeared-bound.md). The only remaining allowed positive scalar dimension at or below one half is \(d=3,\delta=1/2\), and [the harmonic free-scalar theorem](free-scalar-transfer.md) already gives (1) there. A position-independent dimension-zero scalar instead has a finite central action, as established in [the local-algebra note](cft-specific-route.md).

## A global cylinder test bound

Write \(T_f\) for the original closed cylinder smearing with

\[
f\in\mathscr T=\mathcal S\bigl(\mathbb R_t;C^\infty(S^{d-1})\bigr).
\]

There is a continuous Schwartz seminorm \(s\), of finite order, such that

\[
\|T_f u\|\leq C s(f)\|(1+D)u\|,
\qquad u\in\mathcal D.
\tag{3}
\]

To see this, first fix a compact coordinate patch strictly inside one Minkowski diamond. The inverse of the conformal test transformation

\[
J_\delta f_M=q^{\delta-d}f_M(X)
\]

maps smooth tests supported in that patch continuously to compactly supported Minkowski tests. Its Fourier seminorm in the smeared theorem is bounded by finitely many ordinary derivatives on the compact patch. The estimate

\[
\|H_Mu\|\leq C\|(1+D)u\|,
\qquad u\in\mathcal D,
\]

therefore proves (3) for such tests.

Take finitely many rotated patches to cover the sphere and integer time translates to cover the time line. Choose a smooth locally finite partition of unity with uniform derivative bounds. Time translations and spatial rotations commute with \(D\); the closed-field covariance theorem transports the compact-patch estimate with the same constant. The sum of the patch seminorms is bounded by a global Schwartz seminorm: use, for example, a time weight \((1+|t|)^2\) in addition to the finitely many required derivatives, and sum \((1+|n|)^{-2}\).

The partition sum converges in \(\mathscr T\). On each fixed input in \(\mathcal D\), the already established cylinder distribution is continuous in this topology. Thus the norm-convergent sum of the bounded patch maps equals the original \(T_f u\), proving (3). Since \(T_f\) is closed and finite-energy cutoffs are a core for \(D\), (3) also extends to \(\operatorname{Dom}D\).

For definiteness, after increasing an integer \(r\), one may bound \(s(f)\) by a constant times

\[
\max_{0\leq a,j,c\leq r}
\sup_{t,\Omega}(1+|t|)^a
\bigl|\partial_t^j\nabla_\Omega^c f(t,\Omega)\bigr|.
\tag{4}
\]

Local angular frames or rotation derivatives can be used in this expression.

## The angular cutoff

For homogeneous \(u\in\mathcal H_h\) and \(v\in\mathcal H_E\), set

\[
M_{vu}(\Omega)=\langle v|\psi(\Omega)|u\rangle.
\]

Its spherical harmonic expansion has no degree greater than \(E+h\):

\[
M_{vu}\in\bigoplus_{\ell\leq E+h}\mathcal Y_\ell.
\tag{5}
\]

Indeed, every rotation type at conformal energy \(h\) has largest highest-weight component at most \(h\). For a primary this follows from its unitary conformal representation bound, including the scalar and shortened cases; each translation raises the energy by one and can raise that component by at most one. The tensor product of the rotation types of \(v\) and \(u\) therefore has largest component at most \(E+h\). Scalar functions on the sphere contain precisely the symmetric traceless types \(\mathcal Y_\ell\). Equivariance of the matrix coefficient gives (5). This is a representation bound, not a count of CFT states.

Choose a smooth real \(\chi\) on \([0,\infty)\), equal to one on \([0,1]\) and zero on \([2,\infty)\). For a real orthonormal spherical harmonic basis, define

\[
K_R(e,\Omega)
=\sum_{\ell,m}\chi(\ell/R)Y_{\ell m}(e)Y_{\ell m}(\Omega),
\qquad R\geq1.
\tag{6}
\]

Integration against this kernel evaluates every harmonic polynomial of degree at most \(R\) at \(e\). Each derivative in \(\Omega\) and \(R\) has a polynomial bound in \(R\), uniformly in \(e,\Omega\). For completeness, the degree-\(\ell\) dimension is \(O((1+\ell)^{d-2})\); the addition formula and the rotation-generator bounds give

\[
\left|\nabla_\Omega^c\sum_mY_{\ell m}(e)Y_{\ell m}(\Omega)\right|
\leq C_c(1+\ell)^{d-2+c}.
\tag{7}
\]

An \(R\)-derivative of \(\chi(\ell/R)\), supported where \(\ell\leq2R\), costs at most another fixed power of \(R\). Summing the finite angular levels proves the asserted polynomial estimate, for every fixed derivative order. Smoothness in \(R\) follows because the infinite expression is locally a finite smooth sum.

## One test for an entire incoming interval

Fix \(b>0\), \(L\geq0\), and a smooth function \(\eta\) equal to one on \([-1,\infty)\) and zero on \(( -\infty,-2]\). With Fourier convention \(\widehat f(\omega)=\int e^{i\omega t}f(t)\,dt\), define

\[
\widehat f_L(\omega,\Omega)
=\eta(\omega+L)e^{-b(\omega+L)}
K_{\omega+2L+4}(e,\Omega).
\tag{8}
\]

The expression is set to zero where \(\eta\) vanishes; its kernel radius is at least \(L+2\) throughout its nonzero support. It is a Schwartz function of \(\omega\), smooth in angle, and hence defines a test in \(\mathscr T\).

For an actual transition from \(h\in[L,L+1)\) to \(E\geq0\), its time frequency is \(\omega=E-h\). Then

\[
\omega+L\geq-1,
\qquad
\omega+2L+4>E+h.
\tag{9}
\]

Thus \(\eta=1\) and the angular kernel exactly reproduces (5). The canonical matrix entries give

\[
T_{f_L}P_{[L,L+1)}
=e^{-bD}\psi(e)e^{b(D-L)}P_{[L,L+1)}.
\tag{10}
\]

Both sides are well-defined Hilbert vectors on this finite-dimensional input space: the left by the cylinder construction, the right by the ordinary two-insertion norm. Equality of every finite-energy matrix entry therefore proves equality of the vectors. No point-field domain on an infinite input space is assumed here.

For the seminorm in (4), there is a fixed \(M_0\) such that

\[
s(f_L)\leq C_b(1+L)^{M_0}.
\tag{11}
\]

To check this explicitly, put \(v=\omega+L\). The support is \(v\geq-2\), the radius is \(R=v+L+4\), and \(\omega=v-L\). Fourier inversion and integration by parts bound each expression in (4) by finitely many integrals

\[
\int_{-2}^{\infty}
\left|\partial_v^a\left[
(v-L)^j\nabla_\Omega^c
\bigl(\eta(v)e^{-bv}K_{v+L+4}(e,\Omega)\bigr)
\right]\right|\,dv.
\tag{12}
\]

Every kernel derivative is polynomial in \(1+L+|v|\); derivatives of \(\eta\) have compact support; the exponential controls the positive \(v\) tail. This proves (11), locally uniformly in the positive damping parameter.

Finally, undo the bounded input factor in (10):

\[
T_bP_{[L,L+1)}
=T_{f_L}e^{-b(D-L)}P_{[L,L+1)}.
\tag{13}
\]

That input factor has norm at most one. Equations (3), (11), and \(1+D<L+2\) on the interval prove (1), with \(M=M_0+1\).

## Infinite inputs and descendant

Decompose an input into integer unit intervals. Equation (1) and Cauchy–Schwarz give, on the finite-energy domain,

\[
\begin{aligned}
\|T_be^{-aD}u\|
&\leq C_b\sum_{m\geq0}(1+m)^M e^{-am}
\|P_{[m,m+1)}u\|\\
&\leq C_b\left(\sum_{m\geq0}(1+m)^{2M}e^{-2am}\right)^{1/2}\|u\|.
\end{aligned}
\tag{14}
\]

This proves (2) and norm convergence of every canonical total-energy truncation after the incoming damping. The same proof controls partial intervals and arbitrary orthogonal subprojections within them.

For a fixed angular descendant, replace the evaluation kernel in (6) by its corresponding derivative in \(e\). For a fixed cylinder time derivative, multiply (8) by a fixed power of \(\omega\), up to the Fourier factor. Their seminorms still grow polynomially in \(L\). Euclidean derivatives at radius one are finite linear combinations of these angular and radial-time derivatives, with the scalar conformal factor included. Thus every finite descendant obeys the same form of estimate, with constants and a polynomial degree depending on its derivative order.

In particular, for any annulus \(R_{\rm in}<r<R_{\rm out}\), the canonical transfer

\[
\begin{aligned}
\mathcal A_\psi(R_{\rm out};r,\Omega;R_{\rm in})
&=R_{\rm out}^{-D}\psi(r\Omega)R_{\rm in}^{D}\\
&=r^{-\delta}
e^{-\log(R_{\rm out}/r)D}\psi(\Omega)
e^{-\log(r/R_{\rm in})D}
\end{aligned}
\tag{15}
\]

extends boundedly to all of \(\mathcal H\). The first line is matrix notation, not a product of separately defined unbounded operators. Rotation covariance makes the estimates uniform in \(\Omega\). Positive annular margins and compact variation of the radii give locally uniform bounds.

These are the bounds needed to pass canonical pair OPE truncations through any finite sequence of such annuli. The separate [bounded-insertion argument](bounded-insertion-positivity.md) records how the single-pair axioms then identify the resulting vectors with the prescribed higher correlators, rather than merely constructing alternative positive functions.
