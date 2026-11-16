# Existence of a normalized spin-two eigen-current

Status: a four-dimensional consequence of the new self-charge closure theorem, obtained on 2026-11-15; not independently reviewed. If any real conserved spin-two current has a nonzero charge, there is a real conserved spin-two current \(T\) satisfying \(T^2=T\) as an exact local-field identity. Its charges form a normalized conformal copy, with \(0\leq D_T\leq D\) and a commuting positive conformal complement. The proof needs neither mixed factorized charge closure nor an associative or Jordan current algebra. It also avoids assuming a Frobenius metric. The fixed higher-point reflection-positivity proposition remains unresolved.

The new input is [four-dimensional spin-two self-charge closure](spin-two-self-closure.md). The positive Hilbert space used throughout is the original one-field completion. All current operations act on its algebraic finite-radial-energy domain \(\mathcal D\).

## Finite current square

Let \(\mathcal J\) be the finite real vector space of real conserved spin-two primary multiplets of dimension four, after the already justified one-field null quotient. The square and its polarization are

\[
T^2=\frac14D_TT\in\mathcal J,
\qquad
T\circ U=\frac18(D_TU+D_UT)\in\mathcal J.
\tag{1}
\]

The product is real, bilinear, and commutative. No associativity or invariance of the positive current two-point form is assumed here. In particular, \(D_TU\) itself need not lie in \(\mathcal J\); only the displayed symmetric combination has been proved primary and conserved.

The exact charge identities supplied by self-closure are

\[
[Q_T(X),Q_T(Y)]=Q_{T^2}([X,Y])
\tag{2}
\]

and, after polarization,

\[
[Q_T(X),Q_U(Y)]+[Q_U(X),Q_T(Y)]
=2Q_{T\circ U}([X,Y]).
\tag{3}
\]

The unpolarized mixed bracket is not prescribed by (3).

Define the zero-charge subspace

\[
\mathcal I=\{T\in\mathcal J:Q_T(X)=0
\text{ on }\mathcal D\text{ for every }X\in\mathfrak{so}(4,2)\}.
\tag{4}
\]

It can be nontrivial; a nonzero local current is not assumed to have a nonzero flux. Equation (3), together with perfectness of the conformal Lie algebra, makes \(\mathcal I\) an ideal for \(\circ\). Thus the finite-dimensional real quotient

\[
\mathcal A=\mathcal J/\mathcal I
\tag{5}
\]

has a well-defined commutative square. No positive metric on this quotient is required for the existence argument.

## Absence of an active square-zero element

If \([T]^2=0\) in \(\mathcal A\), then \(Q_{T^2}=0\), so (2) says that all charges of \(T\) commute. For each fixed component,

\[
[K_{T,\mu},P_{T,\mu}]=0,
\qquad P_{T,\mu}^*=K_{T,\mu}.
\tag{6}
\]

The lowering map has geometric energy grade \(-1\). Below physical energy one it vanishes; (6) then makes the raising map vanish too. Induct through successive unit energy intervals. Adjointness against the already vanishing lower-energy creator makes the next lowering map zero, and (6) again makes the creator zero. This is the zero-bound case of [noncentral energy descent](noncentral-energy-bound.md), and involves only finite local images.

Thus \(P_{T,\mu}=K_{T,\mu}=0\) for all \(\mu\). Geometric covariance gives \(D_T=M_{T,\mu\nu}=0\), hence \(T\in\mathcal I\). We have proved

\[
\boxed{\qquad x\in\mathcal A,\quad x^2=0
\quad\Longrightarrow\quad x=0.\qquad}
\tag{7}
\]

This assertion is about active charge directions. It does not rule out nonzero square-zero currents in \(\mathcal I\).

## Finite-dimensional existence

Here is the needed real-algebra fact, with a proof. Let \(V\ne0\) be a finite-dimensional real vector space with a continuous homogeneous quadratic square, and suppose \(x^2\ne0\) for \(x\ne0\). Then \(V\) contains a nonzero idempotent.

Choose any Euclidean norm and put

\[
F(x)=\frac{x^2}{\|x^2\|},\qquad x\in S(V).
\tag{8}
\]

This is a smooth even map of the unit sphere: \(F(-x)=F(x)\). It must have a fixed point. For sphere dimension at least one, suppose otherwise. The formula

