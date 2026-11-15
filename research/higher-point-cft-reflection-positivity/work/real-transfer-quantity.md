# Real four-point transfer quantity

Status: an unconditional refinement of [the finite-level transfer reduction](finite-level-transfer.md), obtained on 2026-11-15; not independently reviewed. The complex supremum in that reduction can be bounded by a finite sum of four-point values at one fixed real configuration, with an arbitrarily small exponential loss in the primary dimension. The weighted sum of these real quantities over primary labels remains unproved, so the fixed higher-point proposition is still unresolved.

The argument also gives a direct, representation-uniform complex neighborhood for translated two-field Hilbert vectors. Its radius depends on the outgoing radial margin. It uses the positive one-field conformal modules and established four-point positivity, without a spectral-density hypothesis or a bounded point field on the whole Hilbert space.

The subsequent [primary-band refinement](primary-band-transfer.md) applies this argument in operator norm to a whole finite primary collection, avoiding a trace or multiplicity factor. Its positive comparison model shows that the absolute individual-family criterion below can fail at every margin in an arbitrary primary basis, even when the actual Hilbert sum converges orthogonally. The criterion remains sufficient; the interval norm is the preferable basis-independent target.

## Statement

Let \(\Psi=(\psi_1,\ldots,\psi_r)\) be a fixed finite primary rotation multiplet, with the adjoint multiplet included if needed. Put \(N=2(d-1)\), and, for a primary family \(A\), let

\[
\mathcal E_A=\bigoplus_{n=0}^{N}\mathcal H_{A,n}.
\]

For \(b>0\), define

\[
Q_A(\Psi,b)
=\sum_{j=1}^r
\|e^{-bD}\psi_j(e)P_{\mathcal E_A}\|_{\mathrm{HS}}^2.
\tag{1}
\]

This is finite: its input space is finite dimensional, and each input is a normalized finite descendant. Each summand is a sum of actual four-point squared norms at the same real radial configuration. No complex supremum or infinite descendant sum occurs in (1).

For every \(b,\eta>0\), there are \(R>0\) and \(C<\infty\), independent of \(A\), such that the translated pair maps satisfy

\[
\sup_{|y_\mu|\leq R}
\|e^{-bD}\psi_j(e)e^{y\cdot P}P_{\mathcal E_A}\|_{\mathrm{HS}}^2
\leq C e^{2\eta\Delta_A}Q_A(\Psi,b/2).
\tag{2}
\]

The expression on the left denotes the holomorphic continuation of the actual pair map, rather than a presupposed composition of unbounded operators. The constant can depend on the fixed multiplet and on \(d,b,\eta\).

Combining (2) with the finite-level frame gives, for all sufficiently large \(a\), with a threshold independent of \(A\),

\[
\boxed{
\|e^{-bD}\psi_j(e)e^{-aD}P_A\|_{\mathrm{HS}}
\leq C' e^{-(a-\eta)\Delta_A}
\sqrt{Q_A(\Psi,b/2)}.
}
\tag{3}
\]

The representation dependence on the right is now entirely in a fixed finite number of normalized levels at a real four-point configuration, and in the displayed primary dimension.

## Uniform conformal generator estimate

For a real unit direction \(e\), the operators \(P_e,K_e,D\), with \(P_e^*=K_e\), form a positive-energy \(\mathfrak{sl}_2\) representation. It decomposes algebraically into orthogonal lowest-weight strings: at each finite-dimensional energy space, take the orthogonal complement of the range of \(P_e\) from the preceding energy. That complement is killed by \(K_e\); iterating upward accounts for every finite-energy vector. Local finiteness makes the descending induction finite below any fixed energy.

If such a string has lowest weight \(h\geq0\), then at energy \(E=h+n\),

\[
\|P_e\|^2=(n+1)(2h+n)
=E(E+1)-h(h-1)
\leq(E+1/2)^2.
\tag{4}
\]

For \(h=0\), the string is trivial after the positive null quotient. Thus (4) is valid uniformly over all modules. With \(|z|_1=\sum_\mu|z_\mu|\), it implies

\[
\|(z\cdot P)^mP_E\|
\leq |z|_1^m(E+1/2)_m,
\tag{5}
\]

