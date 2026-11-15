# Mixed crossing and incoming energy

Status: the exponential incoming-energy bound remains unproved. This note gives an exact crossed-channel reduction, explains why the positive unitarity gap does not close it, and records a crossing-compatible obstruction to a purely collinear argument. The [fixed higher-point proposition](../input/108-higher-point-cft-reflection-positivity.md) remains unresolved. Recorded 2026-11-15; these are research derivations, not independently reviewed results.

## Scope

The input is exactly Section 2.3 of the [locked Kravchuk–Qiao–Rychkov source](../input/arxiv-2104.02090v2/source/paper2.tex), with its primary, descendant, adjoint, and single-pair OPE conventions. The available Hilbert space contains the one-insertion conformal modules and the established two-insertion vectors. No stress tensor, finite partition function, higher-point positivity, or energy bound is assumed.

Write \(D\) for radial energy and fix a scalar primary \(\psi\) of dimension \(\delta\). The target from [the conformal transition estimate](conformal-bound.md) is

\[
\|e^{-aD}\psi(e)P_{[m,m+1)}\|
\leq C_a e^{\kappa m}.
\tag{1}
\]

The constant may depend on the actual theory and on \(\psi\). This distinction is essential: a family with unbounded constants across different theories does not disprove (1) in any fixed theory.

## Operator formulation

For a fixed \(a>0\), (1) for some finite \(\kappa\) is equivalent, up to a change in the damping exponent, to boundedness of

\[
e^{-aD}\psi(e)e^{-bD}
\tag{2}
\]

for some \(b>0\), initially on the finite-energy core.

Indeed, if (2) has norm at most \(B\), its restriction to the \(m\)-th shell gives (1) with bound \(B e^{b(m+1)}\). Conversely, (1) and \(b>\kappa\) imply

\[
\begin{aligned}
\|e^{-aD}\psi(e)e^{-bD}v\|
&\leq C_a\sum_{m\geq0}e^{-(b-\kappa)m}\|P_{[m,m+1)}v\|\\
&\leq \frac{C_a}{\sqrt{1-e^{-2(b-\kappa)}}}\|v\|.
\end{aligned}
\tag{3}
\]

No estimate of the dimension of a shell is needed. This is a useful formulation of the missing theorem: individual matrix-element estimates, followed by a sum over a potentially very large shell, are a weaker result.

For a normalized scalar primary \(H\) of dimension \(h\), the known radial identity gives, with \(r=e^{-2a}\),

\[
\|e^{-aD}\psi(e)|H\rangle\|^2
=r^{h+\delta}
\langle H^\dagger(\infty)\psi^\dagger(e)\psi(re)H(0)\rangle.
\tag{4}
\]

Thus already the primary restriction asks for a uniform exponential bound in \(h\) on a mixed four-point function at one fixed interior geometry. The full shell statement also requires arbitrary normalized finite combinations and descendants.

## Crossed Cauchy–Schwarz

There is a clean exact version of the proposed crossed-channel estimate. For \(0<\rho<1\) and a Hermitian scalar primary \(A\), define the two-insertion vector

\[
U_A(\rho)=A(-\rho e)A(\rho e)|0\rangle.
\]

The four-point theorem puts this vector in the established Hilbert space. Radial adjunction gives

\[
K_{A,B}(\rho)
=\langle U_A(\rho),U_B(\rho)\rangle
=\rho^{-4\Delta_A}
\langle A(-\rho^{-1}e)A(\rho^{-1}e)
B(-\rho e)B(\rho e)\rangle.
\tag{5}
\]

The low-point Hilbert Cauchy–Schwarz inequality therefore yields

\[
|K_{H,\psi}(\rho)|^2
\leq K_{H,H}(\rho)K_{\psi,\psi}(\rho).
\tag{6}
\]

The same statement holds with the conjugations appropriate to complex scalar fields. It requires no six-point positivity.

Any real collinear configuration with the \(\psi\)-pair between the \(H\)-pair can be put in the form (5) by a conformal transformation. At a fixed noncoincident configuration its scalar covariance factors are constants raised to powers linear in \(h\) and \(\delta\). Consequently, those factors contribute at most an explicit exponential in \(h\); they are not the unresolved growth.

The unresolved factor is exactly \(K_{H,H}(\rho)\). Knowing the complete \(\psi\) four-point function fixes \(K_{\psi,\psi}\), but leaves the heavy four-point norm in (6). A bound

