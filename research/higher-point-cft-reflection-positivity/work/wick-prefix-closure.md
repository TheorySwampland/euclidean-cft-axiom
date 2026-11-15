# Wick powers forced by a finite Gaussian prefix

Status: a consequence of the exact weak axioms, obtained on 2026-11-15; not independently reviewed. Gaussian elementary correlators through order \(2m\) force finite local scalar-primary combinations \(W_j\), \(0\leq j\leq m\), with the usual recursive Wick point-splitting rule inside every correlator. The proof extends [the Gaussian pair-regularity argument](gaussian-four-point-route.md) to unequal composite and elementary sources. Applied to [the signed contact ansatz](noise-cft-model.md), it removes the previously additional composite-closure hypothesis and excludes a first nonzero contact cumulant at every finite even order. The argument here is finite-prefix closure. The subsequent [Gaussian rigidity theorem](gaussian-rigidity.md) proves the all-order extension from the self-four-point function; the general positivity proposition remains open.

## Finite-prefix hypothesis

Let \(\phi\) be a real scalar primary of dimension \(\Delta\geq(d-2)/2>0\), with

\[
C(x,y)=\langle\phi(x)\phi(y)\rangle=|x-y|^{-2\Delta}.
\tag{1}
\]

Assume that every elementary \(N\)-point function for \(N\leq2m\) equals its Gaussian Wick value, including the vanishing odd functions. No assumption is made about higher elementary correlators or general mixed correlators.

**Theorem.** There are fields in the original local-field space

\[
W_0=\mathbf1,\qquad W_1=\phi,\qquad W_j\quad(2\leq j\leq m),
\tag{2}
\]

where \(W_j\) is a finite scalar-primary combination of dimension \(j\Delta\), with

\[
\langle W_j(x)W_j(y)\rangle=j!\,|x-y|^{-2j\Delta}.
\tag{3}
\]

For every fixed spectator word \(Y\), the function

\[
\begin{aligned}
R_j(z;y,Y)={}&\langle W_{j-1}(y)\phi(y+z)Y\rangle\\
&-(j-1)|z|^{-2\Delta}\langle W_{j-2}(y)Y\rangle
\end{aligned}
\tag{4}
\]

extends jointly real analytically through \(z=0\), and

\[
R_j(0;y,Y)=\langle W_j(y)Y\rangle.
\tag{5}
\]

These statements include finite spectator descendants. The fixed-real-spectator holomorphic source radius can be chosen from the geometric OPE margin alone, although the norm bound and the complex spectator neighborhood may depend on the labels. Every mixed correlator of the \(W_j\)'s and their derivatives whose total elementary degree is at most \(2m\) is the corresponding Gaussian Wick-composite correlator.

The fields in (2) are extracted finite OPE coefficients, not new fields adjoined to a hypothetical completion. Finite degeneracy or resonance between different particle degrees does not require an infinite change of primary basis.

## Inductive positive pair kernel

The case \(j=2\) is [pair regularity](gaussian-four-point-route.md). Its constant regular coefficient is the Gaussian \(W_2\) vector. The argument below also proves that case directly and works at the shortened value \(\Delta=(d-2)/2\).

Suppose \(W_0,\ldots,W_{j-1}\) have already been constructed with (4)–(5). Their mixed correlators can be computed by successively applying those exact point-splitting identities. When the total elementary degree does not exceed \(2m\), the input elementary function is Gaussian, and each such finite sequence of limits gives exactly the usual Wick result. There is no exchange of two infinite OPE sums or simultaneous collision limit in this induction.

The complete pair Gram kernel for \(W_{j-1}(y)\phi(y+z)\) uses elementary degree \(2j\leq2m\). It is therefore the same as the pair kernel in a positive generalized-free Fock model. Include the known field \(W_{j-2}(y)\) in this comparison; its norm and pair cross-inner-products have degrees \(2j-4\) and \(2j-2\), respectively, and are also fixed. Low-point positivity then identifies the closed span of this augmented pair family isometrically with the Gaussian one.

The isometry intertwines the radial contraction semigroups, since the pair vectors have the same homogeneous transformation law on both sides. Hence it intertwines the finite-energy projections. The subtraction in (4) is carried to the actual known field \(W_{j-2}\), rather than to an unspecified vector of the same dimension.

In the comparison Fock model, let \(v=|\phi\rangle\), and let \(w_k\) be the monic \(k\)-particle primary with norm squared \(k!\). With the fusion center at the origin,

