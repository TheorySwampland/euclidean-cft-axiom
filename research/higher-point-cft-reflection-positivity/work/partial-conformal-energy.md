# Partial conformal charge and geometric energy

Status: an algebraic energy-comparison theorem and a finite current-algebra consequence, obtained on 2026-11-15; not independently reviewed. A geometrically covariant conserved spin-two charge multiplet that closes into an exactly normalized conformal Lie algebra has a positive dilation generator bounded above by geometric radial energy. Its complementary conformal action is positive as well. Under exact finite closure in the conformal Lie-algebra slot, the active real coefficient algebra is forced to be a finite direct sum of real idempotent sectors. Neither closure hypothesis is inferred from a selected three-point function or from the weak axioms alone. The fixed higher-point reflection-positivity proposition remains unresolved.

The positive Hilbert space below is only the one-field completion already supplied by the weak axioms. The actual current charges, their finite local action, geometric covariance, and radial adjoints come from [the flux theorem](current-charge.md) and [the charge-algebra theorem](charge-algebra.md). No local stress tensor, separated-word positivity, energy-growth assumption, or repeated-OPE convergence is added.

## Exact hypothesis

Let \(\mathfrak g=\mathfrak{so}(d,2)\), \(d\geq3\), with its usual complexified conformal basis \(D,P_\mu,K_\mu,M_{\mu\nu}\). Write \(G(X)\) for the geometric conformal action and

\[
\mathcal H=\widehat{\bigoplus}_{E\geq0}\mathcal H_E,
\qquad \dim\mathcal H_E<\infty,
\qquad
\mathcal D=\bigoplus_E^{\mathrm{alg}}\mathcal H_E.
\tag{1}
\]

The geometric \(D=G(D)\) has locally finite spectrum. A partial charge multiplet is a linear map \(Q:\mathfrak g\to\operatorname{End}(\mathcal D)\), extended complex linearly, with the following exact identities on \(\mathcal D\).

* **Geometric covariance:** \([G(X),Q(Y)]=Q([X,Y])\).
* **Normalized closure:** \([Q(X),Q(Y)]=Q([X,Y])\).
* **Radial adjoint:** \(D_Q^*=D_Q\), \(P_{Q,\mu}^*=K_{Q,\mu}\), and \(M_{Q,\mu\nu}^*=-M_{Q,\mu\nu}\), where the stars initially denote adjointness of matrix elements on \(\mathcal D\).

Here \(D_Q=Q(D)\), and similarly for the other generators. In particular,

\[
[D,P_{Q,\mu}]=P_{Q,\mu},\quad
[D,K_{Q,\mu}]=-K_{Q,\mu},\quad
[D,D_Q]=[D,M_{Q,\mu\nu}]=0.
\tag{2}
\]

A real conserved spin-two current already supplies the finite maps, covariance, and adjoints. The additional content is the full normalized closure on all finite local states, including every mixed component and absence of extra charge sectors or central terms. A coefficient of the spin-two projection in \(T\times T\), or the tensor structures of \(\langle TTT\rangle\), does not assert these identities.

If instead exact closure has one nonzero real coefficient \(\kappa\), namely \([Q(X),Q(Y)]=\kappa Q([X,Y])\), apply the theorem to \(Q/\kappa\). The sign and normalization are part of this algebraic statement, not determined merely by a positive two-point normalization.

## Commuting complement

Define \(R(X)=G(X)-Q(X)\) on \(\mathcal D\). The two assumptions immediately give

\[
\boxed{
[R(X),Q(Y)]=0,
\qquad [R(X),R(Y)]=R([X,Y]).
}
\tag{3}
\]

The radial adjoints and physical energy grading are inherited by \(R\). Thus \(R\) is another conformal Lie-algebra representation, commuting algebraically with \(Q\). It need not be the flux of a separate local current. Its dilation generator is

\[
D_R=D-D_Q.
\tag{4}
\]

Both \(D_Q\) and \(D_R\) preserve each finite-dimensional physical energy space and are Hermitian there. Their closures are the self-adjoint direct sums of these finite matrices. They commute strongly with each other and with \(D\). No essential-self-adjointness theorem for arbitrary unbounded charge products is needed for this zero-grade step.

## Positivity by finite lowering

The key lemma is elementary. Suppose \(A,P,K\) preserve \(\mathcal D\), have physical energy grades \(0,+1,-1\), satisfy

