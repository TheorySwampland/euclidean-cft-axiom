# Descendant source convergence

Status: a proof of the source-descendant extension of the single-pair OPE, and an extension to arbitrary descendant spectators when there are at most three spectator positions, obtained in the sixth research batch on 2026-11-15; not independently reviewed. The fixed higher-point positivity proposition remains unresolved. The proof uses the exact primary-and-level grouping in the [input proposition](../input/108-higher-point-cft-reflection-positivity.md), two-point positivity, conformal covariance, and pointwise absolute convergence. It does not use higher-point reflection positivity or a bound on spectral density.

The useful conclusion is stronger than the initial Baire-plus-extra-contraction argument: for fixed ordinary spectator insertions and a fixed OPE center, every finite derivative in either of the two fused source positions converges absolutely throughout the original open OPE ball. Convergence and its differentiated version are locally uniform in the source positions. A finite-level Ward argument then handles all coordinate derivatives in correlators with at most five insertion positions. For an unrestricted number of spectators, spectator differentiation remains a separate issue.

The subsequent [complex normality theorem](low-point-normality.md) strengthens this result: it makes the sequence of grouped terms locally holomorphic with values in \(\ell^1\) in all coordinates through five points. Its proof analytically exponentiates the finite level-shift Ward action derived here. The unrestricted spectator cross-ratio directions remain outside that result.

## Statement

Fix two primary components \(\mathcal O_i,\mathcal O_j\), an OPE center \(z\), and finitely many ordinary primary/component spectators outside \(B(z,R)\). Write the literal grouped expansion as

\[
F(x_1,x_2)=\sum_{k,n}g_{k,n}(x_1,x_2;z),
\qquad x_1,x_2\in B(z,R),\quad x_1\ne x_2.
\tag{1}
\]

Each \(g_{k,n}\) includes the finite sum over all tensor structures, output tensor components, and descendant multiindices of total level \(n\), precisely as in source equations (2.35)–(2.38). Set \(E_{k,n}=\Delta_k+n\).

**Theorem.** For any finite multiindices \(\alpha,\beta\),

\[
\partial_{x_1}^{\alpha}\partial_{x_2}^{\beta}F
=\sum_{k,n}\partial_{x_1}^{\alpha}\partial_{x_2}^{\beta}g_{k,n}.
\tag{2}
\]

The series is absolutely convergent at every configuration in (1). On every compact subset \(K\) of that source-position domain,

\[
\sup_{(x_1,x_2)\in K}
\sum_{E_{k,n}\ge N}
\left|\partial_{x_1}^{\alpha}\partial_{x_2}^{\beta}g_{k,n}\right|
\longrightarrow0.
\tag{3}
\]

The constants can depend on the fixed spectators and center. They need not be uniform over all spectator labels, output-primary labels in a second fusion, or varying spectator geometries.

## Finite polynomial structure

Let \(V\) be the vector representation of \(SO(d)\), let \(s=\lfloor d/2\rfloor\), and realize the two fixed external tensor representations in \(V^{\otimes r_i}\), \(V^{\otimes r_j}\). For each output representation choose its canonical tensor rank \(r_k\), the sum of the absolute values of the highest-weight row lengths.

Two-point positivity gives

\[
r_k\le s\Delta_k.
\tag{4}
\]

Indeed, on a highest-weight primary vector with maximal rotation weight \(h_1\), the norms of the two level-one vectors \((P_1\pm iP_2)v\) are proportional to \(\Delta_k\pm h_1\). Their positivity implies \(\Delta_k\ge h_1\). There are at most \(s\) canonical tensor rows, each of absolute length at most \(h_1\). This argument uses only the positive one-field conformal module; dimension-zero scalar sectors cause no exception.

At source positions \((r\omega,0)\), \(\omega\in S^{d-1}\), and center zero, the level-\(m\) coefficient has homogeneity \(\Delta_k+m-\Delta_i-\Delta_j\). Its angular coefficient is a rotation-equivariant map into

\[
V_i\otimes V_j\otimes V_k^*\otimes\operatorname{Sym}^m V^*.
\]