\[
H_s(x)=
\frac{(1-s)F(x)-s x}{\|(1-s)F(x)-s x\|},
\qquad 0\leq s\leq1,
\tag{9}
\]

would homotope \(F\) to the antipodal map. Its denominator cannot vanish: that would require \(s=1/2\) and \(F(x)=x\). The antipodal map has mod-two degree one. But an even smooth sphere map has mod-two degree zero, since the preimage of a regular value consists of pairs \(x,-x\). This is a contradiction. In dimension one, the unit sphere has two points and an even map is constant, hence visibly has a fixed point.

At a fixed point \(x\), one has \(x^2=\kappa x\), with \(\kappa=\|x^2\|>0\). Therefore \(e=x/\kappa\) satisfies \(e^2=e\).

Apply this fact to (5)–(7). If \(\mathcal A\ne0\), it contains a nonzero idempotent. Choose any real current representative \(E\in\mathcal J\). Then

\[
E^2-E\in\mathcal I,
\qquad
[Q_E(X),Q_E(Y)]=Q_E([X,Y]),
\qquad Q_E\ne0.
\tag{10}
\]

Thus already at the charge level, a normalized conformal copy exists. The [partial conformal energy theorem](partial-conformal-energy.md) applies and gives \(0\leq D_E\leq D\), together with its positive commuting complement.

## Exact local lift

One can improve (10) to an exact current identity, without any choice of quotient metric or a mixed-label closure theorem. Let

\[
\mathcal W=\operatorname{span}_{\mathbb R}\{E\}+\mathcal I
\subset\mathcal J.
\tag{11}
\]

This finite-dimensional space is invariant under \(D_E\). Indeed,

\[
D_EE=4E^2\in\mathcal W,
\qquad
D_EI=8E\circ I\in\mathcal I
\quad(I\in\mathcal I),
\tag{12}
\]

where \(D_IE=0\) was used in the second identity. The radial adjoint makes this invariant restriction self-adjoint in the positive current two-point form. Since every vector in \(\mathcal W\) has physical energy four, its spectrum lies in \([0,4]\) by the partial-energy theorem.

For every \(v\in\mathcal W\), equations (10)–(12) give the charge-map identity

\[
Q_{D_Ev}(X)=4Q_v(X).
\tag{13}
\]

Decompose \(E\) into the finitely many eigenspaces of \(D_E|_{\mathcal W}\). An eigencomponent of eigenvalue \(\lambda\ne4\) has zero charge by (13). Consequently

\[
T:=\mathbf1_{\{4\}}(D_E|_{\mathcal W})E
\tag{14}
\]

has the same nonzero charge as \(E\). It is a finite real conserved spin-two primary, and

\[
D_T=D_E,\qquad D_ET=4T,
\qquad
\boxed{\quad T^2=\tfrac14D_TT=T.\quad}
\tag{15}
\]

The spectral projection in (14) is merely a polynomial in a finite self-adjoint matrix. It makes no infinite-sum or field-domain assumption. Equation (15) is an exact equality in the null-quotiented local-field space, so the established null-decoupling theorem makes it valid inside the original separated correlators.

## Consequence and boundary

There is therefore a precise dichotomy in four dimensions.

* Every real conserved spin-two current has zero charge. Then its square vanishes, and this argument provides no nontrivial conformal sector.
* Some real conserved spin-two current has a nonzero charge. Then there exists an exact normalized eigen-current \(T^2=T\), and its charge multiplet obeys

\[
0\leq D_T\leq D,
\qquad
G-Q_T\text{ is a commuting positive conformal action}.
\tag{16}
\]

All its charge generators have the multiplicity-independent linear geometric-energy bounds established in [the partial-energy note](partial-conformal-energy.md). In particular, the noncompact lowest-weight ambiguity is absent for at least one actual current direction whenever the charge map is nonzero.

The argument neither shows that a prescribed initial current lies in a power-associative subalgebra nor proves that the full current space splits into mutually commuting idempotents. It also does not identify the complementary geometric action with the flux of another local current. Those are stronger questions. The bounded result here is existence of one exact normalized current, obtained directly from self-closure, finite current dimension, positive one-field adjoints, and geometric positive energy.
