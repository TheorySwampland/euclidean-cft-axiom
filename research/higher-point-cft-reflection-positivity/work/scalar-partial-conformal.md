# Dimension-two scalar under partial conformal action

Status: a new local-field consequence of the four-dimensional positive current algebra, obtained on 2026-11-15; not independently reviewed. A dimension-two scalar has partial energies only zero, one, or two under any normalized idempotent current. The middle eigenspace obeys two independent harmonic null relations and generates an explicit conserved-current tower. For the unit of the active spin-two Jordan algebra, that tower excludes the middle eigenspace. Every dimension-two scalar consequently splits into an active part and a part annihilated by every spin-two charge. The two parts are orthogonal ideals of the finite scalar cubic algebra. No global tensor-product field algebra or unrestricted reflection positivity is inferred.

The inputs are the [finite scalar charge action](bilinear-charge-action.md), the [positive partial conformal action](partial-conformal-energy.md), the [spin-two Jordan structure](spin-two-jordan-structure.md), and its [Peirce-zero and Peirce-one energy consequences](spin-two-jordan-energy.md). All operators initially act on finite local states in the original positive one-field Hilbert space. Every null identity below is therefore an equality of original local fields inside all prescribed separated correlators.

## Three possible partial energies

Let \(e^2=e\) be a conserved spin-two idempotent. Its normalized conformal charge action \(Q_e\) commutes with the positive complement

\[
Q_f=G-Q_e,\qquad D_e\geq0,\quad D_f\geq0,\quad D_e+D_f=D.
\tag{1}
\]

The notation \(f\) labels this complementary action; a local current representing it is not assumed. Write \(\mathcal S_2\) for the finite real dimension-two scalar-primary space and \(S_e=D_e|_{\mathcal S_2}\). The scalar charge theorem gives

\[
K_{e,\mu}A=M_{e,\mu\nu}A=0,
\qquad S_eA\in\mathcal S_2.
\tag{2}
\]

Since the geometric lowering and rotation generators annihilate \(A\), the same is true for the complementary generators. Thus an eigenfield \(S_eA=\lambda A\) is a scalar lowest-weight vector for both copies, with intrinsic dimensions \(\lambda\) and \(2-\lambda\).

The allowed values follow from finite descendant norms, without a classification theorem for the whole Hilbert space. For a normalized scalar lowest-weight vector of a conformal copy in four dimensions,

\[
\|P_\mu A\|^2=2\lambda\|A\|^2,
\qquad
\|P^2A\|^2=32\lambda(\lambda-1)\|A\|^2.
\tag{3}
\]

These are finite consequences of the conformal commutators and radial adjoints. Positivity makes \(\lambda=0\) or \(\lambda\geq1\). Apply the same statement to \(2-\lambda\), together with (1), to obtain

\[
\boxed{\quad \operatorname{spec}S_e\subset\{0,1,2\},\qquad
S_e(S_e-1)(S_e-2)=0.\quad}
\tag{4}
\]

The three orthogonal finite local-field projectors are

\[
\Pi_0=\tfrac12(S_e-1)(S_e-2),\qquad
\Pi_1=S_e(2-S_e),\qquad
\Pi_2=\tfrac12S_e(S_e-1).
\tag{5}
\]

They are polynomial expressions in a finite charge action, not projectors onto conjectural tensor-product fields.

## Endpoint and middle null relation

At \(\lambda=0\), the first norm in (3) gives \(P_{e,\mu}A=0\). Together with (2) and \(D_eA=0\), every generator of \(Q_e\) annihilates \(A\). At \(\lambda=2\), every generator of \(Q_f\) annihilates \(A\). In particular,

\[
\begin{array}{c|cc}
&\lambda=0&\lambda=2\\ \hline
P_{e,\mu}A&0&P_\mu A\\
P_{f,\mu}A&P_\mu A&0
\end{array}
\tag{6}
\]

These annihilation statements persist on the corresponding geometric descendant modules. Indeed, geometric translations are the sum of the two commuting partial translations, and the annihilating copy commutes with the other one.

At \(\lambda=1\), the second norm in (3) gives two distinct local null equations:

\[
\boxed{\qquad P_e^2A=0,\qquad P_f^2A=0.\qquad}
\tag{7}
\]

They do not make \(A\) a geometrically harmonic scalar. Instead

\[
P^2A=2P_e\cdot P_f A,
\qquad
\|P^2A\|^2=64\|A\|^2.
\tag{8}
\]

