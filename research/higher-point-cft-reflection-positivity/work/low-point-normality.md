# Low-point complex OPE normality

Status: an unconditional analytic strengthening of [source-descendant convergence](descendant-convergence.md), obtained on 2026-11-15; not independently reviewed. Through five insertion positions, the grouped single-pair OPE is locally an \(\ell^1\)-valued holomorphic map in all positions. This permits local uniform convergence, compact smearing, and suitable analytic functionals in those coordinates. It does not establish a simultaneous six-point OPE or the unrestricted positivity proposition.

The proof uses the previously derived source polynomial structure and finite level-shift Ward identities. It introduces no spectral gap, density bound, or higher-word Hilbert positivity.

## Statement

Let

\[
F(x_1,x_2;y_1,\ldots,y_m)
=\sum_{k,n}g_{k,n}(x_1,x_2;y_1,\ldots,y_m),
\qquad m\leq3,
\tag{1}
\]

be a single-pair OPE about an allowed independent center. Each \(g_{k,n}\) retains the source's complete finite contraction for primary \(k\) and descendant level \(n\). Include the finite set of external tensor components as an additional finite-dimensional factor.

Near every separated real configuration strictly inside that OPE domain, the sequence

\[
\mathbf g=(g_{k,n})_{k,n}
\tag{2}
\]

has a holomorphic extension with values in \(\ell^1\). In particular, for every compact subset \(K\) of a sufficiently small complex neighborhood,

\[
\sup_{z\in K}\sum_{\Delta_k+n>N}|g_{k,n}(z)|
\longrightarrow0.
\tag{3}
\]

All finite coordinate derivatives have the same local property by Banach-valued Cauchy estimates. This strengthens pointwise absolute differentiated convergence to local uniform absolute convergence in all real coordinates for correlators with at most five insertion positions.

The assertion is a bound on the supremum of the summed tail. It does not assert summability of the separate suprema of every term.

## Complex source neighborhood

First fix all spectators and the center. The source-descendant proof organizes the energy band \(j\leq\Delta_k+n<j+1\) into one finite \(\ell^1\)-valued polynomial of source-shape coordinates. Its degree is \(O(j)\), independently of the number of primaries in that band. After stereographic coordinates, its only common denominators are fixed quadratic polynomials raised to powers \(O(j)\).

The Remez step in that proof gives, on a sufficiently small real shape box, a bound of the form

\[
\sup_{\text{real box}}\|\mathbf P_j\|_1
\leq C(1+j)^b e^{\eta j},
\tag{4}
\]

where \(\eta>0\) may be made arbitrarily small by shrinking the box and choosing the large-measure sublevel set appropriately. The bound is at a fixed reference radius \(r_0\) greater than the target source radius. The constants may depend on the fixed spectators.

Replace the subsequent real Markov derivative estimate by a complex polynomial estimate. Expand a polynomial of total degree \(O(j)\) in the tensor Chebyshev basis of the real box. Its coefficient norms in \(\ell^1\) are bounded by its real supremum times a dimension-only constant, because they are finite Bochner integrals against bounded Chebyshev factors. There are polynomially many such coefficients in \(j\).

On a thin complex neighborhood of a smaller interior real box, each Chebyshev polynomial has exponential growth base arbitrarily close to one. For one variable this follows from

\[
T_\ell(z)=\tfrac12
\left[(z+\sqrt{z^2-1})^\ell+(z-\sqrt{z^2-1})^\ell\right]:
\]

on a compact subinterval of \((-1,1)\), the moduli of the two factors tend uniformly to one as the imaginary displacement tends to zero. The tensor product estimate depends on total degree, not on the number of OPE terms. The rational denominators remain nonzero and incur another arbitrarily small exponential loss after a further shrinking.

Choose these losses smaller than the available radial margin \(\log(r_0/r_+)\), where the nearby complex radial variable obeys \(|r|\leq r_+<r_0\). The real exponents use the branch of \(\log r\) near the positive reference point. Exactly as in the real source proof, one obtains

\[
\sup_{\text{complex source neighborhood}}
\sum_{j\leq\Delta_k+n<j+1}|g_{k,n}|
\leq C(1+j)^B e^{-cj},
\qquad c>0.
\tag{5}
\]

The radial/shape coordinates are local holomorphic coordinates for the two source points away from their collision. Summing (5) proves the source-only \(\ell^1\)-valued holomorphic extension. No spectator derivative has been used at this stage.

## Ward evolution on the sequence

Put the center at the origin. The already established finite coefficient Ward identity is

\[
\mathscr W_X^{\rm spec}g_{k,n}
=-\sum_{q=-1}^{1}
\mathscr D_{X,q}^{\rm src}g_{k,n+q},
\tag{6}
\]

with negative descendant levels set to zero. The source operators are the ordinary first-order conformal differential actions of the two fixed external source fields, including their finite spin matrices. Their coefficients do not grow with the output labels \(k,n\). All output-representation dependence has already been absorbed into the finite coefficient identity and its level shift.

Let \(\mathsf S_q\) be the shift
\((\mathsf S_q\mathbf h)_{k,n}=h_{k,n+q}\). It is bounded on \(\ell^1\), with norm at most one. Thus the operator

\[
\mathcal B_X=-\sum_{q=-1}^{1}
\mathscr D_{X,q}^{\rm src}\mathsf S_q
\tag{7}
\]

is a first-order differential operator in the source variables with bounded operator coefficients on the sequence space. Finite component mixing can be included without changing this conclusion.

Choose two nested complex source polydisks. Cauchy's estimate gives, for intermediate radii \(r<s\),

\[
\|\mathcal B_X\mathbf h\|_r
\leq\frac{C}{s-r}\|\mathbf h\|_s,
\tag{8}
\]

