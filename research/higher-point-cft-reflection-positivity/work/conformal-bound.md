# Conformal transition bound

Status: a quantitative four-point consequence is derived below; the [fixed higher-point proposition](../input/108-higher-point-cft-reflection-positivity.md) remains unresolved. Recorded 2026-11-15. The result controls arbitrarily high outgoing energy for a fixed finite collection of incoming scalar primaries. It does not control the estimate uniformly when that incoming collection grows.

The argument uses the actual primary three-point functions, their descendant coefficients, and the crossed single-pair OPE. It does not revisit the refuted abstract positivity lemma and does not assume a stress tensor, an energy bound, a partition function, or higher-point positivity.

The later [cylinder-boundary extension](cylinder-boundary.md) proves the same outgoing polynomial bound on every fixed finite-energy input space, including arbitrary spin and descendants. It uses the subsequently established four-point spectator differentiation theorem. It also constructs Hilbert-valued cylinder time distributions on that finite-input domain; the constants remain uncontrolled as the input cutoff grows.

## Input

The source is [Kravchuk–Qiao–Rychkov v2](../input/arxiv-2104.02090v2/source/paper2.tex), Section 2.3 and the four-point Hilbert-space theorem in Sections 3.1–3.2, especially the source labels `OPEgeneral`, `doublyinf`, `OPEhilbert`, and `HCFTinner`.

Let \(\mathcal H\) be the positive Hilbert space of primary and descendant one-insertion states, and let \(D\) be its radial energy operator. Choose an orthonormal homogeneous basis \(\{|A\rangle\}\), with \(D|A\rangle=E_A|A\rangle\). Every bounded energy interval contains finitely many basis states. Four-point positivity identifies two-insertion words with vectors in this same space.

Fix a scalar primary \(\psi\) of dimension \(\delta>0\), a unit vector \(e\in\mathbb R^d\), and a finite collection of orthonormal scalar primaries \(H_j\) of dimensions \(h_j\). Define

\[
M_{Aj}=\langle A|\psi(e)|H_j\rangle
\]

through the three-point correlator and its prescribed descendant derivatives. This notation does **not** assume that the undamped vector \(\psi(e)|H_j\rangle\) belongs to \(\mathcal H\).

## Radial identity

For \(0<r<1\), put

\[
F_{ij}(r)=
\langle H_i^\dagger(\infty)\psi^\dagger(e)
\psi(re)H_j(0)\rangle.
\]

The OPE of \(\psi(re)H_j(0)\), radial homogeneity, and the adjoint relation for the three-point coefficient give

\[
F_{ij}(r)
=r^{-h_j-\delta}
\sum_A\overline{M_{Ai}}M_{Aj}r^{E_A}.
\tag{1}
\]

Equivalently, define

\[
S_{ij}(r)=r^{h_j+\delta}F_{ij}(r)
=\sum_A\overline{M_{Ai}}M_{Aj}r^{E_A}.
\tag{2}
\]

This is a positive matrix for every \(r\). One can obtain (2) directly by taking the Gram matrix of the two-insertion vectors with the \(\psi\) insertion at radius \(\sqrt r\), including the corresponding powers of \(\sqrt r\). The established four-point theorem justifies the Hilbert sum; no simultaneous higher-point OPE is used. For unequal incoming dimensions, the factor \(r^{h_j+\delta}\) in (2) is essential.

## Crossed-channel asymptotic

Apply the \(\psi^\dagger\psi\) OPE with center \(e\) and separation \(\varepsilon=1-r\). The spectators are \(H_j(0)\) and \(H_i^\dagger(\infty)\). Let \(a_\psi\) be the finite dimension-zero coefficient of this OPE:

\[
\psi^\dagger(e)\psi((1-\varepsilon)e)
=\varepsilon^{-2\delta}a_\psi(e)
+\text{terms of strictly higher homogeneity}.
\]