The ordinary dimension-two scalar module is long, as it should be.

The conserved-vector remainder of the scalar charge theorem is

\[
R_{e,\mu}(A)=P_{e,\mu}A-\tfrac12P_\mu S_eA.
\tag{9}
\]

It vanishes on both endpoint eigenspaces. On the middle eigenspace it is

\[
R_{e,\mu}(A)=\tfrac12(P_{e,\mu}-P_{f,\mu})A.
\tag{10}
\]

The two terms have different joint partial energies and are orthogonal. Polarization gives the exact finite identity, for arbitrary scalar fields \(A,B\),

\[
\boxed{
\langle R_{e,\mu}(A),R_{e,\nu}(B)\rangle
=\delta_{\mu\nu}\langle A,S_e(2-S_e)B\rangle
=\delta_{\mu\nu}\langle A,\Pi_1B\rangle.
}
\tag{11}
\]

Thus a fixed component of \(R_e\) is an isometry from the middle scalar eigenspace into the conserved-vector space. In particular,

\[
R_e(A)=0\quad\Longleftrightarrow\quad\Pi_1A=0.
\tag{12}
\]

Useful finite lowering and divergence identities on a middle field are

\[
K_{e,\nu}R_{e,\mu}(A)=\delta_{\mu\nu}A,
\qquad
K_{f,\nu}R_{e,\mu}(A)=-\delta_{\mu\nu}A,
\]

\[
P\cdot R_e(A)=0,\qquad
P_e\cdot R_e(A)=-\tfrac14P^2A,\qquad
P_f\cdot R_e(A)=\tfrac14P^2A.
\tag{13}
\]

Their sums reproduce geometric primarity and conservation. They identify the local null content of the middle sector without postulating elementary free fields.

## Cyclic module and current tower

On the span generated from a middle field by the two partial translation sets, adjoints and the commuting conformal relations factor every Gram matrix. Commuting each lowering generator to the right evaluates the two independent scalar lowest weights, both one. For orthonormal middle scalar vectors, the resulting form is the product of the two shortened dimension-one scalar forms times their multiplicity inner product.

Consequently the closed cyclic subspace generated by \(\Pi_1\mathcal S_2\) is isometric, as a representation of these two conformal copies, to

\[
\mathcal H_{\mathrm{free},1}\otimes
\mathcal H_{\mathrm{free},1}\otimes\Pi_1\mathcal S_2.
\tag{14}
\]

This concerns one explicitly generated positive subrepresentation. It neither factors the entire Hilbert space nor asserts that either dimension-one factor is an original local field. For example, the simultaneous sign-invariant subtheory of two ordinary free scalars contains \(A=\phi\chi\) and both partial stress tensors while omitting the individual fields \(\phi,\chi\).

The representation statement has a direct finite local consequence. For a complex null polarization \(z\), define

\[
\boxed{
\mathcal J_s(A;z)=
\sum_{k=0}^s(-1)^k\binom sk^2
(z\cdot P_e)^k(z\cdot P_f)^{s-k}A,
\qquad s\geq0.
}
\tag{15}
\]

This is a geometric primary of spin \(s\) and dimension \(s+2\). Indeed, on a partial dimension-one scalar module,
\(K_\mu(z\cdot P)^k=2k^2z_\mu(z\cdot P)^{k-1}\) on the lowest vector, with trace terms killed by \(z^2=0\). The coefficient recurrence needed for the sum to be annihilated by \(K_e+K_f\) is

\[
c_{k+1}(k+1)^2+c_k(s-k)^2=0,
\]

which is exactly solved by the coefficients in (15).

The different \(k\)-terms have distinct \(D_e\)-eigenvalues \(1+k\). Their norms therefore add without cross terms. The shortened scalar norm formula and Vandermonde's identity give

\[
\begin{aligned}
\|\mathcal J_s(A;z)\|^2
&=2^s(s!)^2\sum_{k=0}^s\binom sk^2
(\bar z\cdot z)^s\|A\|^2\\
&=\boxed{\ 2^s(2s)!(\bar z\cdot z)^s\|A\|^2\ }.
\end{aligned}
\tag{16}
\]

Every nonzero middle scalar thus produces a nonzero current at every integer spin \(s\geq1\). These primaries saturate the geometric spin unitarity bound, so their divergence descendants are null and decouple inside all correlators. In particular,

\[
\mathcal J_1(A;z)=-2z\cdot R_e(A),
\]

