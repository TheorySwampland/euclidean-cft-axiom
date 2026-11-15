# Multichannel continuity route

Status: an exact sufficient four-point estimate and an obstruction to upgrading scalar convergence by coherent-state geometry alone. Recorded 2026-11-15. No proof of the three-insertion milestone or counterexample to [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) is obtained.

Subsequent developments: [the radial-phase criterion](radial-phase-criterion.md) replaces bounded sharp cutoffs by smooth finite weights and derives their norm convergence from a uniform Hilbert-valued tempered-distribution condition. [The three-channel analysis](triple-channel-boundary.md) gives exact recontraction and cutoff-associator identities, while showing that the cyclic relation controls differences rather than a possible common defect.

The input is the full hierarchy with arbitrary permitted OPE centers, permutation symmetry, conformal covariance, and the source's grouped absolute single-pair convergence. The proposed estimate below is a target to derive from that input, not an additional axiom silently imposed on the problem.

## A sufficient estimate using only four-point data

Let \(\mathcal H\) be the established Hilbert completion of words of length at most two. For an ordinary three-insertion word

\[
W=A(x_1)B(x_2)C(x_3),
\]

choose a pair and a center for which its single-pair OPE converges against all reflected spectators. Work in a small open configuration region where the same choice remains permissible. Truncate the grouped OPE by total dimension and write its reduced word as

\[
V_\Lambda(W)=\sum_{i\in I_\Lambda}a_i(W)\,T_i(W),
\qquad T_i(W)=\mathcal O_i^{\mathrm{desc}}(z)C(x_3).
\tag{1}
\]

Here an index can stand for the source's finite combination at one primary and descendant level; splitting that finite combination in (1) changes no infinite grouping. Each \(V_\Lambda\) belongs to \(\mathcal H\). Its norm is determined by at most four-point functions:

\[
\|V_\Lambda(W)\|^2
=\sum_{i,j\in I_\Lambda}\overline{a_i(W)}a_j(W)
B(T_i(W),T_j(W)).
\tag{2}
\]

**Sufficient estimate.** If, for every ordinary three-insertion word in the chosen open seed,

\[
\sup_\Lambda\|V_\Lambda(W)\|<\infty,
\tag{3}
\]

then the mixed Gram kernel on words of length at most three is positive on that seed. The [analytic propagation lemma](analytic-route.md) then proves the full three-insertion milestone, including descendants and the specified compactly supported smearing.

The cutoff bound may depend on the word, its fields, and its configuration. Uniformity over configurations or primary labels is not needed for this implication. Only uniformity over the OPE cutoff for each fixed word is needed.

### Proof

For every ordinary point word \(Q\) of length at most two, the single-pair OPE gives

\[
\langle Q,V_\Lambda(W)\rangle\longrightarrow B(Q,W).
\tag{4}
\]

The ordinary low-point words have dense span in \(\mathcal H\). In particular, finite differences of ordinary one-insertion states approximate their descendant states in the known low-point norm. Bound (3) and density therefore imply weak convergence

\[
V_\Lambda(W)\rightharpoonup v_W\in\mathcal H,
\qquad B(Q,W)=\langle Q,v_W\rangle.
\tag{5}
\]

One can prove this directly: the limits in (4) define a bounded functional on the dense span, with bound \(\sup_\Lambda\|V_\Lambda\|\); its Riesz vector is \(v_W\), and approximation of an arbitrary Hilbert probe by that span gives weak convergence against every probe.

The identity in (5) holds for all ordinary low-point configurations. Differentiate that established identity in the positions of \(Q\). The known Hilbert-valued low-point configuration map is differentiable, and the full correlator is analytic. Consequently (5) also holds for every finite descendant word of length at most two. This step does not differentiate an infinite OPE or assume a general null-jet decoupling statement.

