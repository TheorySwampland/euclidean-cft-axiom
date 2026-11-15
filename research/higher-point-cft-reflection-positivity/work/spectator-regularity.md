# Spectator regularity obstruction

Status: a conformal differential obstruction and a local single-channel countermechanism, obtained on 2026-11-15; not independently reviewed. The unrestricted spectator-descendant OPE and the [fixed positivity proposition](../input/108-higher-point-cft-reflection-positivity.md) remain unresolved. This note does not construct a complete weak-CFT hierarchy.

The [source-descendant theorem](descendant-convergence.md) controls every fused-source derivative with the literal primary-and-level grouping, and the Ward argument controls every spectator derivative when there are at most three spectator positions. For four or more spectators, finite source-coefficient structure, all simultaneous Ward identities, all total-spectator Casimirs, and analyticity of the summed correlator still do not suffice by themselves. The obstruction below is specific to conformal coefficient functions: arbitrary spectator-only cross-ratio multipliers survive the full source descendant expansion.

The later [low-point normality theorem](low-point-normality.md) upgrades the at-most-three-spectator case to local \(\ell^1\)-valued holomorphic convergence. It also gives such continuation along conformal orbits for larger spectator sets, but leaves the invariant cross-ratio directions below untouched.

## Invariant multiplier

Let \(y=(y_1,\ldots,y_m)\) be the spectator positions, with \(m\geq4\). On a generic separated configuration neighborhood, choose a nonconstant spectator-only conformal invariant \(u(y)\), for example

\[
u(y)=\frac{|y_1-y_2|^2|y_3-y_4|^2}
{|y_1-y_3|^2|y_2-y_4|^2}.
\tag{1}
\]

Write a simultaneous spectator Ward operator as

\[
\mathscr W_A=V_A(y)\cdot\partial_y+M_A(y),
\tag{2}
\]

where the matrix term includes the fixed external weights and spins. Conformal invariance gives \(V_Au=0\). Therefore, for every scalar real-analytic function \(f\),

\[
[\mathscr W_A,M_{f(u)}]=0.
\tag{3}
\]

Here \(M_{f(u)}\) denotes multiplication by \(f(u)\). It also commutes with every fused-source derivative and every derivative of the OPE center \(z\), because \(u\) depends on neither variable. Consequently, multiplying an output-primary correlator by \(f(u)\) preserves all its simultaneous Ward identities, all identities obtained by finite center differentiation, and every differential polynomial in the total spectator generators, including the central Casimirs.

An explicit scalar example has four spectators of a fixed dimension \(\delta\) and one output scalar of dimension \(\Delta\):

\[
H_\Delta(z;y)=
\frac{|y_1-y_2|^{\Delta-2\delta}}
{|z-y_1|^\Delta|z-y_2|^\Delta|y_3-y_4|^{2\delta}}
f_\Delta(u(y)).
\tag{4}
\]

The prefactor is a three-point structure times a two-point structure. It has precisely those five conformal weights. Multiplication by the invariant changes none of them. All output descendants are the ordinary derivatives \(\partial_z^\alpha H_\Delta\), with the same unaltered multiplier.

Taking

\[
f_\Delta(u)=\sin\!\bigl(e^{\Delta^2}(u-u_0)\bigr)
\tag{5}
\]

keeps the multiplier bounded by one on real configurations. At \(u=u_0\), its first transverse derivative is \(e^{\Delta^2}\). Arbitrarily faster growth can be prescribed. Thus no estimate of a spectator cross-ratio derivative by a polynomial, a fixed exponential, or an arbitrarily small exponential in the output energy follows from these conformal identities and a bound on the real-domain values alone.

This also explains why the source polynomial proof does not extend just by adding spectator coordinates to its Remez box. The source polynomial degree is bounded by output energy, but the spectator invariant multiplier has unrestricted analytic complexity at that same output energy.

## Casimir symbol

The previous obstruction is not only the absence of a convenient Casimir estimate. At a generic point with \(du\ne0\),

\[
\sigma_1(\mathscr W_A)(y,du)=V_Au=0
\tag{6}
\]

for every simultaneous conformal generator. Every positive-order principal symbol built from these operators vanishes on the same nonzero covector. In local orbit-and-invariant coordinates \((q,u,\ldots)\), the vector-field parts differentiate only the orbit variables \(q\). Their commutators close to the same conformal Lie algebra, so iterated brackets do not produce a transverse direction. Adding source or center derivatives does not help, since these also annihilate \(u\).

Therefore this differential system is neither elliptic in all spectator coordinates nor bracket-generating across the spectator invariant directions. Elliptic or Hörmander-type regularity cannot recover the missing estimate from this system.

Two other Casimir constructions have distinct limitations.

* The single-site Casimir acts by the central character of the fixed external conformal representation. Its eigen-equation is an identity of that representation, not an additional PDE restricting the invariant dependence of a general correlator.
* A Casimir for a proper subset of spectator sites does differentiate relevant relative invariants. A general correlator, however, is not an eigenfunction of that operator with an eigenvalue controlled by the original fused output dimension. Decomposing into its eigenspaces is a new spectator-channel decomposition. Its convergence and interaction with the original output sum are exactly additional issues to prove.

