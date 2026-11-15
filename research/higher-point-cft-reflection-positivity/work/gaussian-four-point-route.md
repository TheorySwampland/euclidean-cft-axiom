# Pair regularity from an exact Gaussian four-point function

Status: a field-specific consequence of the exact weak axioms, obtained on 2026-11-15; not independently reviewed. If a real scalar has the generalized-free four-point function, its identity-subtracted pair product is jointly real analytic through coincidence with arbitrary fixed spectators. The proof uses the positive two-word kernel and the literal single-pair OPE. It does not establish a generalized-free operator realization, Gaussian higher-point correlators, or the unrestricted positivity proposition.

## Assumption and statement

Let \(\psi\) be a real scalar primary of dimension \(\delta>\nu=(d-2)/2\), normalized by

\[
C(x,y)=\langle\psi(x)\psi(y)\rangle=|x-y|^{-2\delta}.
\tag{1}
\]

Assume its actual four-point function is exactly

\[
G_4(x_1,x_2,x_3,x_4)
=C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}.
\tag{2}
\]

The rest of the field space and all mixed three-point data remain unrestricted. In particular, (2) is not an assumption that \(\psi\) is already a Wick field in a common Fock realization. The shortened case \(\delta=\nu\) has the stronger conclusions in [the free-scalar note](free-scalar-transfer.md).

For a finite spectator word \(Y\), whose positions are separated from a fusion center \(y\), define initially for real \(z\ne0\)

\[
R(z;y,Y)
=\langle\psi(y+z)\psi(y)Y\rangle
-|z|^{-2\delta}\langle Y\rangle.
\tag{3}
\]

**Pair regularity.** The function (3) extends jointly real analytically to a neighborhood of every configuration \((z=0;y,Y)\) with separated spectators. The conclusion allows arbitrary spectator fields, their finite descendants, and finite tensor components. For fixed real spectator parameters, its holomorphic source radius has a lower bound depending only on a common geometric OPE margin and \(d\), not on the spectator labels or correlator values. The neighborhood in complex spectator parameters need not be uniform in those labels.

## Positive pair module

The source's two-word positivity identifies every pair \(\psi(x_1)\psi(x_2)\) in a radial ball with its canonical vector in the positive one-field Hilbert space \(\mathcal H\). Equation (2) identifies the complete Gram kernel of these vectors with that of the ordinary positive generalized-free scalar of dimension \(\delta\). Thus the closed pair-generated subspace is isometric to the corresponding Gaussian pair space. This is an assertion about vectors containing two insertions only.

The isometry intertwines radial dilations. Indeed, the same covariance identity

\[
u(rx_1,rx_2)=r^{-2\delta}r^D u(x_1,x_2)
\tag{4}
\]

holds on both sides for sufficiently small positive \(r\). Equality on the generating pair vectors extends to the bounded contraction semigroups on their closures. Their spectral projections consequently intertwine as well. The finite-level conformal Ward identities similarly identify the active conformal modules, but the spectral conclusion already suffices below.

In the Gaussian comparison, let \(v\) denote the one-particle primary state. With the conventional normalized symmetric tensor product, the identity-subtracted pair state at \((z,0)\) is

\[
u_F(z,0)-|z|^{-2\delta}\Omega
=\sqrt2\,\operatorname{Sym}\bigl(e^{z\cdot P}v\otimes v\bigr).
\tag{5}
\]

At total two-particle energy \(2\delta+N\), the right side is a homogeneous polynomial of degree \(N\) in \(z\). There is no other nonidentity energy. The identity coefficient is the same on both sides; its norm exhausts the zero-energy contribution in (2), so there is no extra zero-energy direction coupled to this pair. These facts persist even if the full theory has other dimension-zero fields.

Transporting the finite-energy projections of (5) through the isometry proves two facts about the actual OPE:

* Every nonzero nonidentity coefficient has energy \(2\delta+N\), with \(N\in\mathbb N_0\).
* Its vector-valued coefficient at that energy is a homogeneous polynomial of degree \(N\).

In particular, projection onto any original primary-family descendant level gives a polynomial coefficient as well. No infinite rotation of the primary basis or regrouping by an arbitrary multiplicity direction is required. All projections at a fixed energy are finite dimensional by local finiteness.

Equivalently, the active primary modules are the usual symmetric two-particle modules: even spin \(\ell\) and dimension \(2\delta+2n+\ell\), \(n\geq0\). The full theory may have additional multiplicity, but the pair selects only its active coefficient direction. This explicit decomposition is not needed for the polynomial argument.

## Literal OPE and complex source radius