Apply this construction to another three-insertion word \(W'\). All-point Hermiticity, already propagated from the source's low-point data, gives

\[
B(W',V_\Lambda(W))=\langle v_{W'},V_\Lambda(W)\rangle.
\]

The left side tends to \(B(W',W)\) by one ordinary single-pair OPE, and the right side tends to \(\langle v_{W'},v_W\rangle\) by weak convergence. Thus

\[
B(W',W)=\langle v_{W'},v_W\rangle.
\tag{6}
\]

For a word of length at most two use its already established Hilbert vector. Equation (6) then covers every mixed finite collection. This proves the claim.

This argument needs neither strong convergence of the canonical OPE truncations nor a simultaneous double-OPE limit. Conversely, (3) is only a sufficient target: the abstract positive example with near-degenerate exponents in [the analytic note](analytic-route.md) shows that a positive summed kernel can coexist with divergent norms of particular canonical truncations. No necessity claim is made for (3).

## What a different pair channel supplies

If the pairs \((A,B)\), \((B,C)\), or \((A,C)\) admit OPEs on overlapping configuration regions, each gives a family \(V_\Lambda^{(p)}(W)\) of the form (1). Exact single-pair consistency implies, for every fixed low-point probe \(Q\),

\[
\lim_\Lambda\langle Q,V_\Lambda^{(p)}(W)\rangle=B(Q,W),
\]

independently of the channel \(p\) and the allowed center. Therefore different fusion trees agree in the locally convex topology generated by these scalar probe functionals. This is a real constraint, not an independent choice of a six-point completion.

The desired additional conclusion is a bound in the Hilbert norm, such as (3). Replacing one tree by another does not itself give that bound: the norm of either finite truncation is a four-point double sum, and comparing the two finite truncations produces another four-point double sum. Crossing identifies the individual four-point entries, but an estimate on the growing quadratic form still has to be proved. Applying Cauchy–Schwarz after declaring \(W\) a Hilbert vector would assume the missing conclusion.

The already proved [exact null decoupling](cft-specific-route.md) removes finite algebraic ambiguities. It does not bound these quadratic forms for sequences approaching a null vector in Hilbert norm.

## Why all geometric probes do not automatically control the norm

There is a general obstruction stronger than the familiar warning that a dense set of probes need not be norming. It applies to all low-point field labels, all centers, all compact configuration sets, and all finite derivative orders at once.

**Compact-probe lemma.** Let \(\mathcal H\) be infinite dimensional, and let \(\mathscr K_1,\mathscr K_2,\ldots\) be compact subsets of \(\mathcal H\). There are distinct elements \(e_{j_n}\) of any prescribed orthonormal basis such that the vectors

\[
w_n=n e_{j_n}
\]

satisfy

\[
\sum_n\sup_{u\in\mathscr K_m}|\langle u,w_n\rangle|<\infty
\qquad\text{for every fixed }m,
\tag{7}
\]

although their partial sums have norms

\[
\left\|\sum_{n=1}^Nw_n\right\|^2=\sum_{n=1}^Nn^2\longrightarrow\infty.
\tag{8}
\]

To prove this, replace \(\mathscr K_m\) by the nested finite union of the first \(m\) compact sets. For each compact \(\mathscr K\),

\[
\sup_{u\in\mathscr K}|\langle u,e_j\rangle|\longrightarrow0.
\]

Indeed, use a finite norm net in \(\mathscr K\), pointwise convergence against its finitely many elements, and \(\|e_j\|=1\). Choose \(j_n\) larger than the preceding indices so that the supremum on \(\mathscr K_n\) is at most \(2^{-n}/n\). This gives (7) and (8).

For the CFT application, a low-point configuration map \(q\mapsto|Q(q)\rangle\) is norm continuous because

\[
\|Q(q)-Q(q')\|^2
=B(Q(q),Q(q))+B(Q(q'),Q(q'))
-2\operatorname{Re}B(Q(q),Q(q'))
\]

is continuous. Its image on a compact configuration set is therefore compact in \(\mathcal H\). The same argument applies to every descendant configuration map. The discrete field spectrum gives countably many field/component/derivative labels, and each configuration domain has a countable compact exhaustion. Consequently the compact sets in the lemma can exhaust every ordinary low-point probe and every finite derivative order on compact subsets of every coordinate region.

One can include local complex coordinate neighborhoods as well. A positive real-analytic low-point kernel gives a locally Hilbert-valued analytic configuration map: construct its finite jet vectors by finite differences and sum the vector Taylor series; the squared norm of a tail is controlled by the absolutely convergent double Taylor series of the kernel. The map therefore has a local Hilbert-valued holomorphic extension. A countable family of relatively compact complex charts provides further compact images for (7). In this form every scalar series in (7) converges normally and defines a holomorphic function in each chart, while (8) still holds.

Thus even absolute scalar convergence, locally uniform in every low-point configuration and every movable center, together with all finite derivative identities, cannot by itself imply bounded Hilbert partial sums. The vectors \(w_n\) may be chosen from a finite-energy orthonormal basis, so each term individually belongs to the ordinary algebraic state space.

This is a probe-topology example, not an OPE construction. It does not satisfy the prescribed conformal form of OPE coefficients, equality between all pair channels, or the complete hierarchy. Those additional relations could still imply (3). The lemma only rules out an argument that upgrades convergence solely because the available analytic geometric probes are overcomplete.

## Compact averaging and radial phase

Compact coherent-state averaging has a second elementary limitation. For a norm-continuous family \(u(k)\in\mathcal H\) on a compact finite-measure space, the operator

\[
S=\int |u(k)\rangle\langle u(k)|\,d\mu(k)
\]

is positive and trace class, with

\[
\operatorname{Tr}S=\int\|u(k)\|^2\,d\mu(k)<\infty.
\]

In infinite dimension it cannot satisfy \(S\geq cI\) for any \(c>0\). Hence compact averaging of finitely many bounded coherent-state families cannot provide a cutoff-independent lower frame bound on all of \(\mathcal H\). Allowing infinitely many field families with a singular or nonintegrable weight changes this argument, but then the finiteness of the corresponding higher-point integral is precisely an additional estimate to establish.

Spatial \(SO(d)\) rotations distinguish spin, not primary dimension: scalar primaries of arbitrarily different dimensions all have the trivial rotation type. The compact Euclidean conformal subgroup \(SO(d+1)\) does not preserve a fixed reflection ball, so Euclidean covariance does not supply its unitary action on that ball's fixed low-point form. Moving the ball relates different geometric forms and does not repair the norm estimate by itself.

Ordinary Fourier averaging in radial time also needs care. In one primary module, the radial energy spectrum is \(\Delta_i+\mathbb Z_{\geq0}\), and

\[
e^{2\pi iD}=e^{2\pi i\Delta_i}I.
\]

For arbitrary real primary dimensions these phases need not agree across modules. A common honest \(SO(2)\) action is therefore unavailable in general; the relevant positive-energy time group is its cover \(\mathbb R\). Averaging a phase \(e^{i(E-E')t}\) over \([0,2\pi]\) does not orthogonalize arbitrary energies. Over \([-T,T]\), the normalized phase Gram matrix for two energies separated by \(\delta\) has minimum eigenvalue

\[
1-\operatorname{sinc}(\delta T)
=\frac{\delta^2T^2}{6}+O(\delta^4T^4).
\]

The allowed near-degeneracy of primary dimensions therefore prevents a uniform lower estimate by a fixed finite averaging interval. An invariant mean on the Bohr compactification would formally orthogonalize all real frequencies, but applying it to the higher-word kernel would require a suitable bounded almost-periodic imaginary-time continuation and a justified interchange with the OPE. Neither is supplied by real-Euclidean analyticity alone.

## Analytic continuation and the remaining target

Analyticity propagates exact identities, including equality between channel limits, and it propagates an already positive open kernel. It does not change the Hilbert topology of the probe families described above. In particular, the existence of scalar analytic continuations is not a norm bound for their unknown vector-valued realization. An edge-of-the-wedge argument would have to establish an additional quantitative vector or spectral estimate before it could bridge this gap.

The concrete affirmative target from this route is (3), or a replacement family of finite reduced words that has both the required scalar OPE limits and a bounded Hilbert norm. Its norm is computed entirely from the source's already controlled four-point sector. A genuinely multichannel proof would have to derive such a bound from the common three-point coefficients and four-point crossing, or exploit a different consequence of the all-point consistency identities that identifies the six-point kernel directly. No such bound has been derived here.