\[
K_{H,H}(\rho)\leq C_\rho e^{c_\rho h}
\tag{7}
\]

for every normalized scalar primary would make this route effective for scalar-primary inputs. Neither the stated axioms nor (6) provide (7). Reapplying Cauchy–Schwarz to that heavy norm produces the same problem.

This reduction also explains a limitation of coefficient-level mixed bootstrap bounds. In the crossed OPE, products \(f_{\psi\psi O}f_{HHO}\) are controlled by the positive matrix with diagonal entries \(|f_{\psi\psi O}|^2\) and \(|f_{HHO}|^2\). Bounding the first diagonal entry leaves the second unknown. Positivity of the matrix is precisely the geometric-mean estimate, rather than an independent upper bound on the second entry.

## Gap and a crossing derivative

For illustration, restrict to a normalized Hermitian scalar \(H\) and a sector in which the identity is the sole dimension-zero field. Set

\[
F_H(x)=\langle H(\infty)H(1)H(x)H(0)\rangle
=x^{-2h}\sum_E p_E x^E,
\qquad p_E\geq0,\quad p_0=1.
\tag{8}
\]

The coefficients here are actual collinear radial-state weights. Absolute convergence on a larger compact subinterval justifies differentiating the positive power series at \(x=1/2\). Crossing gives \(F_H(x)=F_H(1-x)\), and hence

\[
\sum_{E>0}(E-2h)p_E2^{-E}=2h.
\tag{9}
\]