This representation embeds in \(V^{\otimes(r_i+r_j+r_k+m)}\). An equivariant function on the sphere can contain a spherical harmonic of degree \(\ell\) only if the corresponding harmonic representation occurs in its target. The maximal rotation weight of \(V^{\otimes L}\) is at most \(L\); the degree-\(\ell\) harmonic representation has maximal weight \(\ell\). Thus each component is a spherical polynomial of degree at most \(r_i+r_j+r_k+m\).

Keep the center independent of both source positions, and use coordinates

\[
x_2=z+rv,\qquad x_1=z+r(v+\omega),
\qquad r>0,\quad\omega\in S^{d-1},\quad v\in\mathbb R^d.
\tag{5}
\]

Translation covariance gives the formal coefficient identity obtained by applying \(e^{rv\cdot P}\) to the expansion at \((r\omega,0)\). At total output level \(n\), only the finitely many initial levels \(m\le n\) contribute. Their translation factors have \(v\)-degree \(n-m\). Therefore, after the exact finite grouping and contraction with the fixed spectator correlator,

\[
g_{k,n}(r,\omega,v;z)
=r^{E_{k,n}-a}P_{k,n}(\omega,v;z),
\qquad a=\Delta_i+\Delta_j,
\tag{6}
\]

where \(P_{k,n}\) is the restriction of a polynomial in \((\omega,v)\) of total degree at most

\[
L_{k,n}\le r_i+r_j+r_k+n
\le r_i+r_j+sE_{k,n}.
\tag{7}
\]

This step does not split the source's grouped scalar term into an infinite series. The translation identity is finite at each prescribed level. If the output module is short, coefficient ambiguities in null descendants have zero correlators by the previously established [all-point null identity](cft-specific-route.md), and can be removed before this finite calculation.

## Polynomial estimate

The required large-subset form of Remez's inequality is the following. For a polynomial \(Q\) of degree at most \(L\) on a convex box \(B\subset\mathbb R^M\), and a measurable subset \(A\subset B\) with \(|B\setminus A|\le\delta|B|\),

\[
\sup_B|Q|
\le T_L\!\left(\frac{1+\delta^{1/M}}{1-\delta^{1/M}}\right)
\sup_A|Q|
\le e^{L\eta_M(\delta)}\sup_A|Q|,
\tag{8}
\]

where \(\eta_M(\delta)\to0\) as \(\delta\downarrow0\). Here \(T_L\) is the Chebyshev polynomial, and one may take \(\eta_M(\delta)=\operatorname{arcosh}((1+\delta^{1/M})/(1-\delta^{1/M}))\). This is the Brudnyi–Ganzburg inequality, recorded as Theorem 1.2 in [Brudnyi–Yomdin, *Norming Sets and Related Remez-type Inequalities*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5E124D9BA55A40737B6301E83B10B2D5/S1446788715000488a.pdf/norming-sets-and-related-remez-type-inequalities.pdf).

Equation (8) also holds for a polynomial with values in any finite-dimensional complex normed space, with no dimension factor. At a target point choose a norm-one real linear functional attaining the vector norm; its application to \(Q\) is a real scalar polynomial, and apply (8). The same duality argument gives the ordinary box Markov estimate

\[
\sup_B\|\partial^\gamma Q\|
\le C_{B,\gamma}(1+L)^{2|\gamma|}\sup_B\|Q\|.
\tag{9}
\]

For (9), apply the one-variable Markov inequality successively to coordinate slices. All constants are independent of the dimension of the target normed space.

## Energy band estimate

Fix a target configuration \((r_*,\omega_*,v_*)\) in (5). Since its OPE inequalities are strict, choose \(r_0>r_*\) such that the configuration with the same shape at \(r_0\) is still inside the OPE ball. Choose a small compact shape box about \((\omega_*,v_*)\), contained in the convergence region at \(r_0\).

Use a stereographic chart \(u\mapsto\omega(u)\) near \(\omega_*\), with denominator \(D(u)=1+|u|^2\). The shape box is now an ordinary convex box \(B\) in \((u,v)\in\mathbb R^{2d-1}\). By shrinking it, the ratio