where \(P_E\) is the full energy projection. No multiplicity enters this operator-norm estimate.

Fix \(0<c<b\), put \(\varepsilon=b-c\), and choose \(0<t<1-e^{-\varepsilon}\). Since

\[
\frac{(E+1/2)_m}{m!}
\leq t^{-m}(1-t)^{-E-1/2},
\]

and the \(m\)-th term sends energy \(E\) to \(E+m\),

\[
\left\|
e^{-bD}\frac{(z\cdot P)^m}{m!}e^{cD}
\right\|
\leq (1-t)^{-1/2}
\left(\frac{e^{-b}|z|_1}{t}\right)^m.
\tag{6}
\]

The omitted factor \([e^{-\varepsilon}/(1-t)]^E\) is at most one. Therefore the series defines a bounded, operator-norm holomorphic map

\[
\mathcal A_{b,c}(z)
=e^{-bD}e^{z\cdot P}e^{cD},
\qquad
\|\mathcal A_{b,c}(z)\|
\leq\frac{(1-t)^{-1/2}}{1-e^{-b}|z|_1/t}
\tag{7}
\]

for \(e^{-b}|z|_1<t\). Equation (7) is a statement about its bounded extension from finite-energy inputs; it does not define an undamped translation on arbitrary Hilbert vectors.

There is a parallel rotation estimate. Every rotation type at energy \(E=\Delta_A+n\) has first highest-weight coordinate at most \(\Delta_A+n\), by \(h_1\leq\Delta_A\) and the vector tensor-product rule. Hence

\[
\|M_{\mu\nu}P_E\|\leq E.
\tag{8}
\]

Here the rotation generators are anti-Hermitian, so the norm is unchanged upon multiplication by \(i\). Consequently, for a complex dilation and rotation sufficiently close to the identity, represented by \(G(y)\),

\[
\|G(y)^{\pm1}P_E\|
\leq e^{c_d|y|E}.
\tag{9}
\]

The maps used below preserve every energy space and every complete primary family. The constant in (9) depends only on the chosen local group coordinate chart and on dimension.

## Moving a complex insertion to a real point

Set \(x(y)=e-y\). For small complex \(y\), choose the analytic branches

\[
r(y)=\sqrt{x(y)\cdot x(y)},\qquad v(y)=x(y)/r(y),
\qquad r(0)=1.
\]

There is an analytic complex rotation \(R(y)\) with \(R(y)e=v(y)\) and \(R(0)=I\). For example, with \(c=e\cdot v\) and \(Z=ve^{\mathsf T}-ev^{\mathsf T}\),

\[
R=I+Z+\frac{Z^2}{1+c}
\]

has these properties near \(y=0\). The dilation by \(r(y)\), followed by \(R(y)\), maps \(e\) to \(x(y)\). Let \(G(y)\) be its action on the positive conformal modules. Equation (9) follows directly by writing this action as the exponential of \((\log r)D\) and the small complex rotation logarithm.

Conformal covariance of the fixed external multiplet has the local form

\[
\psi_j(e-y)
=\sum_{\ell=1}^r a_{j\ell}(y)
G(y)\psi_\ell(e)G(y)^{-1},
\tag{10}
\]

with analytic coefficients \(a_{j\ell}\), uniformly bounded on a sufficiently small closed neighborhood. These coefficients include the scaling factor \(r^{-\Delta_\psi}\) and the finite external rotation matrix. Their bounds can depend on \(\Psi\), which is fixed throughout.

Translation covariance then gives the formal finite-field identity

\[
\begin{aligned}
e^{-bD}\psi_j(e)e^{y\cdot P}v
&=e^{-bD}e^{y\cdot P}\psi_j(e-y)v\\
&=\sum_\ell a_{j\ell}(y)
\mathcal B(y)
\bigl[e^{-(b/2)D}\psi_\ell(e)G(y)^{-1}v\bigr],
\end{aligned}
\tag{11}
\]

where

\[
\mathcal B(y)=e^{-bD}e^{y\cdot P}G(y)e^{(b/2)D}.
\tag{12}
\]

The right side has a direct Hilbert-space meaning. To bound (12), insert a margin \(c=3b/4\):