## Single-channel construction

The multiplier obstruction can be embedded in a genuine conformal source expansion with all finite descendant coefficients retained. In this construction, the summed six-point function is real analytic and the original undifferentiated primary-and-level series converges locally uniformly and absolutely, but a first spectator derivative of that series fails absolute convergence.

Only one chosen OPE channel is constructed. The other pair OPEs, crossing, and a complete hierarchy are not supplied. In particular, this is not a counterexample to the fixed weak-CFT proposition or to a statement using all of its pair-channel consistency conditions.

### Block

Work in \(d=4\), with fixed scalar external dimensions \(\delta\). Let

\[
B_\Delta(X)
=|y_3-y_4|^{-2\delta}
\mathcal B_\Delta(x_1,x_2;y_1,y_2),
\quad X=(x_1,x_2,y_1,y_2,y_3,y_4),
\tag{7}
\]

where \(\mathcal B_\Delta\) is the scalar four-point conformal block including its external prefactor, normalized to have leading OPE coefficient one. Its exchange representation is scalar and has \(\Delta>2\), safely above the four-dimensional scalar unitarity bound. Each individual exchanged conformal module can therefore have a positive two-point form.

The ordinary scalar block includes the primary and all descendants with their conformally fixed coefficients. For a small separated Euclidean source-OPE neighborhood, it has the expansion

\[
B_\Delta(X)=\sum_{n\geq0}b_{\Delta,n}(X).
\tag{8}
\]

Here \(b_{\Delta,n}\) is exactly the finite total-level contraction of the source OPE coefficient with \(\partial_z^\alpha H_\Delta^0(z;y)\), where \(H_\Delta^0\) is (4) with \(f_\Delta=1\). Use, for example, the center \(z=x_2\). At level zero,

\[
b_{\Delta,0}(X)
=|x_1-x_2|^{\Delta-2\delta}H_\Delta^0(x_2;y),
\tag{9}
\]

which is nonzero at every separated real configuration in this neighborhood.