\[
A^*=A,\qquad P^*=K,
\qquad [A,K]=-K,
\qquad [K,P]=2A.
\tag{5}
\]

Then \(A\geq0\) on \(\mathcal D\). To prove this, diagonalize \(A\) in a finite physical energy space. If \(Av=\alpha v\) with \(\alpha<0\), choose the largest \(n\) such that \(w=K^nv\ne0\). Such an \(n\) exists because each application lowers nonnegative physical energy by one. Then

\[
Kw=0,\qquad Aw=(\alpha-n)w,
\qquad
\|Pw\|^2=\langle w,[K,P]w\rangle
=2(\alpha-n)\|w\|^2<0,
\tag{6}
\]

a contradiction. This proof uses only finite algebraic charge images. In particular, it does not assume that the partial conformal group has already been integrated or has positive intrinsic energy.

Apply the lemma with \((A,P,K)=(D_Q,P_{Q,\mu},K_{Q,\mu})\), using any one fixed \(\mu\); \(M_{\mu\mu}=0\) gives the last relation in (5). Apply it again to \(R\). Thus

\[
\boxed{\qquad D_Q\geq0,\qquad D_R\geq0,
\qquad 0\leq D_Q\leq D.\qquad}
\tag{7}
\]

These inequalities extend to the self-adjoint closures through their finite-block joint spectral decomposition. The joint spectrum lies in \(\{(\alpha,\beta):\alpha,\beta\geq0\}\), with geometric energy \(E=\alpha+\beta\). Consequently \(D=D_Q+D_R\) as a sum of strongly commuting positive operators, and \(\operatorname{Dom}D=\operatorname{Dom}D_Q\cap\operatorname{Dom}D_R\). Local finiteness is required only for geometric energy; either partial energy can have infinite multiplicity.

This rules out the independent huge lowest weights in the noncompact comparison of [the noncentral-energy note](noncentral-energy-bound.md). That comparison supplied a positive grade but not the geometrically covariant normalized conformal embedding and its commuting complement.

## Generator bound and integration

The same lemma controls rotations without a classification of positive-energy modules. Fix \(\mu\ne\nu\), and use the convention

\[
[K_\mu,P_\nu]=2\delta_{\mu\nu}D-2M_{\mu\nu},
\qquad
[M_{\mu\nu},P_\rho]=\delta_{\nu\rho}P_\mu-\delta_{\mu\rho}P_\nu.
\tag{8}
\]

The complex-direction generators

\[
\begin{aligned}
A_\pm&=\tfrac12(D_Q\mp iM_{Q,\mu\nu}),\\
P_\pm&=\tfrac12(P_{Q,\mu}\pm iP_{Q,\nu}),
\qquad K_\pm=P_\pm^*
\end{aligned}
\tag{9}
\]

satisfy (5), with \([A_\pm,P_\pm]=P_\pm\) as well. Their physical grades are again \(0,+1,-1\). Hence

\[
-D_Q\leq iM_{Q,\mu\nu}\leq D_Q.
\tag{10}
\]

Since \(D_Q\) commutes with each rotation generator, the absolute-value form is \(|iM_{Q,\mu\nu}|\leq D_Q\leq D\).

For \(P_{Q,\mu},K_{Q,\mu}\), the noncentral form identity and (7) give

\[
\|P_{Q,\mu}u\|^2-\|K_{Q,\mu}u\|^2
=2\langle u,D_Qu\rangle\leq2E\|u\|^2,
\qquad u\in P_{\leq E}^D\mathcal D.
\tag{11}
\]

The gap-one descent theorem in [the noncentral-energy note](noncentral-energy-bound.md), applied to the closures of these adjointable maps, gives, with \(n=\lfloor E\rfloor\),

\[
\begin{aligned}
\|K_{Q,\mu}P_{\leq E}^D\|^2
&\leq n(2E-n-1)\leq E^2,\\
\|P_{Q,\mu}P_{\leq E}^D\|^2
&\leq(n+1)(2E-n)\leq(E+1)^2.
\end{aligned}
\tag{12}
\]

Each map has an exact energy shift, so images of distinct physical energy spaces are orthogonal. Summing the homogeneous bounds yields directly