\[
\mathcal B(y)
=\mathcal A_{b,c}(y)
\bigl[e^{-cD}G(y)e^{(b/2)D}\bigr].
\tag{13}
\]

For small enough \(y\), the second factor is a contraction by (9), because \(c_d|y|\leq b/4\). The first factor is bounded uniformly by (7). Thus \(\sup_y\|\mathcal B(y)\|<\infty\), independently of all primary labels. On a slightly smaller neighborhood these factors are operator-norm holomorphic; the strict damping margin controls each differentiated energy factor.

For finite-energy \(v\), \(G(y)^{-1}v\) remains in a fixed finite-dimensional energy space. The bracket in (11) is therefore an analytic finite linear combination of genuine damped two-field vectors. For real \(y\), equation (11) agrees with the actual translated pair. This can be checked against every finite-energy one-field probe: moving the translation to the probe involves \(e^{y\cdot K}\), a finite sum because lowering strictly decreases energy, and the resulting equality is precisely ordinary finite-field covariance. Both sides are Hilbert vectors by four-point positivity, so equality against the dense probe space proves equality in \(\mathcal H\).

It follows that the right side of (11) is a Hilbert-valued holomorphic extension of the real pair map on a common neighborhood. This argument supplies the complex neighborhood directly and does not require exchanging a field with an infinite OPE.

## Bounding the finite-level map

On \(\mathcal E_A\), equation (9) gives

\[
\|G(y)^{-1}P_{\mathcal E_A}\|
\leq e^{c_d|y|(\Delta_A+N)}.
\tag{14}
\]

Choose a closed polydisk small enough for the preceding bounds and for \(c_d|y|\leq\eta\). Apply the Hilbert–Schmidt ideal inequality to (11), and apply finite-dimensional Cauchy–Schwarz to its multiplet sum. Equations (1), (13), and (14) yield

\[
\|e^{-bD}\psi_j(e)e^{y\cdot P}P_{\mathcal E_A}\|_{\mathrm{HS}}^2
\leq C_0 e^{2\eta(\Delta_A+N)}Q_A(\Psi,b/2).
\tag{15}
\]

Absorbing the dimension-only fixed-level factor \(e^{2\eta N}\) into the constant proves (2).

Now apply equation (13) of [the finite-level reduction](finite-level-transfer.md), using this closed polydisk radius \(R\). For \(e^{-a}\leq R\),

\[
\begin{aligned}
\|e^{-bD}\psi_j(e)e^{-aD}P_A\|_{\mathrm{HS}}^2
&\leq C e^{-2(a-\eta)\Delta_A}Q_A(\Psi,b/2)
\left(1+e^{-2aN}\frac d{d-2}\right).
\end{aligned}
\tag{16}
\]

Since \(a>0\), the last factor is bounded by a dimension-only constant. This proves (3). Taking \(R\) smaller makes \(\eta\) arbitrarily small, at the cost of a larger sufficient incoming radial margin.

## Actual-source criterion

For an actual pair state \(u\), the complete-primary vectors

\[
V_A=e^{-bD}\psi_j(e)e^{-aD}P_Au
\]

therefore satisfy

\[
\|V_A\|
\leq C' e^{-(a-\eta)\Delta_A}
\sqrt{Q_A(\Psi,b/2)}\,\|P_Au\|.
\tag{17}
\]

In particular,

\[
\boxed{
\sum_A e^{-(a-\eta)\Delta_A}
\sqrt{Q_A(\Psi,b/2)}\,\|P_Au\|<\infty
}
\tag{18}
\]

would give absolute Hilbert convergence and the six-point conclusion on the contracted seed by [the primary-iterate theorem](primary-iterate.md).

Equation (18) is a sufficient target, not a consequence established here. It may discard cancellations among primary families. The current four-point crossing bounds control \(Q_A\) for each fixed \(A\), but do not yet control its growth jointly with the actual source coefficient \(\|P_Au\|\).

The reduction does not replace the missing bound by a thermal trace or a sum over unused sectors. It retains the source weights, and it leaves normalized low-level near-shortening effects visible in \(Q_A\). Its new content is that arbitrary complex neighborhoods and arbitrarily high descendant levels can both be removed from the remaining quantitative target.