Choose a real cube \(Q=[-L,L]^d\) such that every \(z\in Q\) lies within the source OPE margin, uniformly for spectator parameters in a small real neighborhood. Applying the literal single-pair OPE to (3) and making only finite exact-energy aggregates gives

\[
R(z;y,Y)=\sum_{N=0}^{\infty}P_N(z;y,Y),
\qquad
P_N(tz;y,Y)=t^N P_N(z;y,Y).
\tag{6}
\]

Each \(P_N\) contracts a finite polynomial local-field coefficient with the fixed spectators. For every real \(z\in Q\setminus\{0\}\),

\[
\sum_N|P_N(z;y,Y)|<\infty
\tag{7}
\]

follows from the original absolute sum over primary and descendant level. At \(z=0\), all positive-degree terms vanish and the degree-zero term is finite, so (7) holds there too.

The homogeneous-polynomial complexification lemma in [the family-transfer note](family-transfer.md) now applies. It gives a number \(\kappa_d>0\) such that (6) converges normally on a complex polydisk of radius \(\kappa_d L\). Its proof uses a positive-measure bounded subset of the real cube, the multivariate Remez inequality, and homogeneity. The bound on the holomorphic function may depend on \(Y\); its source domain does not. This distinction is essential: no Hilbert-norm bound on arbitrary spectator words has been established.

## Joint collision analyticity

Write \(\eta\) for the real parameters consisting of \(y\) and all spectator positions. The preceding step gives a common complex source polydisk \(D_z\) for each \(\eta\) in a real box about \(\eta_0\).

Choose a small real source box \(A_z\subset D_z\) away from \(z=0\). The original separated correlator is jointly real analytic there. After shrinking the box, it therefore has a common holomorphic extension in \(\eta\) to a complex polydisk \(D_\eta\). The subtraction in (3) is also analytic there, with the branch agreeing with \(|z|^{-2\delta}\) on real nonzero \(z\). Let \(A_\eta\) be a smaller real box inside \(D_\eta\).

There is consequently a separately holomorphic function on the cross

\[
(D_z\times A_\eta)\cup(A_z\times D_\eta).
\tag{8}
\]

The same cross theorem used in [the separated-spectrum proof](separated-spectrum-cft.md) extends it to the domain

\[
h^*_{A_z,D_z}(z)+h^*_{A_\eta,D_\eta}(\eta)<1.
\tag{9}
\]

The first relative extremal function is strictly less than one at every interior point of the connected polydisk \(D_z\): it vanishes on the regular real box and cannot attain its upper bound at an interior point unless constant. The second vanishes at \(\eta_0\). Upper semicontinuity therefore puts a product neighborhood of \((0,\eta_0)\) inside (9). This proves the claimed joint extension.

Finite spectator derivatives can now be taken in that neighborhood. This establishes the descendant version of (3) without assuming a general differentiated OPE for four or more spectators. Derivatives of the two source fields are treated by differentiating the same local identity, with the corresponding derivatives of the identity contraction.

The Taylor coefficient fields

\[
B_\alpha(y)
=\left.\partial_z^\alpha
\bigl[\psi(y+z)\psi(y)-|z|^{-2\delta}\mathbf1\bigr]
\right|_{z=0}
\tag{10}
\]

are thus well-defined finite local-field combinations inside every correlator. They have energy \(2\delta+|\alpha|\). Their two-point forms and their couplings to a \(\psi\psi\) pair are fixed by (2). Their general higher mixed couplings are not fixed by this argument.

## Positivity already available

The accessible self-pair energies lie in

\[
\{0\}\cup\{2\delta+N:N\geq0\},
\tag{11}
\]

which is separated. Hence [pair-cover positivity](pair-cover-positivity.md) already proves one positive mixed family containing all arbitrary one- and two-field words, all triples \(A\psi\psi\), and all four-\(\psi\) words, including descendants and compact smearing.

This gives the pure-\(\psi\) six- and eight-point reflection tests without determining those correlators to be Gaussian. It does not imply that \(\psi\times A\) has separated spectrum for every other primary \(A\). After two self-pair reductions of a five-\(\psi\) word, the remaining labels can be \(A B\psi\), whose channels are unrestricted.

The subsequent [radial estimate](gaussian-radial-bound.md) and [bounded-insertion theorem](bounded-insertion-positivity.md) bypass this limitation: words with any number of \(\psi\) insertions and at most two arbitrary other insertions now have mixed reflection positivity at every length. This stronger conclusion uses the operator bound, not separation of all mixed \(\psi\times A\) spectra.

## Why pair regularity is insufficient by itself

There is a simple kinematic obstruction to a Liouville argument based only on pair removability and covariance. For \(2m\geq6\), set

