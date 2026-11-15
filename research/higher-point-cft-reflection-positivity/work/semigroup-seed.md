# Positive radial semigroup does not repair the abstract seed

Status: complete abstract construction from this exploration, 2026-11-15; not independently reviewed. The additional positive semigroup hypothesis below still does **not** imply positivity of the summed kernel. This is not an admissible CFT counterexample: no common conformal field algebra or crossing-consistent hierarchy is supplied.

The construction extends [the general seed counterexample](general-seed.md). Its new ingredient is a positive compact-resolvent semigroup that preserves an unbounded formal harmonic vector. Finite plateau padding makes all source-index sums absolutely convergent despite the semigroup's infinite matrix rows.

Subsequent CFT test: [spectral-residue.md](spectral-residue.md) proves that this particular construction fails the original source expansion against the lowest-energy one-field probe. Thus its abstract semigroup properties do not supply even that canonical CFT coefficient identity. The newer [fusion-order construction](fusion-order-lemma.md) fixes this abstract defect, but still lacks conformal intertwiners and a crossing-consistent hierarchy.

## Result

There are a Hilbert space \(\mathcal H\cong\ell^2\), a nonnegative self-adjoint \(D\) with simple discrete spectrum \(\{1,2,\ldots\}\), vectors \(v_i\in\mathcal H\), and strictly increasing locally finite positive source exponents \(\lambda_i\), such that

\[
 A_{ij}(\tau)=\langle v_i,e^{-\tau D}v_j\rangle,
 \qquad \tau>0,
\]

has the following properties.

* For every \(r,s\in(0,1)\) and \(\tau>0\), the inner and outer series in

    \[
    K_\tau(r,s)=\sum_i r^{\lambda_i}
    \left(\sum_j A_{ij}(\tau)s^{\lambda_j}\right)
    \]

    both converge absolutely.
* The reverse iterated sum agrees. The kernel is real symmetric on the real domain and jointly real analytic in \((r,s,\tau)\).
* Every finite coefficient matrix is positive semidefinite, for every \(\tau>0\).
* Nevertheless, \(K_\tau(e^{-1},e^{-1})<0\) for **every** \(\tau>0\).

After a unitary change of basis, \(D\) is literally diagonal as in the proposed abstract hypothesis. If the source exponents must also occur in the spectrum of \(D\), take the direct sum with an unused diagonal operator having eigenvalues \(\lambda_i\), and extend each \(v_i\) by zero. The resulting spectrum remains locally finite with finite multiplicities. One may likewise append an unused one-dimensional zero-energy vacuum. These observations address only spectral bookkeeping, not conformal representation or OPE consistency.

## Strengthened approximation lemma

Write \(H=\{z:\operatorname{Re}z>0\}\), and let

\[
 P(z)=\sum_\ell a_\ell e^{-\mu_\ell z}
\]

be a real exponential polynomial. Given a compact \(C\subset H\), an arbitrary \(a>0\), a new base \(M>\max\mu_\ell\), and a fixed finite \(p>0\), there exist real exponential polynomials \(Q\), supported on a finite set of exponents at least \(M\), for which

\[
 E=\sup_C|P-Q|\longrightarrow0,
 \qquad E(1+B_Q(a))^p\longrightarrow0,
 \qquad B_Q(a)=\sum_\nu|q_\nu|e^{-\nu a}.
\]

This is the lemma in [the general seed note](general-seed.md) with arbitrary fixed powers of the coefficient norm. In its proof choose \(\epsilon>0\) so small that

\[
 r=\sup_C|1-e^{-\epsilon z}|,
 \qquad R=1+e^{-\epsilon a},
 \qquad rR^p<1.
\]

The same truncated binomial polynomials satisfy \(E_m\leq \operatorname{poly}(m)r^m\) and \(B_{Q_m}(a)\leq\operatorname{poly}(m)R^m\), so their product with the stated power tends to zero. The coefficient-norm parameter \(a\) need not equal the minimum real part of \(C\).