\[
\|K_{Q,\mu}u\|\leq\|Du\|,
\qquad
\|P_{Q,\mu}u\|\leq\|(D+1)u\|,
\qquad u\in\mathcal D.
\tag{13}
\]

Every real infinitesimal generator of \(Q\), and likewise of \(R\), therefore has finite physical bandwidth and a bound \(C_X\|(D+1)u\|\). On input energy at most \(E\), repeated application gives an estimate \(C_X^n(E+1)_n\|u\|\). The finite-radial vectors are analytic, including mixed products from fixed finite sets of generators. The standard analytic-vector integration argument used in [the orbit-domain note](conformal-orbit-domain.md) now integrates both actions to unitary representations of the simply connected conformal group. Their algebraic commutation extends to commuting unitary actions: the exponential power series commute on the common analytic domain for small parameters, and iteration extends this to arbitrary parameters. Their diagonal action is the original geometric representation.

In particular, the result is stronger than positivity of two finite matrices on geometric primary spaces. It gives operator energy comparisons on the full one-field Hilbert space. It does not assert factorization of the prescribed correlator hierarchy.

## Finite coefficient algebra

There is a useful extension that does not assume a positive invariant form or even a unit on the coefficient space. Let \(V\) be a finite-dimensional real vector space of real charge multiplets \(Q_a\), linear in \(a\in V\), obeying geometric covariance and the radial adjoints above. Suppose a bilinear operation \(a\circ b\) satisfies the exact factorized closure

\[
\boxed{\quad
[Q_a(X),Q_b(Y)]=Q_{a\circ b}([X,Y])
\quad}
\tag{14}
\]

for every \(a,b,X,Y\), as identities on all of \(\mathcal D\). This excludes additional conserved-vector, higher-spin, descendant-flux, or other charge sectors in the commutator. Define the common coefficient kernel

\[
I=\{a\in V:Q_a(X)=0\text{ on }\mathcal D\text{ for every }X\in\mathfrak g\},
\qquad A=V/I.
\tag{15}
\]

Perfectness of \(\mathfrak g\) makes \(I\) a two-sided ideal. Antisymmetry of the commutator makes the product on \(A\) commutative. Jacobi with entries \(Q_a(X),Q_b(X),Q_c(Y)\) gives

\[
Q_{a\circ(b\circ c)-b\circ(a\circ c)}([X,[X,Y]])=0.
\tag{16}
\]

Choose \(X,Y\) with \([X,[X,Y]]\ne0\). If \(Q_w\) vanishes at one nonzero Lie element, geometric covariance makes its zero set an ideal of the simple real algebra \(\mathfrak{so}(d,2)\), hence makes \(Q_w\) zero everywhere. Thus (16) is an identity in \(A\). Combined with commutativity, it implies associativity. Therefore pure finite closure already forces a real commutative associative coefficient algebra; associativity need not be postulated separately.

Positivity further forces

\[
\boxed{\qquad A\simeq\mathbb R^r.\qquad}
\tag{17}
\]

Here is a proof that uses no coefficient-space inner product.

First note the zero-bound descent lemma: if a lowering/raising adjoint pair of physical grades \(-1,+1\) satisfies \(\|Pu\|^2-\|Ku\|^2\leq0\), both maps vanish. Below energy one, \(K=0\), hence \(P=0\); adjointness against the already vanishing lower-energy creator and induction through successive unit energy bands prove the assertion. This is the zero-constant case of the noncentral estimate and uses only finite local charge images.

If \(b^2=0\) in \(A\), (14) gives \([K_{b,\mu},P_{b,\mu}]=0\). Zero-bound descent gives \(P_{b,\mu}=K_{b,\mu}=0\). Geometric covariance, or simplicity as above, then gives \(Q_b=0\), so faithfulness of (15) forces \(b=0\). Every nonzero nilpotent has a nonzero square-zero power. Thus \(A\) is reduced.

For clarity, a unit follows automatically at this stage. The finite-dimensional unitization \(\mathbb R\oplus A\) is reduced: a nilpotent has zero scalar coordinate and would give a nilpotent in \(A\). A finite-dimensional reduced commutative real unital algebra is a product of copies of \(\mathbb R\) and \(\mathbb C\). The augmentation ideal \(A\) is therefore a product of some of these factors, and has its own identity unless it is zero.

