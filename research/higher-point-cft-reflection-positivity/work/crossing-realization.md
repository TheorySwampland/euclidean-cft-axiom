# Four-dimensional crossing ray and Gaussian realization boundary

Status: a new exact **four-dimensional identical-scalar crossing ray** has positive full conformal blocks, all Euclidean permutation symmetries, and an arbitrary coefficient for a dimension-two exchanged scalar. Thus the obstruction to a universal heavy self-correlator bound is not confined to ordered one-dimensional crossing. No complete mixed crossing system with one common light field and an arbitrarily coupled infinite heavy tower has been obtained. A separate exact estimate excludes locally finite countable Gaussian tensor products and their full invariant subtheories as realizations of the desired growth. Recorded 2026-11-15; not independently reviewed.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and [input guide](../input/README.md) govern the task. The four-point construction below is **not** an admissible counterexample to that proposition. A subsequent [flux and realization note](current-charge.md) gives complete positive Gaussian hierarchies for the dimension-four interval \(0\leq\lambda\leq1\), derives the all-point conserved-current charge identities, and identifies their additional mixed-field data. The arbitrary-amplitude family and growing heavy tower still lack a complete realization.

## Exact crossing function

In \(d=4\), write

\[
G_s(u,v)=1+u^s+(u/v)^s
\]

for the identical-scalar generalized-free four-point function of external dimension \(s\geq1\). Consider

\[
\boxed{
\begin{aligned}
R(u,v)&=G_1(u,v)G_3(u,v)-G_4(u,v)\\
&=u+u/v+u^3+(u/v)^3+u^4/v+u^4/v^3.
\end{aligned}}
\tag{1}
\]

Both terms in the first line have external dimension four, so their difference obeys the two full identical-scalar crossing equations

\[
v^4R(u,v)=u^4R(v,u),\qquad
R(u/v,1/v)=R(u,v).
\tag{2}
\]

The function has no identity term in its ordinary OPE. Although positivity does not in general survive subtraction, it does survive this particular subtraction, as proved below. Consequently

\[
\boxed{\quad F_\lambda(u,v)=G_4(u,v)+\lambda R(u,v),\qquad \lambda\geq0,\quad}
\tag{3}
\]

has identity coefficient one, exact all-permutation crossing, a locally finite spectrum of unitary four-dimensional conformal modules, and nonnegative coefficients for every full conformal block. The coefficient of the scalar block of dimension two is exactly \(2\lambda\). Hence the formal normalized three-point coefficient to that exchanged scalar has magnitude \(\sqrt{2\lambda}\), with no bound as \(\lambda\to\infty\).

At every noncoincident real Euclidean configuration where \(u,v>0\), \(R(u,v)>0\). Thus \(F_\lambda\) is unbounded at that configuration while the external dimension, identity normalization, and lower spectral gap remain fixed. This proves failure of a universal self-correlator estimate using the complete identical-scalar four-point crossing equation and full four-dimensional block positivity. The conclusion is stronger than the ordered \(SL(2)\) example in [mixed-crossing-example.md](mixed-crossing-example.md), but still concerns different selected four-point solutions, rather than the growing-input bound inside one complete theory.

## Full block coefficient

