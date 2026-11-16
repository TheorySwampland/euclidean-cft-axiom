# Factorization of complementary invariant field classes

Status: a normalized partial conformal action and its positive commuting complement imply exact all-point factorization between their invariant local-field classes, within each central vacuum sector. The proof uses finite charge Ward identities and one absolutely convergent pair OPE at each induction step. It requires no clustering axiom, simultaneous OPE convergence, or positivity of higher words. The conclusion concerns these invariant classes; it does not assert that they generate every ambient field. Recorded 2026-11-15; not independently reviewed.

The [entry](../ENTRY.md), [input guide](../input/README.md), and [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) govern the task. The inputs are the [finite charge Ward and flux theorem](current-charge.md), [radial adjoint and covariance](charge-algebra.md), [positive complementary conformal action](partial-conformal-energy.md), [all-point null decoupling](cft-specific-route.md), and the known low-point one-field realization. The theorem is conditional on the normalized partial conformal copy. In four dimensions, [the eigen-current construction](spin-two-eigen-current.md) supplies such a copy when a nonzero spin-two charge exists.

## Statement

Let \(G(X)\) be the geometric conformal action on the finite one-field domain \(\mathcal D\). Suppose a finite local charge action \(Q(X)\) satisfies geometric covariance, the radial adjoints, and normalized conformal closure. Then

\[
R(X)=G(X)-Q(X),\qquad [Q(X),R(Y)]=0,
\qquad D_Q\geq0,\quad D_R\geq0,\quad D_Q+D_R=D.
\tag{1}
\]

Both \(Q\) and \(R\) obey all-point Ward identities: those of \(R\) are the difference of the geometric and \(Q\) identities. A separate local current for \(R\) is unnecessary.

Define finite local-field classes at the radial origin by

\[
\mathcal A=\{A\in\mathcal D:R(X)A=0\text{ for every }X\},
\qquad
\mathcal B=\{B\in\mathcal D:Q(X)B=0\text{ for every }X\}.
\tag{2}
\]

If the dimension-zero space is \(\mathbb C\mathbf1\), then for every finite separated tuple of fields from these classes,

\[
\boxed{
\left\langle\prod_{i=1}^{m}A_i(x_i)\prod_{j=1}^{n}B_j(y_j)\right\rangle
=\left\langle\prod_{i=1}^{m}A_i(x_i)\right\rangle
\left\langle\prod_{j=1}^{n}B_j(y_j)\right\rangle.
}
\tag{3}
\]

Finite descendants and finite linear combinations are included, as are empty tuples. With several dimension-zero sectors, (3) holds for the normalized expectation in each central sector, as explained below.

## Kernel and local action

On \(\mathcal D\), the all-generator kernels in (2) equal the zero-dilation kernels:

\[
\mathcal A=\ker D_R,\qquad \mathcal B=\ker D_Q.
\tag{4}
\]

Indeed, if \(D_Ru=0\), then \([D_R,K_{R,\mu}]=-K_{R,\mu}\) and positivity of \(D_R\) force \(K_{R,\mu}u=0\). Radial adjointness and \([K_{R,\mu},P_{R,\mu}]=2D_R\) give

\[
\|P_{R,\mu}u\|^2
=\|K_{R,\mu}u\|^2+2\langle u,D_Ru\rangle=0.
\tag{5}
\]

The mixed \([K_R,P_R]\) commutators then give \(M_Ru=0\). The argument for \(Q\) is identical. All maps are applied only to finite local states.

Geometric covariance shows that both classes are stable under geometric conformal generators and hence under finite derivatives. Translation covariance also transports (2) to every insertion point. Consequently, on local insertions,

\[
R(X)A(x)=0,\quad Q(X)A(x)=G(X)A(x),
\qquad
Q(X)B(y)=0,\quad R(X)B(y)=G(X)B(y).
\tag{6}
\]

The classes decompose into geometric primary modules, allowing finite changes within primary multiplicity spaces. In particular, each homogeneous field in \(\mathcal A\) is a finite combination of descendants of primary fields in \(\mathcal A\), and similarly for \(\mathcal B\). One way to see this is that the kernels are geometric-invariant subspaces with invariant orthogonal complements, using the geometric radial adjoints. The original orthogonal primary-module decomposition therefore restricts to them. Local finiteness makes every fixed-energy decomposition finite. No change of basis in an infinite OPE is made here.

## Exact-energy OPE closure

Take two primary fields \(A_1,A_2\in\mathcal A\), and fuse them about a fixed center \(z\). Keep the source's original primary-and-level groups. Before contraction with spectators, combine the finitely many outputs at each exact energy \(E\) into one finite local field

\[
C_E(x_1,x_2;z)
=\sum_{\Delta_k+r=E}C_{k,r}(x_1,x_2;z).
\tag{7}
\]

Then

\[
\boxed{\qquad C_E\in\mathcal A\quad\text{for every }E.\qquad}
\tag{8}
\]

Translate the fusion center to zero. For any finite one-field state \(u\) of energy \(E\), its radial dual insertion at infinity tests exactly the energy-\(E\) coefficient:

\[
\langle u,C_E\rangle
=\langle u(\infty)A_1(x_1)A_2(x_2)\rangle.
\tag{9}
\]

This is the known low-point OPE identification; no higher-word Hilbert vector is used. The \(R(D)\) Ward identity, its radial selfadjointness, and (6) imply

\[
\langle D_Ru,C_E\rangle=0.
\tag{10}
\]

Since \(D_R\) preserves the finite energy-\(E\) space and is Hermitian there, (10) gives \(D_RC_E=0\). Equation (4) proves (8). The same argument proves exact-energy closure for a pair of \(\mathcal B\) fields.

This argument does not apply an unbounded charge to a completed pair vector. It tests one finite coefficient against one finite energy space. Nor does it assert that every original \((k,r)\) group lies separately in \(\mathcal A\): cancellation or mixing inside a common exact energy is allowed.

For every fixed ordinary spectator tuple \(W\), the original OPE supplies

\[
\langle A_1A_2W\rangle
=\sum_{k,r}\langle C_{k,r}W\rangle
=\sum_E\langle C_EW\rangle.
\tag{11}
\]

The second equality is legitimate because the first scalar series is absolutely convergent and each exact-energy aggregate is finite. Moreover,

\[
\sum_E|\langle C_EW\rangle|
\leq\sum_{k,r}|\langle C_{k,r}W\rangle|<\infty.
\tag{12}
\]

Thus the proof preserves the source's convergence condition rather than replacing it with absolute convergence after an arbitrary new primary basis.

## One-field base

Let \(A\in\mathcal A\) have positive homogeneous dimension \(h\), and let the \(B\)-tuple be arbitrary. The \(Q(P_\mu)\) Ward identity and (6) give

\[
\partial_{x^\mu}\langle A(x)\prod_jB_j(y_j)\rangle=0.
\tag{13}
\]

The \(Q(D)\) Ward identity gives

\[
(x\cdot\partial_x+h)\langle A(x)\prod_jB_j(y_j)\rangle=0.
\tag{14}
\]

Hence the correlator vanishes. The ordinary one-point function of \(A\) also vanishes. For dimension zero, the unique-vacuum assumption makes \(A\) a multiple of \(\mathbf1\), so (3) holds directly. This proves (3) for one \(\mathcal A\) insertion and arbitrary \(\mathcal B\) insertions. The zero-insertion case is tautological. No separation limit or clustering statement enters the argument.

## Induction with one pair expansion

Assume factorization for fewer than \(m\) fields from \(\mathcal A\), with any finite number from \(\mathcal B\). First establish the claim for primary fields. Descendants at those smaller insertion counts then follow by differentiating the already established analytic factorization identity.

For \(m\geq2\), choose a nonempty open region where two primary \(\mathcal A\) insertions admit a common OPE ball excluding every other insertion. Apply (11) only to this pair. Each \(C_E\) is in \(\mathcal A\) and is a finite descendant combination of \(\mathcal A\)-primary fields. Thus the induction hypothesis, including its differentiated version, gives the finite identity

\[
\left\langle C_E\prod_{i=3}^{m}A_i\prod_{j=1}^{n}B_j\right\rangle
=\left\langle C_E\prod_{i=3}^{m}A_i\right\rangle
\left\langle\prod_{j=1}^{n}B_j\right\rangle.
\tag{15}
\]

Sum this identity over \(E\). The mixed sum converges absolutely by (12). The pure-\(\mathcal A\) sum is the separately valid original pair OPE with the \(B\) spectators omitted; it converges in the same chosen ball. The \(B\) correlator is one fixed finite number. Therefore

\[
\begin{aligned}
\left\langle\prod_{i=1}^{m}A_i\prod_{j=1}^{n}B_j\right\rangle
&=\left\langle\prod_{j=1}^{n}B_j\right\rangle
\sum_E\left\langle C_E\prod_{i=3}^{m}A_i\right\rangle\\
&=\left\langle\prod_{i=1}^{m}A_i\right\rangle
\left\langle\prod_{j=1}^{n}B_j\right\rangle.
\end{aligned}
\tag{16}
\]

There is one infinite sum at this induction step, not a substituted nested series. The lower-point result is already an exact identity before that sum is taken.

Both sides of (16) are real analytic on the full collision-free configuration domain. That domain is connected for labelled Euclidean points in \(d\geq3\). Analytic continuation extends the equality from the fusion region to every separated configuration. Differentiating the resulting identity includes arbitrary finite descendants at the current insertion count, completing the induction. In particular, no theorem about differentiating an unrestricted infinite OPE in all spectator coordinates is needed.

## Central vacuum sector

The [finite dimension-zero algebra](cft-specific-route.md) supplies orthogonal central idempotents \(p_\alpha\), with

\[
\mathbf1=\sum_\alpha p_\alpha,
\qquad \omega_\alpha=\langle p_\alpha\rangle>0.
\tag{17}
\]