\[
S_{2m}(x_1,\ldots,x_{2m})
=\sum_{M\text{ a perfect matching}}
\prod_{(i,j)\in M}|x_i-x_j|^2,
\qquad
F_{2m}=S_{2m}^{-\delta}.
\tag{12}
\]

Every term is nonnegative at real points. At a separated configuration, \(S_{2m}>0\). At a single pair collision, with all other points distinct from that pair and each other, a matching avoiding the collapsed pair still has strictly positive product. Thus \(F_{2m}\) is real analytic through every such pair collision and is not zero.

If a conformal transformation satisfies

\[
|x_i'-x_j'|^2=\Omega_i\Omega_j|x_i-x_j|^2,
\]

each matching in (12) acquires the same factor \(\prod_i\Omega_i\). Therefore \(F_{2m}\) has scalar conformal weight \(\delta\) at every insertion and is permutation symmetric. It may have singularities at larger simultaneous clusters and on complex hypersurfaces.

Equation (12) is only a covariant regular kernel. It is not supplied with positive conformal blocks, common mixed three-point constants, or an all-point OPE hierarchy. It cannot simply be appended to fixed CFT data, by [hierarchy uniqueness](counterexample-route.md). Its purpose is to show the precise limitation of the proposed analytic argument: covariance and regularity at each single real pair collision do not force a higher-point remainder to vanish.

For \(\delta=\nu\), the additional harmonic equation removes this freedom and the earlier Liouville argument applies. The long scalar module \(\delta>\nu\) has no corresponding local harmonic equation.

## Remaining operator route

Locally, (3) has a useful consequence for analytic continuation: within the complex neighborhood just constructed, its only pair singularity or monodromy is the identity contraction. The regular remainder has a single-valued holomorphic continuation through the complexified coincidence region. This is a local scalar statement with any fixed spectators.

A possible next step is to turn that local identity into a global c-number commutator on a suitable domain in the original one-field Hilbert space. If an appropriate generalized-free mode realization and its domain compatibility were established, the Gaussian energy estimates in [the tensor-bound note](gaussian-tensor-bound.md) would become relevant. They cannot be applied merely because (2) holds.

The later [cylinder-boundary construction](cylinder-boundary.md) supplies tempered radial-cylinder weak products with arbitrary finite-energy primary/descendant probes at zero and infinity. It turns the local regularity here into a c-number commutator as a quadratic-form distribution on one probe-independent neighborhood of the pair diagonal. The [conformal orbit-domain theorem](conformal-orbit-domain.md) supplies globally covariant individual field closures and graph approximation of transformed finite-energy inputs. The [Minkowski-chart analysis](minkowski-frequency-bound.md) identifies the transported region with every pair in one ordinary Minkowski spacetime, and proves an operator bound for frequency-gapped smearings using positive translation energy. The subsequent [smeared-field theorem](gaussian-smeared-bound.md) removes that gap for \(\delta>1/2\), identifies the original field, and gives a field-invariant smooth-translation-energy domain on which the commutator is an operator identity. The later radial and bounded-insertion theorems supply the restricted higher-word identification described above, and [the rigidity theorem](gaussian-rigidity.md) then identifies the scalar-only hierarchy with its Wick functions. In particular, the locked KQR source proves its global Lorentzian continuation theorem for scalar four-point functions and explicitly postpones the spinning extension; see [the source](../input/arxiv-2104.02090v2/source/paper2.tex), lines 461–468. No arbitrary-spin global reconstruction theorem has been imported here.

Likewise, existing Wightman generalized-free criteria cannot be imported with their positivity premise omitted. For example, Criterion 1 in [Gottschalk's primary paper](https://imacm.uni-wuppertal.de/fileadmin/imacm/preprints/2015/imacm_15_23.pdf) explicitly assumes all Wightman axioms including positivity and invokes Reeh–Schlieder in deriving the commutator. The present question concerns precisely a weaker Euclidean input.

The established results now include collision analyticity, a global Minkowski commutator on an invariant domain, a linear smeared-field translation-energy bound, and the subsequent polynomial radial point bound. Bounded annular insertion proves all-length positivity for words with at most two other insertions. The subsequent [rigidity theorem](gaussian-rigidity.md) also proves that all scalar-only functions are Gaussian; full mixed-word positivity for arbitrary field patterns remains open.

The subsequent [finite-prefix extension](wick-prefix-closure.md) applies the same argument to \(W_{j-1}\times\psi\). Gaussian elementary correlators through order \(2m\) force the local Wick powers through degree \(m\), with their point-splitting identities valid against arbitrary spectators. This removes the old composite-closure assumption in the signed contact-model exclusion. The later rigidity theorem makes the prefix Gaussian at every order, so this construction forces all algebraic local Wick composites.