A complex factor would contain real elements \(e,j\) with \(e^2=e\), \(ej=j\), and \(j^2=-e\). The idempotent \(e\) defines a normalized conformal copy, so (7) gives \(D_e\geq0\). But (14) gives

\[
\|P_{j,\mu}u\|^2-\|K_{j,\mu}u\|^2
=-2\langle u,D_eu\rangle\leq0.
\tag{18}
\]

Zero-bound descent kills \(Q_j\), and then \(j^2=-e\) kills \(Q_e\), contradicting faithfulness. This excludes every complex factor and proves (17). The requirement that every real coefficient have \(P_a^*=K_a\) is essential here: allowing instead a general involution with \(j^*=-j\) would merely allow complexification of a real current, which is not an additional Hermitian sector.

Let \(e_1,\ldots,e_r\) be the algebraic orthogonal idempotents of (17), so \(e_ie_j=\delta_{ij}e_i\), and set \(D_i=D_{e_i}\). Distinct charge copies commute. Their sum corresponds to the coefficient unit \(e=\sum_i e_i\), which is itself a normalized copy; it need not equal the geometric action. Equation (7) applied to that sum gives

\[
\boxed{\qquad D_i\geq0,\qquad
\sum_iD_i=D_e\leq D.\qquad}
\tag{19}
\]

For \(a=\sum_i\lambda_i e_i\), define \(\|a\|_\infty=\max_i|\lambda_i|\). The zero-grade matrices commute, so their self-adjoint closures strongly commute and

\[
\begin{aligned}
|D_a|&\leq\|a\|_\infty D,\\
0\leq D_{a^2}&=\sum_i\lambda_i^2D_i
\leq\|a\|_\infty^2D,\\
[K_{a,\mu},P_{a,\mu}]&=2D_{a^2}.
\end{aligned}
\tag{20}
\]

The descent estimate therefore gives

\[
\|K_{a,\mu}u\|\leq\|a\|_\infty\|Du\|,
\qquad
\|P_{a,\mu}u\|\leq\|a\|_\infty\|(D+1)u\|.
\tag{21}
\]

Rotations obey the corresponding bound \(|iM_{a,\mu\nu}|\leq\|a\|_\infty D\), by summing the commuting sector inequalities (10). Thus every charge in this finite family has a multiplicity-independent linear geometric-energy bound, with its coefficient norm determined by the exact algebra.

## CFT application and remaining condition

The spin-two primary space at dimension \(d\) is finite by local spectral finiteness. If a real subspace of its charges satisfies the exact factorized closure (14), the preceding result applies to that subspace after quotienting zero-flux directions. There is no need to assume that its coefficient unit acts as all geometric translations: the remaining geometric action is the positive complement in (3)–(7).

For a normalized local state of physical energy \(h\), one obtains the concrete coupling bound

\[
|\langle u,D_a u\rangle|\leq\|a\|_\infty h.
\tag{22}
\]

The same family can control a noncentral field commutator that closes onto these charge forms: its coefficient functions and (20) give the \(c_f(E)=O(1+E)\) input to [noncentral energy descent](noncentral-energy-bound.md). Bounds for the charges alone do not bound the local current at a point; the finite flux multiplet does not contain all local current modes.

Exact closure is a substantive finite-current OPE target. The flux theorem expresses a nested charge commutator through the finite local action of one charge on the other current. One can therefore seek a finite conserved-flux identity, including every descendant and other-current output and allowing terms whose flux is identically zero, that implies (14) on all local fields. Equality only after projection onto the original spin-two primary space is insufficient. The free symmetric-matrix example in [the charge-algebra note](charge-algebra.md) explicitly produces an additional conserved-vector descendant; its projected Jordan product is nonassociative and does not satisfy (14).

Accordingly, this note does not infer normalized closure from \(TTT\), classify arbitrary spin-two charges, or prove the fixed reflection-positivity proposition. It establishes that once the exact covariant idempotent or finite factorized charge algebra is present, geometric energy itself bounds its intrinsic positive energies. The uncontrolled independent lowest-weight parameter of an isolated noncompact Lie algebra is then unavailable.

The subsequent [four-dimensional self-closure theorem](spin-two-self-closure.md) and [eigen-current construction](spin-two-eigen-current.md) provide at least one such normalized copy whenever any spin-two charge is nonzero. They do not assume the mixed factorized closure (14).