\[
\kappa_B=\frac{\max_B D}{\min_B D}
\tag{10}
\]

can be made arbitrarily close to one.

For each integer \(m\ge0\), collect the original terms with \(m\le E_{k,n}<m+1\) into a finite vector

\[
\mathbf P_m(u,v)
=\left(r_0^{E_{k,n}-a}P_{k,n}(\omega(u),v)\right)_{m\le E_{k,n}<m+1}
\tag{11}
\]

equipped with its \(\ell^1\) norm. The vector is finite because the primary spectrum is locally finite and each descendant level is finite dimensional. Its length is not estimated. Choose an integer \(L_m\le C_0+C_1m\) bounding every degree in this band. Then

\[
\mathbf Q_m=D^{L_m}\mathbf P_m
\tag{12}
\]

is a vector polynomial of degree at most \(3L_m\). The rough factor three is sufficient: stereographic substitution has quadratic numerator and denominator, and the additional \(v\)-degree is at most \(L_m\).

The literal OPE supplies the finite measurable function

\[
S(u,v)=\sum_{k,n}
\left|r_0^{E_{k,n}-a}P_{k,n}(\omega(u),v)\right|<\infty
\qquad((u,v)\in B).
\tag{13}
\]

For any chosen \(\delta>0\), continuity from below of Lebesgue measure gives a finite \(M_\delta\) for which

\[
A_\delta=\{(u,v)\in B:S(u,v)\le M_\delta\}
\]

has complement of measure at most \(\delta|B|\). The same set controls every energy band. Apply the vector version of (8) to \(\mathbf Q_m\), then divide by \(D^{L_m}\):

\[
\sup_B\|\mathbf P_m\|_1
\le M_\delta\kappa_B^{L_m}
e^{3L_m\eta_{2d-1}(\delta)}.
\tag{14}
\]

By (9) and the finite product rule for \(D^{-L_m}\), every fixed shape derivative satisfies

\[
\sup_B\|\partial_{u,v}^{\gamma}\mathbf P_m\|_1
\le C_\gamma M_\delta(1+m)^{b_\gamma}
\kappa_B^{L_m}e^{3L_m\eta_{2d-1}(\delta)}.
\tag{15}
\]

The constants in (15) can depend on the box and derivative order but not on the number of terms in the band. Since \(\log\kappa_B\) and \(\eta_{2d-1}(\delta)\) can both be made arbitrarily small, (15) has arbitrarily small exponential growth in energy, at the cost of making the box smaller and the overall constant larger.

## Differentiated convergence

Choose \(r_*<r_+<r_0\), and restrict \(r\) to a compact interval around \(r_*\) with upper endpoint \(r_+\). First choose the shape box small enough, and then choose \(\delta\) small enough, that the exponential rate on the right of (15) is strictly less than

\[
\log(r_0/r_+).
\tag{16}
\]

Multiplying component \((k,n)\) of (11) by \((r/r_0)^{E_{k,n}-a}\) recovers the corresponding grouped OPE contribution. A radial derivative introduces only a fixed power of \(E_{k,n}\), besides bounded powers of \(r^{-1}\) on this compact interval. In the coordinates (5), each derivative in either source position is a linear combination of radial and shape derivatives with smooth bounded coefficients. Consequently, for every fixed \(\alpha,\beta\), there are \(C,b,c>0\) such that

\[
\sup_{r,u,v}
\sum_{m\le E_{k,n}<m+1}
\left|\partial_{x_1}^{\alpha}\partial_{x_2}^{\beta}g_{k,n}\right|
\le C(1+m)^b e^{-cm}.
\tag{17}
\]

Summing (17) over \(m\ge N\) proves locally uniform absolute tails for every derivative. Finite energy partial sums can therefore be differentiated, and their derivatives converge to the derivative of their original limit, which is the analytic correlator \(F\). This proves (2)–(3) near the chosen target. A finite cover proves (3) on every compact source-position set.

No density estimate is hidden in this proof: one \(\ell^1\)-valued polynomial encodes every term in each energy band, and the estimates do not depend on its dimension. No lower bound on gaps between different real dimensions is needed. A finite band is a proof device only; the established absolute convergence remains that of the original \((k,n)\) scalar groups.