## Padded exponential polynomial

Use the exhaustion

\[
 C_j=\{z\in H:\operatorname{Re}z\geq1/j,\ |z|\leq j\}.
\]

Fix \(\gamma=10\) and \(\eta=e^{-1}/10\). Put \(p_1(z)=e^{-z}\) and \(N_1=0\). Construct \(p_{j+1}\) on a new finite spectral block above the previous block, with a gap of at least one. For

\[
 B_j(a)=\sum_{i\in I_j}|a_i|e^{-\lambda_i a},
 \qquad p_j(z)=\sum_{i\in I_j}a_i e^{-\lambda_i z},
\]

define, after selecting the new polynomial,

\[
 N_{j+1}=\max\left\{N_j+1,(j+1)^2,
 \left\lceil(j+1)\log(1+B_{j+1}(1/(j+1)))\right\rceil\right\}.
\]

Demand simultaneously that

\[
 E_j:=\sup_{C_j}|p_j-p_{j+1}|
 \leq \eta 2^{-j}e^{-\gamma N_{j+1}}.
 \tag{1}
\]

This apparently implicit demand is feasible. With \(N_j\) already fixed, \(e^{\gamma N_{j+1}}\) is bounded by a fixed constant times

\[
 (1+B_{j+1}(1/(j+1)))^{\gamma(j+1)}.
\]

Apply the strengthened lemma with this fixed power and make its product with \(E_j\) small enough. Thus the new polynomial and the new plateau endpoint can be chosen together. Each \(N_j\) is finite.

Define the padded sequence

\[
 y_n(z)=p_j(z)\quad\text{when}\quad N_j\leq n<N_{j+1},
 \qquad n\geq0.
\]

The polynomial sequence converges locally uniformly on \(H\) to a holomorphic real-type function \(g(z)\). Put

\[
 e_n(z)=y_n(z)-g(z).
\]

On every compact subset of \(H\), this sequence has an exponential bound

\[
 |e_n(z)|\leq C_Ce^{-\gamma n}.
 \tag{2}
\]

Indeed, for \(z\in C_J\) and \(j\geq J\), the tail beginning at plateau \(j\) is bounded by

\[
 \sum_{\ell\geq j}E_\ell
 \leq\eta2^{1-j}e^{-\gamma N_{j+1}},
\]

which implies (2) for all sufficiently late plateaus; finitely many earlier coordinates cause no difficulty. At \(z=1\), every plateau obeys the sharper bound \(|e_n(1)|\leq\eta e^{-\gamma n}\).

The absolute source coefficient weights grow subexponentially in the padded coordinate. For every fixed \(a>0\) and \(\varepsilon>0\),

\[
 B_j(a)\leq C_{a,\varepsilon}e^{\varepsilon n}
 \quad\text{for}\quad N_j\leq n<N_{j+1}.
 \tag{3}
\]

For large \(j\), use \(a\geq1/j\), \(B_j(a)\leq B_j(1/j)\leq e^{N_j/j}\), and \(1/j\leq\varepsilon\). This is the purpose of the padding. Each source block occurs in only finitely many coordinates, so all source vectors defined below belong to \(\ell^2\).

## Positive semigroup

On sequences indexed by \(n\geq0\), set

\[
 w_n=2^{n/2},\qquad
 (Cu)_n=w_n(u_n-2u_{n+1}).
\]

On finitely supported sequences, \(C\) is a well-defined operator into \(\ell^2\), and its transpose has

\[
 (C^*h)_0=h_0,\qquad
 (C^*h)_n=w_nh_n-2w_{n-1}h_{n-1}\quad(n\geq1).
\]

The formal identities relevant below are

\[
 C\mathbf1=-w,\qquad C^*w=e_0^{\mathrm{basis}}.
 \tag{4}
\]

Take the self-adjoint Jacobi operator