where the norms are suprema of the \(\ell^1\) norm on the corresponding polydisks. Zero-order terms are absorbed by restricting \(s-r\leq1\).

For the \(j\)-th iterate, divide a fixed total radius loss into \(j\) equal steps. Then

\[
\|\mathcal B_X^j\mathbf g\|_r
\leq\left(\frac{Cj}{s-r}\right)^j\|\mathbf g\|_s
\leq j!\left(\frac{eC}{s-r}\right)^j\|\mathbf g\|_s.
\tag{9}
\]

Consequently,

\[
\sum_{j=0}^{\infty}\frac{t^j}{j!}\mathcal B_X^j\mathbf g
\tag{10}
\]

converges in the source-holomorphic \(\ell^1\) norm for sufficiently small complex \(t\). This is an elementary analytic evolution estimate; no unbounded level-shift generator is being exponentiated without a domain argument.

For each individual group, the Taylor coefficients in (10) coincide by (6) with those of the covariantly transported spectator configuration under the conformal flow generated by \(X\). Each original group is real analytic along the separated real flow. The identity theorem therefore identifies (10) with the actual transported groups on a common small real interval, even if their initial individual complex radii were not known uniformly.

The spectator spin and scaling transport is a finite invertible matrix, holomorphic near the identity of the conformal group. Removing that matrix gives the required \(\ell^1\)-valued continuation in the spectator flow parameter. Its norms may depend on the fixed external labels; no uniform primary-label bound is inferred.

## At most three spectators

For one, two, or three distinct spectator positions, the conformal group has an open orbit on their configuration space. At the chosen configuration, select finitely many generators whose vector fields span its tangent space. A product of their flows gives a local real-analytic coordinate map; the analytic inverse function theorem supplies its local holomorphic inverse.

Apply (10) successively to these finitely many flows, shrinking the source polydisk a finite number of times. This yields an \(\ell^1\)-valued holomorphic function of all spectator coordinates and the source coordinates. It agrees with every original OPE group on the real configuration region, so it proves (2).

A holomorphic \(\ell^1\)-valued map is continuous. Its image on a compact parameter set is compact in \(\ell^1\), and finite-coordinate truncations converge uniformly on compact subsets of \(\ell^1\). Local spectral finiteness makes the energy cutoffs such an increasing finite-coordinate exhaustion. This proves (3).

The center can vary as well: translate all points relative to it, apply the fixed-center result, and compose with that affine coordinate change. Specializing the center to a source point afterward is therefore legitimate wherever the original OPE geometry permits it.

For four or more spectators, the same proof still gives holomorphic \(\ell^1\) control along simultaneous conformal orbits. Those orbits leave spectator cross ratios fixed and no longer fill an open configuration neighborhood. Thus the theorem does not contradict the invariant-multiplier obstruction in [the spectator-regularity note](spectator-regularity.md).

## Domain uniformity

For fixed source field labels and a fixed separated reference geometry, the complex neighborhood above can be chosen independently of the spectator field labels. Only its norm bound can depend on them. In the source step, the polynomial degree is controlled by the two fixed source representations and the exchanged energy; the choice of complex thickness and radial loss is geometric. Changing spectator labels changes the coefficients and the sublevel bound \(M_\delta\), not those degree estimates or the required radius.

In the Ward step, the operators (7) involve only source differential actions and level shifts. Their analytic-evolution radius therefore depends on the fixed source labels and source neighborhood. Spectator spin and scaling factors are restored afterward by finite representation matrices and powers of the nonzero conformal scale factor. All have the same local holomorphic geometric domain, even when their norms or representation dimensions grow. The local inverse to the spectator orbit map also depends only on positions.

There is a useful additional uniformity under further source contraction. Fix a reference pair shape and normalize by the known external power. At a smaller radius \(s\) relative to that reference, each group is multiplied by \(s^{\Delta_k+n}\). For \(0<s\leq1\), this factor has modulus at most one. Thus the already obtained spectator complex neighborhood remains valid for every smaller real source radius, with the same normalized \(\ell^1\) bound. One need not shrink that neighborhood in proportion to the contracting pair separation.

These are statements about domains and normalized tails. They provide no uniform bound over the varying spectator primary labels. They also apply in regular conformal coordinate charts at infinity, which the locked source permits: the Ward vector fields and their finite tensor transport are analytic in those charts.

## Analytic functional and remaining interchange

Let \(\mathcal L\) be a scalar analytic functional bounded by the supremum norm on a compact subset \(K\) of the obtained complex neighborhood. After extending it to \(C(K)\), the Riesz representation theorem writes it as integration against a finite complex measure. Consequently,

\[
\sum_{k,n}|\mathcal L(g_{k,n})|
\leq \|\mathcal L\|\,
\sup_{z\in K}\sum_{k,n}|g_{k,n}(z)|<\infty.
\tag{11}
\]

The same estimate for tails identifies
\(\mathcal L(F)=\sum_{k,n}\mathcal L(g_{k,n})\).
Integration is performed before the sum; no sum of separate suprema is assumed. Finite derivatives and compact real smearing are particular cases.

This provides a tool for applying a fixed, sufficiently damped descendant functional to a five-point OPE and retaining absolute convergence of the original groups. The [family frame estimate](family-transfer.md) gives such analytic functionals within one fixed primary module when its coefficients are damped enough for the chosen complex neighborhood.

It does not justify summing those bounds over infinitely many input primary labels, nor does it immediately identify a six-point function with a norm. Establishing a common resummation domain and the necessary bounds for the full primary sum remains a separate task. In particular, no general resummed repeated-OPE convergence has been adopted as an axiom or claimed as a conclusion here.