## Center and parameter qualification

The theorem holds for any fixed center permitted by the source ball condition. To obtain descendants of either fused source, differentiate with the center held independent, and only then specialize it to an external position if desired. For example, putting \(z=x_2\) after differentiating gives the conventional center-at-the-second-source descendant OPE. If one instead writes the moving-center formula first, a derivative of the center shifts output level by one; for any finite derivative order, the fixed-center formula and this formula differ only by finite level shifts and finite product rules, already controlled by (2).

A useful weaker uniform statement is also available when the center and spectators vary. At one fixed radius, the partial sums of the already grouped absolute series are continuous in all these variables. Baire's theorem provides a nonempty product subregion on which their sum is uniformly bounded. An \(L^1\) polynomial extrapolation estimate on the shape variables then costs at most \(C^{E_{k,n}}\). An additional fixed radial contraction absorbs this cost and all derivative powers. This yields (17) uniformly on some open spectator/center region, with the center treated as an undifferentiated parameter. The integration must precede the sum over groups; equivalently, keep the supremum over parameters outside the summed tail. One must not replace a pointwise bound on a sum by the sum of individual parameter suprema.

The full-radius proof above does not give a neighborhood-independent value of \(M_\delta\) as arbitrary spectators vary. Thus it proves pointwise-in-spectator source differentiation and source-local uniformity, plus the separate Baire open-region version. It does not prove local uniform convergence in every coordinate of an arbitrary correlator.

## Ward action and a finite level shift

There is a further consequence of the source theorem which does not require a spectral-gap hypothesis. Fix the center at the origin, and let \(c_{k,n}(x_1,x_2)\) denote the finite output-state coefficient vector before its contraction with the spectator correlator. Write that contraction as \(g_{k,n}=\ell(c_{k,n})\), where the same spectator functional \(\ell\) acts on all finite descendant levels.

For a conformal generator \(X\), decompose its action at the center according to output energy grade:

\[
Q_X=Q_{X,+}+Q_{X,0}+Q_{X,-}.
\tag{18}
\]

These are respectively a linear combination of translations \(P\), of dilations and rotations \(D,M\), and of special conformal generators \(K\). They shift the descendant level by \(+1,0,-1\). The formal conformal intertwining property of the OPE gives the finite coefficient identities

\[
Q_{X,q}c_{k,n}
=\mathscr D^{\mathrm{src}}_{X,q}c_{k,n+q},
\qquad q\in\{-1,0,1\},
\tag{19}
\]

where \(\mathscr D^{\mathrm{src}}_{X,q}\) is the usual first-order conformal differential action on the two external primaries, including their finite spin matrices and scaling terms. A coefficient with negative level is zero. Equation (19) follows by equating a single level in \(Q_{X,q}\sum_n c_{k,n}=\mathscr D^{\mathrm{src}}_{X,q}\sum_n c_{k,n}\); it is an identity of formal coefficients, not a rearrangement of a convergent infinite scalar sum.

Let \(\mathscr W_X^{\mathrm{spec}}\) be the simultaneous conformal Ward differential operator on all spectators, including their tensor and scaling terms. The Ward identity for the finite descendant insertion \(c_{k,n}\) gives

\[
\begin{aligned}
\mathscr W_X^{\mathrm{spec}}g_{k,n}
&=-\ell(Q_Xc_{k,n})\\
&=-\sum_{q=-1}^{1}
\mathscr D^{\mathrm{src}}_{X,q}g_{k,n+q}.
\end{aligned}
\tag{20}
\]

Consequently one, or any fixed finite number, of simultaneous spectator Ward operations preserves absolute convergence. Each operation produces only a finite sum of source differential operators on finitely shifted levels. It never resolves the original finite \((k,n)\) contraction into individual output components. The source theorem controls every resulting term.

As a check, for a translation the identity reduces to

\[
\sum_j\partial_{y_j^\mu}g_{k,n}
=-(\partial_{x_1^\mu}+\partial_{x_2^\mu})g_{k,n+1}.
\tag{21}
\]