Null descendants of dimension-zero fields decouple by the low-point theorem; the more general propagation and central-algebra description are recorded in [the CFT consistency route](cft-specific-route.md). No unique-vacuum condition is added here. Define the finite matrix

\[
Q_{ij}=\langle H_i^\dagger(\infty)a_\psi(e)H_j(0)\rangle.
\]

If the identity is the only dimension-zero contribution and \(\psi\) has unit two-point normalization, then \(Q=I\). In general \(Q\) is positive semidefinite, also directly as a limit of the positive matrices below.

There is a positive gap \(\gamma\) between zero and the next possible homogeneity \(\Delta_k+n\) in this channel. Keeping exactly the source's finite primary-and-level grouping, write its remainder as

\[
\varepsilon^{2\delta}F_{ij}(1-\varepsilon)-Q_{ij}
=\sum_{k,n:\,\Delta_k+n>0}
b_{ij;k,n}\varepsilon^{\Delta_k+n}.
\]

At any fixed permissible \(\varepsilon_0>0\), the source axiom gives
\(\sum_{k,n}|b_{ij;k,n}|\varepsilon_0^{\Delta_k+n}<\infty\).
Consequently, for \(0<\varepsilon\leq\varepsilon_0\),

\[
\left|
\varepsilon^{2\delta}F_{ij}(1-\varepsilon)-Q_{ij}
\right|
\leq
\left(\frac{\varepsilon}{\varepsilon_0}\right)^\gamma
\sum_{k,n}|b_{ij;k,n}|\varepsilon_0^{\Delta_k+n}.
\tag{3}
\]

Thus the leading collision limit and a power remainder follow without differentiating an infinite spectator expansion. Since there are only finitely many incoming fields, entrywise convergence is matrix-norm convergence. With \(p=2\delta\) and \(r=e^{-t}\), equations (2)–(3) give

\[
\boxed{\quad t^p S(e^{-t})\longrightarrow Q
\quad(t\downarrow0).\quad}
\tag{4}
\]

The remainder constant in (3) depends on the incoming field pair. The extra factor \(r^{h_j+\delta}\) also has no uniform small-\(t\) approximation when \(h_j\) grows without a relation to \(t\).

## Positive Tauberian consequence

The positivity of (2) turns (4) into a high-energy counting theorem:

\[
\boxed{\quad
\Lambda^{-p}
\left[\sum_{E_A\leq\Lambda}
\overline{M_{Ai}}M_{Aj}\right]
\longrightarrow
\frac{Q}{\Gamma(p+1)}
\quad(\Lambda\longrightarrow\infty).
\quad}
\tag{5}
\]

The convergence is in matrix norm for the fixed finite input space.

Here is a self-contained positive-measure reduction. For a fixed coefficient vector \(c\), let

\[
d\mu_c(E)=\sum_A\left|\sum_jM_{Aj}c_j\right|^2\delta_{E_A}(dE),
\qquad
L_c(t)=\int e^{-tE}\,d\mu_c(E).
\]

Equation (4) says \(t^pL_c(t)\to c^*Qc\). Rescale the measures by
\(\nu_\Lambda(B)=\Lambda^{-p}\mu_c(\Lambda B)\).
Their Laplace transforms tend, for every \(s>0\), to
\((c^*Qc)s^{-p}\). They are uniformly bounded on every compact interval because

\[
\nu_\Lambda([0,R])
\leq e^R\Lambda^{-p}L_c(1/\Lambda).
\]

Laplace tails are uniformly controlled by

\[
\int_R^\infty e^{-sx}\,d\nu_\Lambda(x)
\leq e^{-sR/2}\Lambda^{-p}L_c(s/(2\Lambda)).
\]

Every vaguely convergent subsequence therefore has the same Laplace transform, identifying its limit as
\((c^*Qc)x^{p-1}dx/\Gamma(p)\).
The limit has no atom at \(1\), so
\(\Lambda^{-p}\mu_c([0,\Lambda])\to c^*Qc/\Gamma(p+1)\).
The same reasoning gives zero when \(c^*Qc=0\). Polarization and finite dimensionality prove (5).