Terms above \(2h\) have the sign useful for an upper bound; terms below \(2h\) have the opposite sign. A positive lower bound on nonzero dimensions does not remove the interval between that lower bound and \(2h\) as \(h\) grows. Moving to better radial coordinates improves the numerical threshold, but does not by itself bound the low contributions. The critical-dimension analysis in [Lin–Shao–Simmons-Duffin–Wang–Yin, Section 8](https://arxiv.org/pdf/1511.04065) explicitly distinguishes absolute bounds from bounds relative to uncontrolled lower-dimensional contributions.

The same issue appears directly in the crossed collision estimate. A positive gap \(\gamma\) supplies a remainder of the form

\[
\left|\varepsilon^{2\delta}F_H(1-\varepsilon)-Q_H\right|
\leq B_H\varepsilon^\gamma.
\tag{10}
\]

It gives an onset of order \(B_H^{-1/\gamma}\), once \(B_H\) is known. It does not bound \(B_H\) as \(h\) grows. In particular a lower bound on \(\gamma\) supplies no lower bound of exponential size for that onset without a growth estimate on \(B_H\). Equation (9) demonstrates the elementary sign obstruction; it does not prove that every more sophisticated higher-dimensional functional must fail.

## Exact collinear obstruction

The [companion construction](mixed-crossing-example.md) proves a stronger obstruction than a positive expansion in arbitrary powers. In the ordered one-dimensional \(SL(2)\) bootstrap, let the external dimension be \(h>0\), and let

\[
k_{2q}(z)=z^q{}_2F_1(q,q;2q;z).
\]

The homogeneous crossing solution

\[
\mathcal H_h(z)=\left(\frac{z}{1-z}\right)^h
\tag{11}
\]

has the exact expansion

\[
\mathcal H_h(z)=
\sum_{n=0}^{\infty}
\frac{(h)_n^2}{n!(2h+n-1)_n}
k_{2(h+n)}(z),
\qquad 0<z<1.
\tag{12}
\]

Every coefficient is positive. The \(n=0\) coefficient is interpreted as one. The companion note proves (12) by a finite coefficient identity and a beta integral, and proves convergence. Thus all \(SL(2)\) descendants are included.

Adding \(\lambda\mathcal H_h\), for any \(\lambda\geq0\), to the ordinary generalized-free identical-scalar solution preserves crossing, positive block coefficients, identity coefficient one, and a positive gap. Its value at any fixed interior \(z\) is unbounded as \(\lambda\) grows. One may choose \(h\) above any specified positive lower gap. Therefore collinear \(SL(2)\) crossing, full \(SL(2)\) descendant relations, and a positive gap alone do not give a universal heavy self-correlator bound.

This is a genuine four-point crossing subproblem, not a complete CFT hierarchy and not a construction in \(d\geq3\). It does not implement the organization of collinear states into higher-dimensional conformal multiplets, or the additional Euclidean permutation and angular constraints. It also concerns a universal bound across solutions, while (1) permits theory-dependent constants.

## A failed four-dimensional extension

The higher-dimensional qualification is substantive. Consider the simple fully crossing-symmetric homogeneous function

\[
\mathcal T_\alpha(u,v)=u^\alpha v^{-\alpha/2},
\qquad h=\frac{3\alpha}{2},\qquad \alpha>1,
\tag{13}
\]

for identical external scalars of dimension \(h\) in four dimensions. It obeys both

\[
v^h\mathcal T_\alpha(u,v)=u^h\mathcal T_\alpha(v,u),
\qquad
\mathcal T_\alpha(u/v,1/v)=\mathcal T_\alpha(u,v).
\]

Nevertheless, its full conformal-block expansion is not positive. Use the [Dolan–Osborn four-dimensional block](https://arxiv.org/abs/hep-th/0011040), with positive scalar normalization,

\[
g_{\Delta,\ell}(z,\bar z)=
\frac{z\bar z}{z-\bar z}
\left[k_{\Delta+\ell}(z)k_{\Delta-\ell-2}(\bar z)
-(z\leftrightarrow\bar z)\right].
\tag{14}
\]

Put \(f(z)=z^\alpha(1-z)^{-\alpha/2}\) and \(g(z)=f(z)/z\). Expand them in the triangular one-variable bases

\[
f(z)=\sum_{n\geq0}f_n k_{2(\alpha+n)}(z),
\qquad
g(z)=\sum_{n\geq0}g_n k_{2(\alpha-1+n)}(z).
\]

The first coefficients are

\[
f_0=g_0=1,\qquad f_1=0,\qquad g_1=\frac12,
\qquad g_2=\frac{\alpha^2}{8(2\alpha-1)}.
\tag{15}
\]

Since

\[
\frac{z-\bar z}{z\bar z}\mathcal T_\alpha
=f(z)g(\bar z)-g(z)f(\bar z),
\]

the leading scalar block has \(\Delta=2\alpha\) and coefficient one, whereas the scalar block at \(\Delta=2\alpha+2\) has coefficient

\[
f_1g_1-g_2f_0
=-\frac{\alpha^2}{8(2\alpha-1)}<0.
\tag{16}
\]

All quantities in this calculation are determined by finite Taylor coefficients. A symbolic expansion through further orders was used to discover the sign; (15)–(16) are the exact derivation. Full permutation symmetry and an admissible positive leading exchanged dimension therefore do not repair this simple lift. It is excluded at the next scalar family by the descendant structure.

## Finite central example

There is also an exact \(d\geq3\) finite-central-sector construction, with a different limitation. It applies when additional dimension-zero sectors are allowed, as in the explicit positive two-point-form interpretation discussed in [the CFT consistency note](cft-specific-route.md); it is not a unique-vacuum example. The [companion note](mixed-crossing-example.md) constructs finite positive direct sums of a free scalar system for which the fixed field's entire two-, three-, and four-point functions, its dimension, the heavy input dimension, and the dimension-zero multiplicity are constant, while a normalized mixed coefficient grows without bound.

All crossing equations, all descendants, and the complete single-pair OPE hierarchy are genuine in that family. The large coefficient is carried by a rare central sector: the norm of the dimension-zero OPE coefficient \(a_\psi\) grows. Its vacuum first and second moments remain fixed, so these are not enough to control its action on every normalized incoming field. The heavy self-correlator on the right side of (6) grows at exactly the required rate.

This excludes a bound whose only inputs are the fixed light field's self-correlators through four points and the external dimensions. It does not exclude a bound depending on \(\|a_\psi\|\), and does not address a fixed normalized central sector. Turning the family into an infinite direct sum violates local finiteness at dimension zero.

## Remaining target

No argument here establishes (1), an exponential collision onset, or a six-point positive seed. The precise remaining possibility is a higher-dimensional mixed crossing estimate which controls normalized heavy four-point norms or the full shell matrix, after retaining the bounded finite central action. Such an estimate must use more than a scalar collinear positive gap and must keep explicit dependence on growing incoming dimension.

A nearby theorem does not remove this requirement: [Carpi–Tomassini, Definition 3.16 and Proposition 3.17](https://arxiv.org/abs/2303.14097) introduce exponential zero-mode energy boundedness for simple unitary vertex operator algebras and prove it under \(C_2\)-cofiniteness using a convergent trace. This is a useful comparison, but its chiral algebra and finiteness input are absent here. Neither it nor the calculations above justify adding an energy or spectral-density assumption to the fixed proposition.