\[
|\phi(z)W_{j-1}(0)\rangle
=(j-1)|z|^{-2\Delta}w_{j-2}
+a^\dagger(e^{z\cdot P}v)w_{j-1}.
\tag{6}
\]

The last term has only energies \(j\Delta+N\), \(N\geq0\); its coefficient at that energy is a homogeneous polynomial of degree \(N\) in \(z\). Its constant coefficient is \(w_j\). There are no descendants in the explicitly displayed contraction term: every uncontracted constituent remains at the fixed fusion center.

Transporting these finite-energy statements back to the actual pair Hilbert space proves that the identity (4), after the one known field contribution is subtracted, has polynomial local-field coefficients at energies \(j\Delta+N\). This conclusion does not rely on a nonresonance condition. If \(2\Delta\) is integral and energies in different Gaussian particle sectors coincide, the augmented pair-kernel isometry still preserves their vector coefficients, and every exact-energy projection remains finite dimensional.

## All-point regularity and the constant coefficient

Contract the actual single-pair OPE with arbitrary fixed spectators. The preceding identification gives

\[
R_j(z;y,Y)=\sum_{N=0}^{\infty}P_{j,N}(z;y,Y),
\qquad
P_{j,N}(tz;y,Y)=t^N P_{j,N}(z;y,Y).
\tag{7}
\]

Each term is a finite exact-energy aggregate. The source's original absolute primary-and-level convergence implies \(\sum_N|P_{j,N}(z;y,Y)|<\infty\) on a real source cube within the OPE margin. Subtraction of the known local field changes only finitely many terms at its fixed energy. All positive-degree polynomial terms vanish at \(z=0\), so the absolute series also makes sense there.

The homogeneous-polynomial complexification lemma in [the family-transfer note](family-transfer.md) gives normal convergence on a smaller complex source polydisk whose radius depends only on the geometric margin and \(d\). The cross argument of [the Gaussian four-point note](gaussian-four-point-route.md) then gives a joint complex neighborhood of \(z=0\) and the fixed spectator configuration: away from zero, the actual separated correlator supplies the spectator holomorphic slices; the common source disk supplies the other slices. Thus (7) is jointly real analytic through collision, and finite spectator derivatives are legitimate there.

Its constant vector is a finite local-field combination at energy \(j\Delta\), by local finiteness. Define that field to be \(W_j\). The isometry and (6) give its norm \(j!\).

It is also primary. Here is a direct finite Ward check, which does not require a chosen irreducible decomposition of the Gaussian pair space. The scalar action on the field at \(z\) is

\[
k_\mu=2z_\mu(z\cdot\partial+\Delta)-z^2\partial_\mu.
\tag{8}
\]

The fields \(W_{j-1}(0)\) and \(W_{j-2}(0)\) are primary by induction, and

\[
k_\mu |z|^{-2\Delta}=0.
\tag{9}
\]

Consequently the regular vector-valued expression in (6), transported to the actual OPE, obeys \(K_\mu R_j(z)=k_\mu R_j(z)\). Its constant coefficient is annihilated by \(K_\mu\), because every term of \(k_\mu\) contains at least one factor of \(z\). Rotation covariance makes that coefficient a scalar. It has dimension \(j\Delta\) by its energy. Taking the adjoint of the real point-splitting identity gives the same constant coefficient, so \(W_j\) is Hermitian in the local null quotient. This proves all claims about \(W_j\).

Equations (4)–(5) now hold with arbitrary spectators, so the next induction step is available. This completes the construction through \(j=m\).

## First nonzero contact cumulant

Consider the exact centered even elementary hierarchy from [the contact-model note](noise-cft-model.md), with covariance (1), and cumulants

\[
\kappa_{2k}=c_{2k}D_{2k,\Delta},\qquad k\geq2,
\qquad \kappa_{2k+1}=0.
\tag{10}
\]

The integral convention is

\[
\begin{aligned}
K_\mu(z,u;x)&=\left(\frac{z}{z^2+|u-x|^2}\right)^\mu,\\
D_{\mu_1,\ldots,\mu_N}(x_1,\ldots,x_N)
&=\int_{z>0}z^{-d-1}\,dz\,d^du\,
\prod_{i=1}^NK_{\mu_i}(z,u;x_i).
\end{aligned}
\tag{11}
\]

Suppose \(c_{2n}\ne0\) is the first nonzero higher cumulant, and \(2n\Delta>d\), so this separated contact integral is finite. For \(n=2\), the original elementary four-point logarithm already excludes a weak-CFT realization. Take \(n\geq3\). Elementary moments through \(2n-2\) are exactly Gaussian. Applying the theorem with \(m=n-1\) forces the fields \(W_0,\ldots,W_{n-1}\) and their all-point point-splitting identities.