\[
 D_{nn}=3n+2,\qquad
 D_{n,n+1}=D_{n+1,n}=-\sqrt2(n+1).
 \tag{5}
\]

It is the Hilbert-space conjugate of minus the birth-death Markov generator with birth rates \(2(n+1)\), death rates \(n\), and reversible measure \(\pi_n=2^n\). This chain is nonexplosive: its total jump rate is linear in its state, so comparison with a linear pure-birth chain prevents infinitely many jumps in finite time. Its transition probabilities \(P_\tau(n,m)\) therefore sum to one.

Writing \(S_\tau=e^{-\tau D}\), reversibility gives

\[
 S_\tau(n,m)=\frac{w_n}{w_m}P_\tau(n,m)
 =S_\tau(m,n),
 \qquad S_\tau w=w.
 \tag{6}
\]

The last equality is an absolutely convergent rowwise identity for the non-square-summable vector \(w\); it is not a Hilbert-space zero eigenvector.

For completeness, \(D\) has exactly the simple spectrum \(1,2,\ldots\). Identify \(\ell^2\) with Hardy space via \(u\mapsto F(z)=\sum_nu_nz^n\). The differential expression is

\[
 DF=(3z-\sqrt2(1+z^2))F'+(2-\sqrt2z)F.
\]

For \(a=1/\sqrt2\), the functions

\[
 F_m(z)=\sqrt{1-a^2}\frac{(z-a)^m}{(1-az)^{m+1}},\qquad m\geq0,
\]

form an orthonormal basis, by the unitary weighted composition operator of the disk automorphism \((z-a)/(1-az)\). Direct differentiation gives \(DF_m=(m+1)F_m\). The Jacobi expression is essentially self-adjoint on finite sequences by the divergent reciprocal-off-diagonal sum \(\sum_n1/(\sqrt2(n+1))\). Thus these eigenvectors identify its unique self-adjoint realization. Alternatively, compactness follows from the quadratic-form bound

\[
 D\geq(3-2\sqrt2)N+(2-\sqrt2)I,
\]

where \(N\) is the coordinate number operator. All uses of \(D\) below can therefore be transferred to its diagonal eigenbasis.

## Exponential moment estimate

For \(b=e^{-\tau}\), the transition probability generating function is

\[
 \sum_mP_\tau(n,m)z^m=h_\tau(z)g_\tau(z)^n,
\]

where

\[
 h_\tau(z)=\frac{b}{(2-b)-2(1-b)z},\qquad
 g_\tau(z)=\frac{(1-b)+(2b-1)z}{(2-b)-2(1-b)z}.
 \tag{7}
\]

These formulas follow by the branching-process generating-function equation with immigration, or by substitution into the backward equations and the initial condition at \(\tau=0\). Their denominator is positive in an interval strictly larger than \([0,1]\). At \(z=1\), both functions are one.