Use the [Dolan–Osborn four-dimensional block](https://arxiv.org/abs/hep-th/0011040), with a positive normalization for even spin:

\[
g_{\Delta,\ell}(z,\bar z)=
\frac{z\bar z}{z-\bar z}
\left[k_{\Delta+\ell}(z)k_{\Delta-\ell-2}(\bar z)
-k_{\Delta+\ell}(\bar z)k_{\Delta-\ell-2}(z)\right],
\tag{4}
\]

\[
k_{2n}(z)=z^n{}_2F_1(n,n;2n;z),\qquad k_0(z)=1.
\]

Index the blocks by integers \(n>m\geq0\):

\[
\Delta=n+m+1,\qquad \ell=n-m-1.
\tag{5}
\]

For \(n\geq1\), define

\[
B_n=\frac{(n-1)!^2}{(2n-2)!},\qquad J_n=n(n-1).
\tag{6}
\]

Then

\[
R(z,\bar z)=\sum_{n>m\geq0}c_{nm}
g_{n+m+1,n-m-1}(z,\bar z),
\tag{7}
\]

where \(c_{nm}=0\) when \(n-m\) is even. When \(m=0\) and \(n\) is odd,

\[
c_{n0}=2B_n.
\tag{8}
\]

For \(m\geq1\) and \(n-m\) odd, set \(X=J_n\), \(Y=J_m\). The exact answer is

\[
\boxed{
c_{nm}=B_nB_m
\begin{cases}
X\bigl[XY-X-Y^2+2\bigr],&n\text{ odd},\\
Y\bigl[X^2-XY+Y-2\bigr],&n\text{ even}.
\end{cases}}
\tag{9}
\]

Every coefficient is nonnegative. If \(n\) is odd, \(m\geq2\) is even, \(Y\geq2\), and \(X-Y\geq2m\geq4\). Therefore

\[
XY-X-Y^2+2=(Y-1)(X-Y)-Y+2
\geq3Y-2>0.
\]

If \(n\) is even, \(m\) is odd. For \(m=1\), \(Y=0\) and the coefficient vanishes. Otherwise \(Y\geq6\), and

\[
X^2-XY+Y-2=X(X-Y)+Y-2>0.
\]

The \(m=0\) families have twist two and even spin. They obey the four-dimensional unitary shortening condition; for \(n=1\), the exchanged scalar has dimension two. All \(m\geq1\) families satisfy the long-representation unitarity bound. Thus the positivity in (7) uses the transverse descendant relations, not merely collinear positive powers or \(SL(2)\) blocks.

## Coefficient derivation

The two elementary triangular expansions are

\[
\frac z{1-z}=\sum_{n\geq1}B_n k_{2n}(z),\qquad
z=\sum_{n\geq1}(-1)^{n-1}B_n k_{2n}(z).
\tag{10}
\]

The first is the \(h=1\) case of the explicitly proved block identity in [mixed-crossing-example.md](mixed-crossing-example.md). The second follows from the hypergeometric Pfaff transformation, or by triangular Taylor comparison. Introduce the one-variable Casimir

\[
\mathcal D=z^2\bigl[(1-z)\partial_z^2-\partial_z\bigr],\qquad
\mathcal D k_{2n}=J_n k_{2n}.
\tag{11}
\]

For each rational function in the following table, write

\[
f(z)=c_f+P_f(\mathcal D)z+Q_f(\mathcal D)\frac z{1-z}.
\tag{12}
\]

Its \(k_{2n}\) coefficient is therefore

\[
f_n=B_n\bigl[(-1)^{n-1}P_f(J_n)+Q_f(J_n)\bigr],\qquad n\geq1,
\tag{13}
\]

and its \(k_0\) coefficient is \(c_f\). The polynomial identities needed are finite:

| \(f(z)\) | \(c_f\) | \(P_f(J)\) | \(Q_f(J)\) |
| --- | --- | --- | --- |
| \(1\) | \(1\) | \(0\) | \(0\) |
| \(z\) | \(0\) | \(1\) | \(0\) |
| \(z/(1-z)\) | \(0\) | \(0\) | \(1\) |
| \(1/(1-z)\) | \(1\) | \(0\) | \(1\) |
| \(z^2\) | \(0\) | \(-J\) | \(0\) |
| \(z^3\) | \(0\) | \(J(J-2)/4\) | \(0\) |
| \(z^2/(1-z)^3\) | \(0\) | \(0\) | \(J(J+2)/4\) |
| \(z^3/(1-z)^3\) | \(0\) | \(0\) | \(J(J-2)/4\) |
| \(z^3/(1-z)\) | \(0\) | \(J-1\) | \(1\) |
| \(z^4/(1-z)\) | \(0\) | \(-(J^2-6J+4)/4\) | \(1\) |
| \(z^4/(1-z)^3\) | \(0\) | \(-1\) | \((J^2-6J+4)/4\) |

For each term \(u^a/v^b\) in (1), put

\[
f(z)=\frac{z^a}{(1-z)^b},\qquad
q(z)=\frac{z^{a-1}}{(1-z)^b}.
\]

Then

\[
\frac{z-\bar z}{z\bar z}\frac{u^a}{v^b}
=f(z)q(\bar z)-q(z)f(\bar z).
\tag{14}
\]

Consequently its contribution to \(c_{nm}\) is \(f_nq_m-q_nf_m\). Sum this expression over

\[
(a,b)\in\{(1,0),(1,1),(3,0),(3,3),(4,1),(4,3)\}.
\tag{15}
\]

The table gives (8)–(9) by finite polynomial arithmetic. In particular, the parity-even \(n-m\) terms cancel exactly. The accompanying [symbolic derivation](../temp/crossing-ray.py) reproduces the rational-function identities and the two coefficient polynomials. It checks identities, not a finite truncation of the positivity claim. The verified command, run from the repository root, was `uv run --with sympy python research/higher-point-cft-reflection-positivity/temp/crossing-ray.py`; from this research unit, use `uv run --with sympy python temp/crossing-ray.py`.

The series converge absolutely on compact subsets of the ordinary Euclidean OPE domain. One way to see this is to apply only the finitely many Casimir derivatives in (12) to (10), which is normally convergent in the radial coordinate

\[
\rho(z)=\frac{z}{(1+\sqrt{1-z})^2},\qquad |\rho(z)|<1.
\]

Here \(B_n=O(\sqrt n\,4^{-n})\), while \(k_{2n}(z)\) grows at most a compact-dependent polynomial times \((4|\rho(z)|)^n\). Finite polynomial factors in \(J_n\) preserve normal convergence. The finite products in (14) are therefore normally convergent double series. At \(z=\bar z\), the numerator is antisymmetric and the apparent quotient singularity is removable; the corresponding derivative only contributes another polynomial factor in \(n,m\). This proves (7) as an analytic identity, with the claimed absolute block convergence, rather than as a formal expansion.

## Growing external dimension

The same obstruction can be moved to arbitrarily large external dimension without losing the fixed dimension-two exchange. For \(s\geq1\), define

\[
R_s(u,v)=R(u,v)G_s(u,v).
\tag{16}
\]

This is a homogeneous crossing solution for external dimension \(h=4+s\). Its full conformal-block expansion is positive: the positive two-insertion kernel associated with (7) can be tensored with the ordinary generalized-free positive two-insertion kernel. Decomposing the tensor product of the positive conformal modules gives nonnegative squared primary coefficients. The tensor spectrum is discrete and locally finite, because each factor has that property and nonnegative energy. This is a statement about positive two-insertion kernels and requires no completion of \(R\) to an all-point system.

There is still no identity term in \(R_s\), and its dimension-two scalar coefficient remains two: the extra factor contributes its identity, and its nonidentity terms have positive dimension. Thus

\[
F_{h,\lambda}=G_h+\lambda R_{h-4},\qquad h\geq5,
\tag{17}
\]

has full identical-scalar crossing and \(C_{HH\psi}^2=2\lambda\) for a selected dimension-two block. Choosing

\[
h_j\longrightarrow\infty,\qquad \lambda_j=\tfrac12e^{2h_j^2}
\]

solves each diagonal \(H_jH_jH_jH_j\) crossing equation with the desired numerical diagonal coefficient. **It does not solve a complete mixed crossing system.** In particular, interpreting the dimension-two block in every diagonal correlator as one and the same normalized field \(\psi\) requires all \(\psi\psi H_iH_j\), \(\psi H_i\psi H_j\), \(H_iH_jH_kH_l\), and exchanged-field crossing relations with common cyclic three-point tensors. Those data have not been constructed. Independently gluing the selected four-point functions is not legitimate.

This construction sharpens the remaining bottleneck: full spacetime angular positivity and all permutations of each heavy self-correlator still do not give the desired bound. A successful argument must use mixed-field consistency or additional all-point consequences. It does not follow that such consistency permits the arbitrary values in (17).

The ray contains conserved currents of every even spin through (8). A full completion may therefore face higher-spin Ward constraints. The already established [null-field consistency](cft-specific-route.md) would propagate their divergence equations to all correlators. Integrating such an equation over a punctured Euclidean domain produces a relation among sphere fluxes. To turn that relation into the usual charge Ward identity, one must identify each small-sphere flux with the appropriate finite local-field coefficient in the current's OPE, including the needed angular-integration and OPE-limit justification. One must then derive the action and consistency of these charges on all exchanged fields. Those steps are not supplied by the positive block expansion (7). No higher-spin rigidity theorem is invoked here: standard formulations can require a stress tensor, uniqueness hypotheses, or Hilbert-space properties not supplied by the weak axioms.

## Countable Gaussian tensor exclusion

The later [Gaussian tensor estimate](gaussian-tensor-bound.md) removes the finite-support premise from the energy-bound conclusion below. Every finite-energy Wick tensor obeys a polynomial bound independent of species count or tensor rank. Thus the growth exclusion also covers proper OPE-closed Wick subtheories; the separate finite-support theorem for full invariant subtheories remains as stated.

There is a distinct exact result for a broad class of complete crossing-compatible models. Consider a countable tensor product of scalar generalized-free theories in any \(d\geq3\), with one-particle dimensions

\[
\Delta_i\geq\nu:=\frac{d-2}{2}>0.
\]

Use the standard bosonic Fock construction, reviewed for example in [El-Showk–Papadodimas, Section 4.3](https://arxiv.org/abs/1101.4163). Let \(d_1\) be one-particle radial energy and \(D=d\Gamma(d_1)\). Assume the resulting field spectrum is locally finite. A fixed scaling field \(\psi\) of dimension \(\delta\) is then a finite Wick polynomial in finitely many species and jets. Its particle degree is bounded by \(k\leq\delta/\nu\).

For every outgoing damping margin \(a>0\), one has

\[
\boxed{\quad
\|e^{-aD}\psi(e)P_{[0,E]}\|
\leq C_{a,\psi}(1+E)^{\delta+k/2}.
\quad}
\tag{18}
\]

The estimate is deliberately loose but polynomial. It holds for arbitrary finite-energy vectors, including arbitrary mixtures inside degenerate primary spaces, and is stronger than the source-specific sufficient estimate in [pair-domain.md](pair-domain.md).

To prove it, let \(v_{i,\alpha}\) be the one-particle evaluation vector of a derivative jet \(\partial^\alpha\phi_i(e)\), with \(r=|\alpha|\). The two-point function gives

\[
\|P_{[0,E]}^{(1)}v_{i,\alpha}\|
\leq C(1+E)^{\Delta_i+r},\qquad
\|e^{-ad_1}v_{i,\alpha}\|<\infty.
\tag{19}
\]

For an undifferentiated scalar the exact spectral generating function is

\[
\sum_{n\geq0}\|P_{\Delta_i+n}^{(1)}v_i\|^2e^{-t(\Delta_i+n)}
=e^{-\Delta_i t}(1-e^{-t})^{-2\Delta_i}.
\tag{20}
\]

Taking \(t=(1+E)^{-1}\) bounds the cumulative spectral weight by \(C(1+E)^{2\Delta_i}\). Differentiating the two-point kernel gives the same estimate with exponent \(2(\Delta_i+r)\) for a fixed jet. The adjoint jet changes only a finite linear combination of derivatives of order at most \(r\), so the same bound applies to the annihilation coefficient.

Write each Wick monomial as creators to the left of annihilators. On an input of energy at most \(E\), every annihilation vector can be truncated to one-particle energy at most \(E\). Commute output damping through the creators:

\[
e^{-aD}a^\dagger(v)=a^\dagger(e^{-ad_1}v)e^{-aD}.
\tag{21}
\]

The damped creation vectors now have finite norms by (19). The usual creation and annihilation bounds supply at most \(C(1+E)^{k/2}\), since the particle number satisfies \(N\leq D/\nu\). The truncated annihilation-vector norms supply at most \(C(1+E)^\delta\), because their total jet scaling degree is at most that of the entire monomial. Summing finitely many normal-ordered terms proves (18).

With projections on both sides, the same argument gives

\[
\|P_{[0,E]}\psi(e)P_{[0,E]}\|
\leq C_\psi(1+E)^{\delta+k/2}.
\tag{22}
\]

Here every creation vector can also be truncated at \(E\): a creator with energy above \(E\) cannot contribute to the final projection because all remaining operations are creators. Consequently every normalized scalar primary \(H\) of dimension \(h\) satisfies

\[
|C_{\psi HH}|\leq C_\psi(1+h)^{\delta+k/2}.
\tag{23}
\]

Adding infinitely many factors with gaps tending to infinity therefore cannot realize a superexponential diagonal coefficient. A fixed-dimensional field only involves finitely many active factors; arbitrary excitations in all other factors do not weaken the estimate.

## Invariant projection exclusion

There is also an obstruction to hiding infinitely many light Gaussian species by taking invariants. Suppose a unitary group acts linearly on the one-particle space, commutes with \(d_1\), and the retained theory is its **full fixed-point Fock subtheory**. The ambient one-particle spectrum need not be locally finite. If the invariant field spectrum is locally finite, every invariant energy-\(\delta\) state has finite one-particle support.

For the proof, decompose an invariant state into particle-number components \(t\in\operatorname{Sym}^k\mathcal H_1\). Only finitely many \(k\leq\delta/\nu\) occur. The one-particle reduced density \(\rho_t\) is positive trace class. It commutes with the symmetry, and with \(d_1\): the latter follows because \(t\) has definite total energy. Every nonzero eigenspace of \(\rho_t\) is finite dimensional and invariant under both actions. Its occupation-number projections on Fock space preserve the symmetry and total energy.

If infinitely many eigenspaces were occupied in \(t\), these commuting occupation projections would split \(t\) into infinitely many nonzero orthogonal invariant states at the same energy \(\delta\). There are only \(k\) particles, so a finite number of nonzero occupation patterns could occupy only finitely many eigenspaces. The infinite splitting therefore contradicts local finiteness of the invariant spectrum. It follows that \(t\) occupies a finite-dimensional one-particle subspace. The same conclusion holds after summing its finitely many particle-number components.

Within an energy eigenspace of a scalar generalized-free module, a finite-dimensional one-particle subspace can be written using finitely many species combinations and finite-order jets. Thus (18)–(23) apply to the invariant field as well. This includes the usual full invariant or orbifold restriction; it does not assert that an arbitrary proper generated subalgebra contains every occupation projection used in the proof. Genuine extensions introducing new representation sectors are also outside this argument.

## Remaining realization problem

The exact four-dimensional ray demonstrates that full angular descendants alone do not exclude a large heavy-heavy-light coefficient. The Gaussian result excludes an exact, unique-vacuum, countable-tensor realization of the growth, even with the stated invariant projection mechanism. Neither result decides the fixed proposition.

The next missing construction or theorem is genuinely mixed: one fixed \(\psi\), one common locally finite spectrum, cyclic three-point tensors, and all four-point crossing equations involving the growing heavy sector. The selected positive rays in (17) may fail those requirements, particularly the conserved-current Ward constraints. Those flux identities have now been derived in [the charge note](current-charge.md); the unknown quantities are their finite local charge images and mixed OPE algebra. The dimension-four interval \(0\leq\lambda\leq1\) has complete positive Gaussian realizations. No exact interacting larger-parameter completion, exclusion theorem for all such completions, or negative higher-point Gram test has been obtained.

Two subsequent results narrow this task. [Pair-cover positivity](pair-cover-positivity.md) implies that every full completion has positive \(H\)-only words through length four, because the ray's \(H\times H\) energies are integers. A negative six- or eight-point \(H\)-only test cannot survive all weak axioms. The [charge-algebra constraint](charge-algebra.md) instead supplies a positive matrix involving mixed current commutators and finite charge images; those entries are not fixed by the ray. Its free-field example also rules out discarding descendant terms to impose an associative algebra on all spin-two primary currents.