For completeness, the needed block facts are local ones: holomorphic dependence on position variables on a common sufficiently small complex neighborhood, analytic dependence on \(\Delta\) away from null-state poles, and locally uniform absolute convergence of (8), uniformly when \(\Delta\) ranges over a compact interval above two. In four dimensions they follow directly from the hypergeometric block formula and its convergent expansion near the source OPE. The formula is given in [Dolan–Osborn, equation (2.11)](https://arxiv.org/pdf/hep-th/0309180v2#page=5). No bound uniform as \(\Delta\to\infty\) is needed here.

Choose a generic real configuration \(X_0\) in this neighborhood with \(du\ne0\), set \(u_0=u(X_0)\), and choose a small real compact neighborhood \(K\) with nonempty interior. Let \(W\) be a complex neighborhood of \(K\) with compact closure inside the common local block domain. The branch choices for the noninteger powers are fixed on this neighborhood. Shrinking it once suffices for all \(\Delta>2\); the hypergeometric position singularities do not move with \(\Delta\).

### Amplitude

Choose \(\Delta_m\to\infty\), for example

\[
\Delta_m=4m+4+\frac1{m+2},\qquad m\geq1,
\tag{10}
\]

and compact intervals \(I_m\) of small fixed length to their right. By (8),

\[
A_m=\sup_{\Delta\in I_m,\,X\in K}
\sum_{n\geq0}|b_{\Delta,n}(X)|<\infty.
\tag{11}
\]

Set

\[
a_m=\frac{2^{-m}}{1+A_m}>0.
\tag{12}
\]

Let \(D\) be a fixed spectator directional derivative, normalized at \(X_0\) by \(Du=1\). Choose positive frequencies \(N_m\) so large that

\[
a_mN_m|b_{\Delta_m,0}(X_0)|\geq1.
\tag{13}
\]

There is no restriction on the growth of \(N_m\).

### Dimension splitting

For each fixed \(m\), analytic dependence on \(\Delta\) and compactness give a finite number

\[
L_m=\sup_{\Delta\in I_m,\,X\in\overline W}
|\partial_\Delta B_\Delta(X)|,
\qquad
S_m=\sup_{X\in\overline W}
|\sin(N_m(u(X)-u_0))|<\infty.
\tag{14}
\]

Choose \(0<\varepsilon_m\) so small that \(\Delta_m+\varepsilon_m\in I_m\) and

\[
a_mS_mL_m\varepsilon_m\leq2^{-m}.
\tag{15}
\]

The splittings can also tend to zero and avoid every integer difference between any two chosen primary dimensions. At each step only countably many values are forbidden. Thus the primary spectrum is locally finite, and every primary-plus-level energy can be made distinct from that of every other primary. This removes exact-energy aggregation as an explanation for the effect.

Define

\[
F(X)=\sum_{m\geq1}
a_m\sin(N_m(u(X)-u_0))
\bigl[B_{\Delta_m}(X)-B_{\Delta_m+\varepsilon_m}(X)\bigr].
\tag{16}
\]

Equation (15) makes this series normally convergent on \(W\). Hence \(F\) is holomorphic there and real analytic on its real locus. It is conformally covariant wherever the selected local branches and their conformal transforms are defined, since both terms in each difference have the same external weights and the sine multiplier is invariant.

### Literal group

Regard the two members of the \(m\)-th pair as distinct output primaries. Their original primary-and-level groups are

\[
\begin{aligned}
g_{m,+,n}(X)
&=a_m\sin(N_m(u(X)-u_0))b_{\Delta_m,n}(X),\\
g_{m,-,n}(X)
&=-a_m\sin(N_m(u(X)-u_0))b_{\Delta_m+\varepsilon_m,n}(X).
\end{aligned}
\tag{17}
\]

Because the sine is bounded by one on the real locus, (11)–(12) give

\[
\sup_{X\in K}
\sum_{m,\pm,n}|g_{m,\pm,n}(X)|
\leq2\sum_{m\geq1}a_mA_m<\infty.
\tag{18}
\]

The sum equals (16). Its undifferentiated convergence is stronger than the literal pointwise absolute requirement. Every source coefficient, including every finite descendant contraction, is the genuine conformal coefficient from (8); multiplying the lower correlator by the invariant leaves that structure intact.

At \(X_0\), the sine vanishes, so the product rule gives

\[
Dg_{m,+,0}(X_0)
=a_mN_mb_{\Delta_m,0}(X_0).
\tag{19}
\]

By (13), the absolute values of these terms alone sum to infinity. Thus

\[
\sum_{m,\pm,n}|Dg_{m,\pm,n}(X_0)|=\infty,
\tag{20}
\]

although \(DF(X_0)\) exists and is finite by the normal convergence of the paired analytic series (16). Exact-energy aggregation does not repair (20) when the optional noninteger-difference choice following (15) is imposed.

The construction can retain local uniform source-derivative convergence as well: in (11), enlarge the compact source variables slightly into their complex domain while leaving spectators real. The multiplier is independent of the source variables, so the same amplitude choice and Cauchy estimates control every finite source derivative on a smaller compact set. No analogous complex spectator bound survives before pairing the near-degenerate dimensions.

This proves that a proposed spectator theorem based only on one-channel OPE data, positive individual output modules, the exact source descendant structure, conformal differential identities, and analyticity cannot work. A successful proof from the actual weak axioms must use additional compatibility among channels or correlators.

## Baire consequence

There is still a useful weaker conclusion without any gap. Let \(g_j\) be the literal scalar groups of a fixed source OPE, viewed as analytic functions of all coordinates on an admissible open region \(U\). Suppose

\[
S(X)=\sum_j|g_j(X)|<\infty
\tag{21}
\]

at every real point, as the original axiom states. The sets

\[
E_N=\{X\in U:S(X)\leq N\}
\tag{22}
\]

are relatively closed, since \(S\) is the increasing limit of continuous finite sums. Baire's theorem, applied in every relatively compact open subregion, implies that the union of the interiors of the \(E_N\) is open and dense in \(U\).

On a relatively compact patch inside one such interior, dominated convergence gives convergence of the OPE in \(L^1\), and therefore after every spectator derivative in the distribution topology. More explicitly, for a compactly supported smooth test function \(\phi\) in that patch,

\[
\sum_j\bigl|\langle\partial_y^\alpha g_j,\phi\rangle\bigr|
\leq\int S(X)|\partial_y^\alpha\phi(X)|\,dX<\infty.
\tag{23}
\]

Integration by parts and the undifferentiated OPE identify this sum with \(\langle\partial_y^\alpha F,\phi\rangle\). The absolute value in (23) is taken after testing, not pointwise before testing. It gives no pointwise absolute convergence of the differentiated groups and no common complex neighborhood or Cauchy bound for them. The explicit construction above remains compatible with this weaker statement, even with the undifferentiated uniform bound holding on a whole neighborhood.

Analytic continuation can extend a finite differential identity that is obtained by this method; it does not propagate an inequality on the infinite sum of differentiated absolute values. This is the distinction behind the useful all-point null/differential-identity arguments and the still-missing spectator convergence theorem.

## Recursive boundary

Fusing a pair of spectators is not ruled out by this note. It is exactly the additional structure absent from (16)–(17). The present source theorem allows spectator-source derivatives for each fixed original output primary and level. After an exterior pair OPE, however, it supplies a separate convergent expansion for each fixed row of a doubly indexed array. Its constants can depend without bound on the original output label.

To conclude original-channel spectator convergence, one needs an estimate that remains summable over those labels, or a channel-associativity theorem that supplies an appropriate bounded map between the completed spaces. An estimate only for each fixed row does not achieve this. Combining the finite angular polynomial structures of the two source pairs also does not automatically control the two spectral indices or allow an exchange of their sums.

The most useful next target is therefore a quantitative compatibility statement involving a genuine spectator pair channel: it must bound the cross-ratio oscillation or analytic continuation of the lower correlators uniformly enough in the original exchanged energy. The positive result under the [pairwise separated-spectrum condition](separated-spectrum-cft.md) obtains such a bound through coefficient extraction. The current weak axioms have not yet supplied an alternative bound when arbitrarily close dimensions occur.