\[
\mathcal J_2(A;z)
=(z\cdot P_f)^2A-4(z\cdot P_e)(z\cdot P_f)A+(z\cdot P_e)^2A.
\tag{17}
\]

The construction uses finitely many actual charge actions for each spin. It does not require a bilocal sum over these currents or a domain for products of arbitrary local fields.

## Active unit eliminates its middle sector

Let \(\mathcal I\) be the zero-charge annihilator of the finite spin-two Jordan algebra, and let \(u\) be the unit of its active ideal \(\mathcal J_{\rm act}=\mathcal I^\perp\). If that ideal is zero, take \(D_u=0\) and the conclusions below are immediate.

The [Peirce-zero and Peirce-one theorem](spin-two-jordan-energy.md#vanishing-of-a-full-current-variation) gives exact full-state identities on the entire conserved-spin-two primary space:

\[
D_uT=0\quad(T\in\mathcal I),\qquad
D_uT=4T\quad(T\in\mathcal J_{\rm act}).
\tag{18}
\]

Thus this primary space is invariant under \(D_u\), with spectrum only zero and four. This is stronger than a statement about its primary projection.

Suppose a nonzero dimension-two scalar \(A\) had \(D_uA=A\). Apply (17) with \(e=u\) and \(Q_f=G-Q_u\). The resulting \(\mathcal J_2(A)\) is a conserved spin-two primary, while its three mutually orthogonal partial-energy components have energies one, two, and three. For \(\bar z\cdot z>0\), their squared norms are respectively

\[
16(\bar z\cdot z)^2\|A\|^2,\qquad
64(\bar z\cdot z)^2\|A\|^2,\qquad
16(\bar z\cdot z)^2\|A\|^2.
\tag{19}
\]

They are all nonzero, so this vector has no component of partial energy zero or four. Equation (18), applied to this very primary, is a contradiction. Therefore

\[
\boxed{
S_u^2=2S_u,\qquad
\mathcal S_2=\mathcal S_{2,\rm act}\perp\mathcal S_{2,\rm inert},
\qquad
S_u|_{\rm act}=2,\quad S_u|_{\rm inert}=0,\quad
R_u|_{\mathcal S_2}=0.
}
\tag{20}
\]

The projectors are \(S_u/2\) and \(1-S_u/2\), both finite local charge combinations. This is an unconditional scalar-sector consequence of the established four-dimensional current Jordan and energy theorems; no selected bilinear self-four-point assumption is needed.

## Scalar product and Ward consequence

The label “inert” in (20) applies to every spin-two charge. To see this, choose an orthogonal idempotent frame resolving any real active current, and complete it to the active unit. The corresponding commuting partial energies are positive and sum to \(D_u\). If \(D_uA=0\), each frame energy annihilates \(A\), and (3) makes each partial translation vanish as well. The remaining partial generators vanish by (2). Spectral linearity and the zero-charge property of \(\mathcal I\) then give

\[
Q_T(X)A=0
\quad\text{for every real spin-two current }T,
\quad A\in\mathcal S_{2,\rm inert}.
\tag{21}
\]

For the finite scalar cubic product \(m\), defined by
\(\langle C,m(A,B)\rangle=C_{ABC}\), the previously established mixed identity is

\[
q_{R_u(A)}|_{\mathcal S_2}
=\omega_3[S_u,L_A],\qquad L_AB=m(A,B).
\]

Equation (20) therefore gives \([S_u,L_A]=0\) for every scalar \(A\). Its two eigenspaces are orthogonal ideals, and commutativity places a cross product in their zero intersection:

\[
\boxed{
\begin{aligned}
m(\mathcal S_{2,\rm act},\mathcal S_{2,\rm act})&\subset\mathcal S_{2,\rm act},\\
m(\mathcal S_{2,\rm inert},\mathcal S_{2,\rm inert})&\subset\mathcal S_{2,\rm inert},\\
m(\mathcal S_{2,\rm act},\mathcal S_{2,\rm inert})&=0.
\end{aligned}
}
\tag{22}
\]

Likewise, the normalized spin-two OPE projection satisfies
\(\langle t(A,B),T\rangle=\langle A,S_TB\rangle\). Equation (21) and Hermiticity imply

\[
t(A,B)=0\qquad
\text{if either }A\text{ or }B\text{ is inert}.
\tag{23}
\]

For the unit action itself, all generators of \(G-Q_u\) annihilate active scalar modules, while all generators of \(Q_u\) annihilate inert scalar modules. Translation covariance promotes these origin identities to their finite local variations at every insertion point. The all-point charge Ward theorem therefore supplies separate conformal Ward identities on any prescribed word made of fields from these scalar modules:

\[
\sum_{i\in\mathrm{act}}\mathcal D_X^{(i)}G=0,
\qquad
\sum_{i\in\mathrm{inert}}\mathcal D_X^{(i)}G=0.
\tag{24}
\]

The second follows by subtracting the first from the geometric Ward identity. Equation (24) alone is a Ward statement, and (22) is closure only for the dimension-two scalar primary coefficient. The complete local OPE can contain other dimensions and spins. The subsequent [invariant-sector factorization theorem](invariant-sector-factorization.md) uses finite charge tests on those other coefficients and single-pair induction to prove all-point factorization between the two invariant field classes within each central vacuum sector. It still leaves positivity within each class and generation of the full ambient field space open.

## Remainder norm for an arbitrary current

There is an exact extension of (11) to every real conserved spin-two current \(T\). Write \(T^2=T\circ T\) for its Jordan square. Self-charge closure, \(K_TA=0\), and the vanishing scalar rotation action give

\[
\langle P_{T,\mu}A,P_{T,\nu}B\rangle
=2\delta_{\mu\nu}\langle A,S_{T^2}B\rangle.
\]

The orthogonal scalar-derivative and conserved-vector decomposition is
\(P_{T,\mu}A=\tfrac12P_\mu S_TA+R_{T,\mu}(A)\).
Since a geometric dimension-two scalar has
\(\langle P_\mu C,P_\nu D\rangle=4\delta_{\mu\nu}\langle C,D\rangle\),
full polarization gives

\[
\boxed{\qquad
R_{T,\mu}^{\,*}R_{T,\nu}
=\delta_{\mu\nu}\bigl(2S_{T^2}-S_T^2\bigr)
\quad\text{on }\mathcal S_2.
\qquad}
\tag{25}
\]

In particular, \(2S_{T^2}-S_T^2\) is positive. This identity concerns actual finite local charge images, without an assumption that all current labels commute.

Choose an orthogonal idempotent spectral frame for \(T\), completed to the active unit, and write
\(T=T_0+\sum_i\lambda_i e_i\), where \(T_0\) has zero charge. On a scalar slot of partial energy two in one frame direction, the operator in (25) is zero. On a slot with energies one in directions \(i,j\), it is

\[
2(\lambda_i^2+\lambda_j^2)-(\lambda_i+\lambda_j)^2
=(\lambda_i-\lambda_j)^2.
\tag{26}
\]

It is also zero on the inert scalar sector. Thus, writing \(A_{ij}\) for the orthogonal two-slot scalar components described below, one has for each fixed spacetime component \(\mu\)

\[
\boxed{\qquad
\|R_{T,\mu}(A)\|^2
=\sum_{i<j}(\lambda_i-\lambda_j)^2\|A_{ij}\|^2.
\qquad}
\tag{27}
\]

The remainder vanishes precisely when every occupied two-slot component has equal spectral coefficients \(\lambda_i=\lambda_j\). Applied to a selected current \(T=t(J,J)\), this is an exact criterion for \(R_T(J)=0\); it does not establish that the selected scalar and current automatically satisfy the criterion.

## Frame refinement and scope

For an active orthogonal idempotent frame \(e_1,\ldots,e_r\) summing to \(u\), let index zero denote the geometric complement. The commuting partial dilation matrices on \(\mathcal S_2\) can be jointly diagonalized. Their nonnegative scalar lowest weights sum to two, and every nonzero weight is at least one by (3). Thus the only joint patterns are a single weight two or two weights one.

Equation (20) excludes a weight-one pair involving index zero. The resulting finite orthogonal decomposition has an inert component, active components with energy two in one frame slot, and active components with energy one in each of two distinct frame slots. In a two-slot component, (7) and the tower (15) apply to those slots. This resembles the diagonal and off-diagonal pieces of an ordinary free-bilinear matrix, but it is a theorem about original local states and partial charge modules, not a classification of their full field algebra.

In particular, the inert part is not proved Gaussian. The generalized-free dilution construction in [the scalar charge note](bilinear-charge-action.md#generalized-free-dilution) is one realization, not a classification. The new conclusion is the exact local scalar split (20)–(24), together with the explicit middle-sector null relations and current tower for an arbitrary idempotent. No unrestricted higher-point reflection positivity or tensor-factor reconstruction is obtained.