Consequently, for every fixed \(\tau>0\) and \(a>0\), there is \(b'>0\) so that

\[
 \sum_n w_ne^{b'n}|(S_\tau u)_n|
 \leq h_\tau(e^{b'})
 \sum_mw_m|u_m|g_\tau(e^{b'})^m
 \leq h_\tau(e^{b'})\sum_mw_me^{am}|u_m|.
 \tag{8}
\]

Here choose \(b'\) small enough that \(\log g_\tau(e^{b'})<a\), use positivity and symmetry of \(S_\tau\), and then (7). The choice can be uniform on a compact positive \(\tau\)-interval. In particular, the semigroup maps a sequence with one positive exponential moment in \(\ell^1(w)\) to a sequence with another such moment. It does so for every finite \(\tau\), although the output exponent may shrink as \(\tau\) increases.

## Source vector and absolute convergence

Let \(\chi_j\) be the indicator of the finite plateau \([N_j,N_{j+1})\). For each source exponent \(i\in I_j\), set

\[
 v_i=a_iC\chi_j\in\ell^2,
 \qquad A_{ik}(\tau)=\langle v_i,S_\tau v_k\rangle.
\]

These vectors are finite in the coordinate basis used in (5). Their Gram matrices have the required positivity for all \(\tau>0\).

Define

\[
 U(z)=Ce(z).
\]

By (2), \(U\) is a holomorphic \(\ell^2\)-valued function and has a positive exponential moment in \(\ell^1(w)\), locally uniformly in \(z\). Equation (8) gives the same moment property, with a possibly smaller exponent, for \(S_\tau U(z)\). It also gives that property for \(S_\tau v_i\), since \(v_i\) has finite support. If \(h\) has this property, then \(C^*h\) has a positive exponential moment in ordinary \(\ell^1\).

For fixed \(i\), the absolute inner source sum is bounded by

\[
 \sum_k e^{-\lambda_k\operatorname{Re}z}|A_{ik}(\tau)|
 \leq\sum_j B_j(\operatorname{Re}z)
 \left|\sum_{n=N_j}^{N_{j+1}-1}(C^*S_\tau v_i)_n\right|<\infty.
 \tag{9}
\]

The final inequality follows by bounding each block sum by the sum of its absolute terms, then combining its exponential moment with the subexponential source-weight bound (3).

Absolute summation, (4), and (6) identify the inner value for \(i\in I_j\) as

\[
 \sum_k A_{ik}(\tau)e^{-\lambda_k z}
 =a_i\left[-g(z)\mathbf1_{\{j=1\}}
 +\sum_{n=N_j}^{N_{j+1}-1}(C^*S_\tau U(z))_n\right].
 \tag{10}
\]

To justify the identity directly, pair \(S_\tau v_i\) with \(Cy=-gw+U\); the weighted moment permits moving \(C\) by absolute summation, and \(\langle S_\tau v_i,w\rangle=\langle v_i,w\rangle\). The last pairing equals \(a_i\mathbf1_{\{j=1\}}\).

The outer absolute sum now follows from the same estimate, with \(S_\tau U(z)\) in place of \(S_\tau v_i\). The extra term in (10) lies in the first finite source block. This proves absolute convergence at each of the two specified stages, without asserting ungrouped joint absolute convergence.

## Evaluation and negative diagonal

Use logarithmic variables \(r=e^{-z}\), \(s=e^{-\zeta}\), initially positive real. Summing (10), and using the same absolute pairing arguments, gives

\[
 \mathcal K_\tau(z,\zeta)
 =\langle U(z),S_\tau U(\zeta)\rangle
 -g(z)g(\zeta)-g(z)e_0(\zeta)-e_0(z)g(\zeta).
 \tag{11}
\]

The displayed inner product is real bilinear for real vectors; for complex \(z,\zeta\), use its bilinear holomorphic extension. One identity used here is

\[
 \langle w,Ce(z)\rangle=e_0(z),
\]

which telescopes because \(2^ne_n(z)\to0\). The other is \(\langle w,S_\tau U\rangle=\langle w,U\rangle\), justified by (8) and conservativity.

Equation (11) is symmetric. It also proves joint holomorphy on \(H\times H\times\{\operatorname{Re}\tau>0\}\), since \(S_\tau\) is a bounded analytic semigroup there and \(U\) is Hilbert-valued holomorphic. In particular, it gives the required joint real analyticity. Symmetry identifies the reverse iterated sum with the original value.

At \(z=1\), (2) gives

\[
 \|U(1)\|^2\leq
 \eta^2\frac{(1+2e^{-\gamma})^2}{1-2e^{-2\gamma}}
 <2\eta^2,
 \qquad |e_0(1)|\leq\eta.
\]

Since \(g(1)+e_0(1)=p_1(1)=e^{-1}\), positivity and contractivity of \(S_\tau\) imply

\[
 \begin{aligned}
 \mathcal K_\tau(1,1)
 &\leq\|U(1)\|^2-g(1)^2-2g(1)e_0(1)\\
 &=\|U(1)\|^2+e_0(1)^2-e^{-2}\\
 &<3\eta^2-e^{-2}=-\frac{97}{100}e^{-2}<0.
 \end{aligned}
\]

This holds for every \(\tau>0\), completing the abstract counterexample.

## Why diagonal damping of the old factor fails

There is a useful distinction from merely damping the coordinate rows of the original \(C\). Suppose \(D\) is diagonal in that coordinate basis, with energies tending to infinity, and put \(a_n=e^{-\tau E_n}\), \(w_n'=2^{n-1}a_n\). The old nearly constant polynomial sequence produces the non-error row residue \((2w_{n-1}'-w_n')g\). The original error estimates make the remaining residues summable. Thus outer absolute convergence would force

\[
 \sum_{n\geq2}2^{n-1}|a_{n-1}-a_n|<\infty.
\]

Because \(a_n\to0\), telescoping then yields

\[
 \sum_{n\geq1}2^{n-1}a_n
 \leq\sum_{k\geq2}(2^{k-1}-1)|a_{k-1}-a_k|<\infty.
\]

The damped formal vector is consequently square summable, the boundary term vanishes, and its kernel is positive. No monotonicity of the energies is needed. The construction above avoids this restricted obstruction by choosing a semigroup whose eigenbasis differs from the coordinate basis of the divergent formal vector.

## CFT boundary

This result closes one proposed abstract repair: a lower-word Hilbert space, a positive radial semigroup with locally finite finite-multiplicity spectrum, and absolute iterated OPE-shaped sums for every positive separation still do not alone force a positive higher-word kernel.

Its failure is visible at large separation. Every fixed \(A_{ij}(\tau)\) tends to zero exponentially because \(D\geq1\), whereas (11) has the generally nonzero limit

\[
 \mathcal K_\infty(z,\zeta)
 =-g(z)g(\zeta)-g(z)e_0(\zeta)-e_0(z)g(\zeta).
\]

The iterated source sum retains a spurious zero-energy contribution that is absent from the intermediate Hilbert spectrum. A genuine radial spectral expansion of the complete higher-point correlator with the correct intermediate coefficients would exclude this mechanism. That expansion, or a uniform large-separation estimate sufficient to recover it, is an additional conclusion to derive from the exact CFT axioms; it is not supplied by the abstract assumptions proved insufficient here. Appending unused zero or source-energy eigenvectors does not identify this spurious contribution with their physical matrix elements.

The zero energy is not essential. For any \(\mu>0\), replace \(D\) on the active summand by \(D+\mu I\). All coefficient kernels and both iterated sums are multiplied by \(e^{-\mu\tau}\). The negative diagonal persists, while the summed kernel tends to zero as \(\tau\to\infty\). Its unwanted contribution now has energy \(\mu\), below the active Hilbert spectrum \(\mu+1,\mu+2,\ldots\). One can append an unused eigenvector of energy \(\mu\) as well: the support of a formal spectral expansion then matches the enlarged spectrum, but its coefficient still disagrees with the true intermediate matrix elements. Consequently ordinary large-separation clustering, or spectral-support bookkeeping alone, does not repair this abstract construction. The missing identification concerns the actual spectral coefficients.

This energy shift has a separate conformal limitation. The later [finite-rank defect theorem](finite-rank-conformal-defect.md) shows that a finite-rank negative residual, when built from canonical Hilbert-valued word probes in an actual analytic conformal kernel, must carry the trivial connected conformal representation. The positive-dimensional residual above cannot satisfy all those Ward identities. This does not change the abstract example or turn the extra assumptions of that theorem into established CFT properties.

No statement here establishes conformal covariance, primary-descendant intertwining relations, common three-point constants, crossing, or the complete all-point single-pair OPE. The fixed CFT proposition remains unresolved.