Put \(k=n-1\). The actual mixed four-point function is consequently

\[
\begin{aligned}
&\langle W_k(x_1)\phi(x_2)W_k(x_3)\phi(x_4)\rangle\\
&\qquad=G^{\rm G}_{W_k\phi W_k\phi}(x_1,x_2,x_3,x_4)
+c_{2n}D_{k\Delta,\Delta,k\Delta,\Delta}(x_1,x_2,x_3,x_4).
\end{aligned}
\tag{12}
\]

Indeed, at elementary degree \(2n\), the only non-Gaussian partition is the single \(2n\)-element block. Every subtraction in (4) lowers the elementary degree by two and hence changes only the Gaussian part. The contact term survives with coefficient one, since \(K_\Delta^k=K_{k\Delta}\).

The merging limits used in (12) are finite. At an intermediate cluster containing \(s\leq n-1\) elementary constituents, the total bulk weight is \(2n\Delta\), and the strict endpoint margin is

\[
2n\Delta-2s\Delta\geq2\Delta>0.
\tag{13}
\]

For one recursive merger at scale \(\epsilon\), split a neighborhood of that cluster into radius at most \(2\epsilon\) and the surrounding annulus. Rescaling the inner region gives \(O(\epsilon^{2n\Delta-2s\Delta})\) times a fixed finite rescaled integral. On the annulus the merged denominator is a uniform bound, and its radial integral near radius zero has exponent \(2n\Delta-2s\Delta-1>-1\). The complement is uniformly integrable. The generic boundary condition is \(2n\Delta>d\). These estimates justify each successive limit in (12), without interchanging several OPEs.

For distinct nonzero \(a,b\) and a unit vector \(e\), the same annulus calculation as in the contact-model note gives

\[
\begin{aligned}
D_{k\Delta,\Delta,k\Delta,\Delta}(0,re,a,b)
={}&A_{d,n,\Delta}|a|^{-2k\Delta}|b|^{-2\Delta}
\log(1/r)+O(1),\\
A_{d,n,\Delta}
={}&\frac{\pi^{d/2}\Gamma(n\Delta-d/2)}{\Gamma(n\Delta)}>0.
\end{aligned}
\tag{14}
\]

The near pair has total weight \(n\Delta\), exactly half the total bulk weight, producing the radial measure \(ds/s\). The angular integral is finite and equals the displayed coefficient.

On the other hand, the source OPE for the now-established local pair \(W_k(0),\phi(re)\) is an absolutely convergent generalized power series with exponents

\[
\Delta_p+\ell-n\Delta.
\tag{15}
\]

They are bounded below and locally finite after finite exact-energy aggregation. The Gaussian term in (12) has its own ordinary convergent OPE. Subtracting it preserves absolute convergence and local finiteness of the union of exponent sets. A nonzero generalized power series of this kind has a lowest power and its nonzero leading coefficient, by dominated convergence at one fixed smaller OPE radius. It cannot be \(A\log(1/r)+O(1)\) with \(A\ne0\). Equations (12)–(15) contradict the literal OPE.

Thus every first nonzero even contact cumulant is excluded without an additional Wick-composite closure assumption. If \(2n\Delta\leq d\), the unsubtracted integral already diverges on generic boundary patches at separated external points, so that parameter range supplies no missing example either. The result concerns the exact integrals (10)–(11); a renormalized prescription or a nonperturbatively resummed interaction would require a different analysis.

## Scope of the advance

This closes a previously recorded gap in the contact-model exclusion by a specific balanced-collision logarithm. The later Gaussian rigidity theorem excludes a general first scalar-only non-Gaussian term after an exact generalized-free four-point function by a different argument, using operator domains and spectral uniqueness. The logarithm proof here remains an independent direct exclusion of the stated contact ansatz.

The finite-prefix theorem itself uses only positive one- and two-word kernels, exact Gaussian data at the stated finite orders, ordinary conformal Ward identities, spectral local finiteness, and the original all-point single-pair OPE. It assumes neither higher-word positivity nor a common Fock realization of the full hierarchy.

The subsequent [derivative-composite extension](gaussian-prefix-positivity.md) constructs every local Wick jet through degree \(m\) and proves its actual pair closure when the input degrees sum to at most \(m\). Repeated separated-pair replacement then gives pure elementary word positivity through length \(2m\), together with the specified mixed family. This extends the positivity consequence without asserting a longer Gaussian prefix.