Since \(0\leq D_Q,D_R\leq D\), every dimension-zero field lies in both kernels. The finite Ward derivation therefore commutes with the already established finite projector action \(A\mapsto p_\alpha A\); each central sector is preserved by \(Q\) and \(R\).

Restrict to fields supported in one sector \(p\), and use

\[
\langle W\rangle_p=\frac{\langle pW\rangle}{\omega_p}.
\tag{18}
\]

The sector identity is \(p\), and its dimension-zero space is \(\mathbb Cp\). The preceding proof applies verbatim with this expectation. To check its OPE use directly, insert the position-independent \(p\) as an ordinary spectator outside the chosen fusion ball and divide the original absolutely convergent expansion by \(\omega_p\). The finite coefficient \(C_E\) of two supported sources is supported in the same sector by the finite projector identity. No infinite basis change and no assertion that a separately rewritten sector hierarchy satisfies the literal grouping axiom is required.

Thus, for supported fields,

\[
\boxed{
\langle A_1\cdots A_mB_1\cdots B_n\rangle_p
=\langle A_1\cdots A_m\rangle_p
\langle B_1\cdots B_n\rangle_p.
}
\tag{19}
\]

Without conditioning on the sector, the full expectation is the positively weighted sum of these products. It need not itself be one product: central-sector fluctuations can correlate the two classes. This is the only vacuum qualification in the proof.

## Forced tensor-product field subspace

There is also a local product consequence. Work in one normalized central sector. The positive pair-state kernel for one field from each invariant class factorizes by (3):

\[
\langle A(x')B(y'),A(x)B(y)\rangle
=\langle A(x'),A(x)\rangle\,
\langle B(y'),B(y)\rangle,
\tag{20}
\]

where reflected bra coordinates and their conformal factors are understood. The two factors are analytic when the two source points approach each other inside a fixed radial ball: neither source collides with a reflected point. Thus the known positive pair-vector map has a strongly analytic extension through the mixed source collision. Its finite Taylor coefficients have exact energies \(\Delta_A+\Delta_B+N\), with nonnegative integer \(N\), and homogeneous polynomial source dependence.

Consequently the original \(A\times B\) OPE has no singular coefficient and no other accessible energy. This follows by testing its canonical coefficients in the positive one-field space against the analytic pair map, not by assuming a new expansion. Each Taylor coefficient is a finite local field by local spectral finiteness. The lowest coefficient defines the mixed local product \(A B\); for descendants, use the corresponding finite derivatives before coincidence. Literal single-pair convergence identifies these coefficients inside every prescribed correlator. For the leading limit, the tail is bounded by its absolutely convergent sum at one fixed larger source radius times the extra positive power of the shrinking radius. The polynomial coefficient version is the same finite collision-extraction argument used in [the finite-prefix construction](wick-prefix-closure.md); its input here is (20), rather than a Gaussian self-kernel.

Taking the finite collision coefficients on both sides of (20) gives

\[
\langle A'B',AB\rangle
=\langle A',A\rangle\langle B',B\rangle.
\tag{21}
\]

The local product therefore extends to an isometry

\[
\mathcal H_{\mathcal A}\otimes\mathcal H_{\mathcal B}
\longrightarrow\mathcal H,
\qquad A\otimes B\longmapsto AB.
\tag{22}
\]

All steps defining (22) use one-field or two-field positive kernels. They do not posit positivity of arbitrary words. The geometric and partial conformal actions intertwine this map on finite vectors, with the two partial actions on their respective factors. No additional elementary field is introduced.

The image is closed under the original pair OPE after finite exact-energy aggregation. Indeed, a pair of mixed products has the candidate vector equal to the tensor product of its two invariant-sector pair vectors. Sequential finite collision extraction from the already proved all-point identity gives its pairings with all finite product probes. The same extraction of its four-point norm gives exactly the norm of that tensor-product vector. Positivity of the original pair Hilbert space leaves no orthogonal extra component. Each exact-energy OPE coefficient is therefore in the image of (22).

Every correlator of these product fields is obtained by sequential finite coefficient extraction from (3), and is the tensor product of the two invariant hierarchies. Their generated local-field subhierarchy has reflection positivity exactly when both invariant hierarchies do: sufficiency is the product of the two finite positive Gram kernels followed by finite linear combinations, and necessity follows by using the identity in the other factor. With several vacuum sectors, take the corresponding positive direct sum. This statement is inside the original field hierarchy and original OPE grouping; no separately adapted primary basis is asserted to preserve absolute convergence term by term.

## Scope

The theorem supplies all-point factorization of the two complementary invariant local-field classes, and exact-energy OPE closure within each class, without a clustering assumption. It applies to general \(d\geq3\) whenever the normalized partial conformal copy exists.

It does not prove that every ambient local field belongs to the product subspace (22). Additional fields with nontrivial intrinsic energy under both \(Q\) and \(R\) can remain outside that subspace. It also does not prove reflection positivity within either factor or classify its conserved-current algebra. These remain separate questions; the present result removes clustering from the stated invariant-class factorization step and identifies its generated tensor-product subhierarchy.