Already the elementary estimate

\[
\sum_{E_A\leq\Lambda}|M_{AH}|^2
\leq e\,S_{HH}(e^{-1/\Lambda})
\tag{6}
\]

gives, for each fixed incoming scalar primary \(H\), a finite constant \(C_H\) such that

\[
\sum_{E_A\leq\Lambda}|M_{AH}|^2
\leq C_H(1+\Lambda)^p
\qquad(\Lambda\geq0).
\tag{7}
\]

In particular, for an outgoing normalized scalar primary \(O\),

\[
|f_{O\psi H}|^2=O_H((1+\Delta_O)^{2\delta}).
\tag{8}
\]

The full asymptotic (5) improves the weight of an individual outgoing energy shell to \(o_H(\Lambda^p)\), by comparing the cumulative counts at \((1-\eta)\Lambda\) and \(\Lambda\), then sending \(\eta\downarrow0\). Dyadic summation of (7) also gives

\[
\sum_{E_A\geq\Lambda}|M_{AH}|^2e^{-\beta E_A}
\leq C_H C_p\Lambda^p e^{-\beta\Lambda},
\qquad
\Lambda\geq\max(1,\beta^{-1}),
\tag{9}
\]

after changing the finite constant \(C_H\). This bounds every fixed incoming column quantitatively and uses no assumption on the number of other primary fields.

## Exact descendant identity

The descendant relation shows concretely why (5) does not bound a coupling at comparable incoming and outgoing heavy dimensions.

For scalar primaries \(O,H\) of dimensions \(q,h\), the generators \(P_e,K_e,D\) form an \(\mathfrak{sl}_2\) subalgebra on the line through \(e\). Radial positivity gives

\[
\|P_e^n|O\rangle\|^2=n!(2q)_n.
\]

The scalar three-point function is
\(\langle O|\psi(xe)|H\rangle=f_{O\psi H}x^{q-h-\delta}\).
Since \(K_e|H\rangle=0\) and the scalar conformal action on this line is
\([K_e,\psi(xe)]=(x^2\partial_x+2\delta x)\psi(xe)\), repeated application gives

\[
\boxed{\quad
\left\langle
\frac{P_e^nO}{\sqrt{n!(2q)_n}}
\middle|\psi(e)\middle|H
\right\rangle
=f_{O\psi H}
\frac{(q+\delta-h)_n}{\sqrt{n!(2q)_n}}.
\quad}
\tag{10}
\]

Thus these are actual conformal descendant amplitudes, rather than freely assigned matrix entries. For \(O=H\) and \(h>\delta\), the total weight in this orthonormal collinear tower is finite:

\[
\begin{aligned}
\sum_{n\geq0}
\left|
\left\langle
\frac{P_e^nH}{\sqrt{n!(2h)_n}}
\middle|\psi(e)\middle|H
\right\rangle
\right|^2
&=|f_{H\psi H}|^2\,{}_2F_1(\delta,\delta;2h;1)\\
&=|f_{H\psi H}|^2
\frac{\Gamma(2h)\Gamma(2h-2\delta)}
{\Gamma(2h-\delta)^2}.
\end{aligned}
\tag{11}
\]

The Gamma-function factor tends to one as \(h\to\infty\). Any fixed finite value of this contribution disappears after division by \(\Lambda^{2\delta}\) in (5), however large that value is. Equation (11) is not a claim that arbitrarily large couplings solve all crossing equations. It shows that the leading outgoing-energy asymptotic and this exact descendant subsector alone do not give a uniform heavy diagonal bound. The remaining descendant directions and the other crossing relations still matter.