The shift in (21) matters: incorrectly applying the total translation Ward identity to each same-level scalar group would miss it.

## Descendant spectator at five points

**Corollary.** If there are at most three distinct spectator positions, the single-pair OPE remains absolutely convergent, with the source's original \((k,n)\) grouping, after arbitrary finite derivatives in all source and spectator coordinates. It equals the corresponding differentiated correlator throughout the original OPE domain. Thus the complete assertion holds for correlators with at most five insertion positions, with arbitrary finite descendant orders and spins.

To prove this, use the transitivity of the Euclidean conformal group on ordered distinct triples in the conformal sphere. Its infinitesimal vector fields span the tangent space of the configuration of one, two, or three spectator positions. Locally in their positions, a smooth right inverse of this finite-dimensional tangent map expresses each spectator coordinate derivative as a finite linear combination of simultaneous Ward operators, plus zero-order matrices accounting for the spectators' spin and scaling terms:

\[
\partial_{y_j^\mu}
=\sum_A a_{j\mu}^{A}(y)\mathscr W_{X_A}^{\mathrm{spec}}
+B_{j\mu}(y).
\tag{22}
\]

All components of the fixed finite spectator tensor tuple are included in this identity. The vector fields span because three distinct points can be sent to \(0,e,\infty\); equivalently, their conformal orbit has dimension \(3d\). A finite-point neighborhood or the corresponding regular chart at infinity suffices.

Applying (22) repeatedly and using (20) expresses every fixed spectator derivative of \(g_{k,n}\) as a finite sum of source differential operators applied to \(g_{k,n+j}\), for finitely many integer shifts \(j\), with coefficients depending smoothly on the fixed spectator positions. Finite component mixing causes no problem, since the source theorem applies to each of the finitely many components. This proves absolute convergence at every fixed spectator geometry, with locally uniform source-coordinate tails.

The equality with the differentiated correlator does not require an additional assertion of uniform convergence in spectator coordinates. Sum the finite source-operator formula using (2), and apply the identical Ward identities and (22) to the actual analytic correlator. Both sides therefore have the same derivative. Source derivatives can be included as well, since they commute with spectator operations before the latter are replaced by their finite source-operator expression.

For four or more generic spectator positions, the conformal group has cross-ratio directions and the spanning statement fails. Equation (20) remains useful but no longer controls all spectator derivatives. The corollary is therefore a low-insertion result, not an unrestricted descendant-OPE theorem.

## Consequence and remaining boundary

The source-descendant qualification in [the spectral-residue analysis](spectral-residue.md) can now be removed whenever it asks to fuse a pair whose source insertion contains finitely many descendants, while the remaining spectators are ordinary primaries. In particular, each fixed reduced two-insertion word with a descendant constituent has its own absolutely convergent single-pair expansion throughout its geometric OPE domain. The five-point corollary also covers arbitrary descendant spectators in the individual reduced two-word/three-word pairing. This supplies the individual row identity; it does not interchange that row's infinite sum with a second source sum.

Arbitrary descendant spectators in an unrestricted insertion count remain a different matter. Differentiating a spectator acts on the lower correlator multiplying every output block; its dependence is not a polynomial of degree controlled by the output energy. Beyond the simultaneous conformal directions, the argument above supplies no such estimate. The [separated-spectrum route](separated-spectrum-cft.md), with its additional spectral hypothesis and continuation argument, addresses that separate parameter problem after grouping terms with the same exact energy.

The subsequent [spectator-regularity construction](spectator-regularity.md) makes this boundary explicit: a local single-channel conformal-block sum can retain the exact source coefficients and analytic total while its original spectator-differentiated groups diverge. It is not a complete hierarchy. The [current-flux theorem](current-charge.md), by contrast, uses only compact-source convergence and a finite-field identity, so its all-point charge Ward identities do not require that missing general spectator theorem.

The result also leaves untouched the unproved identification of a longer-word correlator with a Hilbert pairing of its one-field coefficient sequence, and the Mellin endpoint/source-sum interchange. Those issues require control across an infinite family of source rows or a simultaneous cluster limit, rather than the finite-order differentiation of one single-pair OPE established here.