With the additional exact Gaussian self-four-point hypothesis for \(\psi\), the later [local commutator balance](local-commutator-balance.md) combines the first descendant in (10) with an exact energy-weighted sum rule. Its equation (12) bounds \(|f_{H\psi H}|^2/h\) by a fixed scalar plus weighted lowering transitions. This is a new constraint, but those lowering terms are not yet bounded uniformly in \(h\).

## Cutoff dependence

For a finite scalar-primary input space \(E_\Lambda\) of dimensions at most \(\Lambda\), let

\[
R_\Lambda(t)
=\left[\sum_A\overline{M_{Ai}}M_{Aj}e^{-tE_A}\right]_{i,j\in E_\Lambda}.
\]

Its positive spectral representation gives
\(R_\Lambda(t_2)\preceq R_\Lambda(t_1)\) when \(t_2\geq t_1>0\).
In the normalized identity-channel case, (4) supplies a number \(s_\Lambda>0\) such that

\[
R_\Lambda(t)\preceq 2t^{-p}I
\qquad(0<t\leq s_\Lambda).
\tag{12}
\]

For a fixed positive \(a\), monotonicity then gives the explicit estimate

\[
R_\Lambda(a)
\preceq 2\min(a,s_\Lambda)^{-p}I.
\tag{13}
\]

This isolates a useful sufficient target. An exponential lower bound
\(s_\Lambda\geq c e^{-\kappa\Lambda}\)
would turn (13) into an exponential incoming-energy bound. No such lower bound follows from (3): its absolute OPE sum contains the heavy-state coefficients \(f_{H_i^\dagger H_j k}\), and the axiom does not bound that sum uniformly over the incoming fields. The fixed positive gap \(\gamma\) supplies a rate in separation only after this spectator-dependent constant is known.

The general dimension-zero channel replaces \(I\) by the corresponding positive central action; on a fixed support its bounded finite-dimensional central coefficients do not remove the missing estimate on \(s_\Lambda\).

Related bootstrap bounds do not automatically fill this gap. Lin–Shao–Simmons-Duffin–Wang–Yin, [arXiv:1511.04065, Section 8.4](https://arxiv.org/abs/1511.04065), discuss universal four-point/OPE bounds in certain low-external-dimension regimes, and critical-gap qualifications outside them. That result does not provide the uniform growing-input mixed-field bound required here. A separate crossing estimate with its dependence on incoming dimension made explicit is still needed.

## Connection to the three-word gap

An adequate estimate must control finite input combinations, including descendants, as the input cutoff grows. For instance, write the annular field transfer as

\[
T_a=e^{-aD}\psi(e)
\]

on its finite-energy core. A bound

\[
\|T_a P_{[m,m+1)}\|\leq C_a e^{\kappa m}
\tag{14}
\]

would suffice for a local three-word seed. Indeed a sufficiently contracted two-field state has the form \(v=e^{-bD}u\), with \(u\in\mathcal H\) and \(b>\kappa\). Then

\[
\sum_{m\geq0}\|T_aP_{[m,m+1)}v\|
\leq C_a\sum_{m\geq0}e^{-(b-\kappa)m}
\|P_{[m,m+1)}u\|<\infty.
\]

The truncated third-field images therefore converge in norm. Applying the literal OPE first against a fixed truncation, and then against the norm limit, identifies the two iterated limits with the same Hilbert inner product. This supplies a positive six-point kernel on the corresponding open fusion region; the analytic propagation argument in [the analytic route](analytic-route.md) would then apply. This paragraph states a sufficient missing estimate, not an added premise of the fixed proposition.

Equations (4)–(9) establish useful necessary conformal constraints on any proposed counterexample: each fixed scalar-primary input has polynomial cumulative outgoing transition weight, with a prescribed leading coefficient. They do not establish (14), do not bound the incoming-cutoff onset in (12), and do not exclude a mechanism whose bad behavior moves to heavier incoming fields. The three-word positivity milestone and the full proposition remain open in this exploration.
