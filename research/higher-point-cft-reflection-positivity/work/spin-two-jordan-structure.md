# Four-dimensional spin-two Jordan structure

Status: a new finite-current structure theorem under the locked weak axioms in four dimensions, obtained on 2026-11-15; not independently reviewed. The conserved spin-two product has a positive invariant metric and satisfies the Jordan identity. Every current consequently has a finite orthogonal-idempotent spectral resolution, up to a zero-charge current. The argument uses the established self-charge closure and a finite-dimensional Lie-algebra cocycle vanishing theorem. It never assumes factorized brackets for arbitrary distinct current labels.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and [input guide](../input/README.md) govern this result. Its CFT inputs are the [finite flux theorem](current-charge.md), [charge covariance and adjoints](charge-algebra.md), [spin-two lowering antisymmetry](spin-two-self-action.md), and [four-dimensional self-charge closure](spin-two-self-closure.md). Positivity is only the original one-field positivity.

## Product and charge relation

Let \(A=\mathcal J_2\) be the finite real space of conserved spin-two primaries, with positive two-point metric \(g\). Write

\[
a\circ b=\frac18(D_aT_b+D_bT_a),\qquad
a^2=a\circ a=\frac14D_aT_a.
\tag{1}
\]

The right side of (1) is a conserved primary by the preceding self-action theorem. Let \(Q_a(X)\) be the finite charge on the algebraic one-field domain \(\mathcal D\), with \(X\) in the conformal Lie algebra \(\mathfrak g\). The already proved self relation and its polarization are

\[
[Q_a(X),Q_a(Y)]=Q_{a^2}([X,Y]),
\tag{2}
\]

\[
[Q_a(X),Q_b(Y)]+[Q_b(X),Q_a(Y)]
=2Q_{a\circ b}([X,Y]).
\tag{3}
\]

The antisymmetric-current-label part in (3) remains unrestricted at this stage.

## Positive invariant metric

In fact the primary projection of the unsymmetrized action already obeys

\[
\boxed{
\Pi_{\mathcal J_2}D_aT_b=4a\circ b,
\qquad
g(a\circ b,c)=g(a,b\circ c).
}
\tag{4}
\]

Here \(\Pi_{\mathcal J_2}\) is the finite orthogonal projection onto primary spin-two states, with their common spin components identified by rotation covariance. This does not assert that \(D_aT_b\) has no descendant part.

The only additional kinematic step needed for (4) is that the parity-even part of a conserved spin-\((2,2,2)\) three-point function cannot be antisymmetric under exchanging its first two insertions. The following explicit finite calculation proves it without a stress-tensor normalization.

Put the third insertion at infinity, and encode the three symmetric traceless polarizations by complex null vectors \(a,b,c\). To avoid confusing these polarizations with current labels, all symbols in the next display are only spacetime contractions:

\[
r=x^2,\quad A_0=a\cdot x,\quad B_0=b\cdot x,\quad C_0=c\cdot x,
\quad U=a\cdot b,\quad V=a\cdot c,\quad W=b\cdot c.
\]

The three-point function has degree \(-4\) in \(x\) and degree two in each polarization. Every parity-even monomial is
\[
\frac{U^iV^jW^k
A_0^{\,2-i-j}B_0^{\,2-i-k}C_0^{\,2-j-k}}
{r^{\,5-i-j-k}},
\]
with nonnegative exponents. Interchanging the first two fields sends
\((x,a,b)\mapsto(-x,b,a)\). Its antisymmetric subspace has the three-element basis

\[
\begin{aligned}
F_1&=\frac{A_0B_0C_0(VB_0-WA_0)}{r^4},\\
F_2&=\frac{UC_0(VB_0-WA_0)}{r^3},\\
F_3&=\frac{V^2B_0^2-W^2A_0^2}{r^3}.
\end{aligned}
\tag{5}
\]

In \(d=4\), the spin-two Thomas derivative is
\(D_a=2\partial_a-\tfrac12a\,\partial_a^2\). Set
\[
x=(1,0,0,0),\qquad
u=(1,i,0,0),\qquad w=(1,0,i,0).
\]
Evaluating the first-current divergence \(\partial_x\cdot D_aF_j\) at the three null-polarization choices
\((a,b,c)=(u,u,u),(u,u,w),(u,w,w)\) gives

\[
\begin{pmatrix}
-8&0&0\\
-7&0&-16\\
-12&-24&-24
\end{pmatrix},
\qquad \det=3072.
\tag{6}
\]

Conservation therefore kills every antisymmetric parity-even coefficient. Equation (6) is a direct rational-function differentiation, also checked by exact symbolic arithmetic; it is not a truncation or numerical-rank argument. The general tensor-polynomial setup is the same as [Costa–Penedones–Poland–Rychkov, Section 4 and Appendix A](https://arxiv.org/html/1107.3554v3), but no exchange-antisymmetric stress-tensor classification is imported.

An orientation-odd three-point structure cannot contribute to the dilation flux projected onto a spin-two primary. After angular integration that flux would be an invariant rank-four odd tensor, with two symmetric index pairs from the source and tested current. Its possible epsilon tensor is killed by either symmetric pair. This statement is about the flux, and assumes no parity symmetry of the CFT.

Consequently the primary three-current coefficient
\[
F(a,b,c)=\frac14g\!\left(T_c,\Pi_{\mathcal J_2}D_aT_b\right)
\]
is symmetric in \(a,b\). Radial Hermiticity of \(D_a\) makes it symmetric in \(b,c\). It is fully symmetric. This proves both claims in (4).

## Vanishing cocycle

The external algebraic fact used below is precise. On a finite-dimensional central simple Lie algebra in characteristic zero, a symmetric bilinear form \(h\) satisfying

\[
h(X,[Y,Z])+h(Y,[Z,X])+h(Z,[X,Y])=0
\tag{7}
\]

vanishes unless the algebra is a form of \(\mathfrak{sl}_2\). This is [Dzhumadil'daev–Zusmanovich, *Commutative 2-cocycles on Lie algebras*, Corollary 2.5](https://web.osu.cz/~Zusmanovich/papers/comm2.pdf). It applies to the complexified four-dimensional conformal algebra
\(\mathfrak g_{\mathbb C}\simeq\mathfrak{so}_6(\mathbb C)\simeq\mathfrak{sl}_4(\mathbb C)\).

The same vanishing applies to an \(\operatorname{End}(\mathcal D)\)-valued bilinear map. Test it between any two finite one-field vectors; each matrix coefficient is a scalar cocycle of the form (7). Their vanishing detects every finite output. This step requires no continuity or unbounded-operator product extension.

## First mixed power bracket

Set \(a^3=a\circ a^2\). Consider
\[
C(X,Y)=[Q_a(X),Q_{a^2}(Y)].
\]
Equation (3) says that its antisymmetric Lie-label part is \(Q_{a^3}([X,Y])\). Hence
\[
C(X,Y)=Q_{a^3}([X,Y])+H(X,Y),
\qquad H(X,Y)=H(Y,X).
\tag{8}
\]

Jacobi applied to \(Q_a(X),Q_a(Y),Q_a(Z)\), together with (2), gives
\[
\sum_{\mathrm{cyc}}C(X,[Y,Z])=0.
\]
The \(Q_{a^3}\) part vanishes by the ordinary Lie-algebra Jacobi identity, leaving (7) for \(H\). Cocycle vanishing therefore proves the full relation

\[
\boxed{\qquad
[Q_a(X),Q_{a^2}(Y)]=Q_{a^3}([X,Y]).
\qquad}
\tag{9}
\]

This is a derived mixed-label relation for one element and its square. It is not a substitution of arbitrary distinct labels into the self relation.

## Fourth-power identity

Put
\[
u=a\circ a^3,\qquad v=a^2\circ a^2.
\]
Once more use (3) to write
\[
[Q_a(X),Q_{a^3}(Y)]=Q_u([X,Y])+H_{13}(X,Y),
\quad H_{13}(X,Y)=H_{13}(Y,X).
\tag{10}
\]

Jacobi with \(Q_a(X),Q_a(Y),Q_{a^2}(Z)\), using (9) and the self relation for \(a^2\), now gives
\[
H_{13}(X,[Y,Z])+H_{13}(Y,[Z,X])
=Q_{u-v}([Z,[X,Y]]).
\tag{11}
\]

Adding the three cyclic versions makes the right side zero. The left side is twice the cocycle expression (7), so \(H_{13}=0\). Equation (11) then says \(Q_{u-v}=0\), because \([\mathfrak g,[\mathfrak g,\mathfrak g]]=\mathfrak g\).

The last equality can be promoted from charges to currents. Define the zero-charge subspace
\[
I=\{z\in A:Q_z(X)=0\text{ on }\mathcal D\text{ for every }X\}.
\tag{12}
\]
If \(z\in I\), then \(\Pi_{\mathcal J_2}D_zT_b=0\); equation (4) gives \(z\circ b=0\). Thus \(I\) is an annihilator ideal. Metric invariance then puts every product in \(I^\perp\):
\[
g(x\circ y,z)=g(x,y\circ z)=0.
\]
Both \(u\) and \(v\) are products. Their difference belongs to \(I\cap I^\perp\), which is zero by positivity. We have proved the exact local-current identity

\[
\boxed{\qquad
(a^2)^2=a\circ(a\circ a^2).
\qquad}
\tag{13}
\]

The second mixed power bracket also closes:
\[
[Q_a(X),Q_{a^3}(Y)]
=Q_{a\circ a^3}([X,Y]).
\tag{14}
\]

## Jordan identity

Let \(L_a b=a\circ b\) on the finite current space. These operators are self-adjoint by (4). Differentiate the polynomial identity (13) at \(a\) in an arbitrary direction \(b\). Since \(a^3=a\circ a^2\), the result is the operator identity
\[
4L_{a^2}L_a-L_{a^3}-L_aL_{a^2}-2L_a^3=0.
\tag{15}
\]
Here \(L_a^3\) denotes operator composition, while \(L_{a^3}\) denotes multiplication by the current \(a^3\).

Taking the adjoint of (15) and subtracting it from (15) gives
\[
5(L_{a^2}L_a-L_aL_{a^2})=0.
\]
Therefore

\[
\boxed{\qquad
[L_a,L_{a^2}]=0,
\quad\text{equivalently}\quad
a\circ(a^2\circ b)=a^2\circ(a\circ b).
\qquad}
\tag{16}
\]

The finite conserved-spin-two product is a real Jordan algebra with a positive invariant metric. The argument explains the role of one-field positivity: it removes the zero-charge ambiguity in (13), while metric adjointness converts that fourth-power identity into the full Jordan identity. No assertion that all \(L_a,L_b\) commute follows; the symmetric-matrix free example remains compatible.

## Charge kernel and spectral resolution

The ideal \(I\) is exactly the annihilator of this Jordan algebra. One inclusion was proved above. Conversely, if \(a\) is an annihilator, then \(a^2=0\), and (2) gives
\[
[K_{a,\mu},P_{a,\mu}]=0.
\]
Radial adjointness makes the creator and annihilator norms equal. Induction through the nonnegative geometric energy bands, starting below energy one where \(K_{a,\mu}=0\), makes both maps zero. Geometric covariance then makes all \(Q_a(X)\) zero. This is the zero-bound finite lowering argument in [the partial conformal-energy theorem](partial-conformal-energy.md).

Thus
\[
A=I\perp A_{\mathrm{act}},\qquad
I\circ A=0,\qquad
A_{\mathrm{act}}=I^\perp
\tag{17}
\]
is an orthogonal ideal decomposition. If \(x\in A_{\mathrm{act}}\) and \(x^2=0\), the same argument puts \(x\) in \(I\), so \(x=0\).

The elementwise spectral statement can be seen without classifying simple Jordan factors. A Jordan algebra is power-associative, so the finite subalgebra of positive powers of a fixed \(a\) is commutative associative. Its multiplication operators are commuting self-adjoint operators in the positive inherited metric. Diagonalization decomposes this subalgebra into real one-dimensional idempotent lines and a zero-product annihilator. The latter consists of square-zero currents and therefore lies in \(I\). Consequently every real current has an exact decomposition

\[
\boxed{
a=z+\sum_{i=1}^r\lambda_i e_i,\qquad
z\in I,\qquad
\lambda_i\in\mathbb R,\qquad
e_i\circ e_j=\delta_{ij}e_i.
}
\tag{18}
\]

The idempotents are orthogonal in the physical current metric, since
\(g(e_i,e_j)=g(e_i^2,e_j)=g(e_i,e_i\circ e_j)=0\) for \(i\ne j\).
Equivalently, \(A_{\mathrm{act}}\) is a finite Euclidean Jordan algebra; its usual unit is an active-current unit, not necessarily a current generating the entire geometric conformal action. Formula (18) is the only spectral assertion needed for charge bounds.

Each \(e_i\) defines an exactly normalized conformal charge copy by (2), so [partial conformal energy](partial-conformal-energy.md) gives \(0\leq D_{e_i}\leq D\). Distinct orthogonal idempotents in fact give commuting charge copies. For completeness,
\[
\langle T_{e_j},D_{e_i}T_{e_j}\rangle
=4g(e_j,e_i\circ e_j)=0
\quad(i\ne j).
\]
Positivity of \(D_{e_i}\) on the full one-field domain makes
\(D_{e_i}T_{e_j}=0\), including any descendant component. Its normalized conformal relations and nonnegative intrinsic dilation then give \(K_{e_i}T_{e_j}=0\), followed by \(P_{e_i}T_{e_j}=0\) from the norm commutator, and \(M_{e_i}T_{e_j}=0\) from \([K_{e_i},P_{e_i}]\). Polynomial translation covariance transports this zero local action to every point. The finite nested-flux identity therefore yields
\[
\boxed{\qquad
[Q_{e_i}(X),Q_{e_j}(Y)]=0\quad(i\ne j).
\qquad}
\tag{19}
\]

This establishes commuting conformal copies for a spectral frame, not for arbitrary noncommuting current directions. Since \(e=\sum_i e_i\) is also idempotent, the same energy theorem gives
\[
\sum_iD_{e_i}\leq D,\qquad
|D_a|\leq\max_i|\lambda_i|\,D.
\tag{20}
\]
The gap-one descent estimate then supplies linear geometric-energy bounds for the translation and special-conformal charges as well. The [spin-two Jordan energy note](spin-two-jordan-energy.md) records the full bounds and the stronger Peirce-zero and Peirce-one current-action statements. These are bounds for integrated charges; local current fields and arbitrary current modes require further work.

## Scope

The current Jordan identity, exact spectral resolution modulo zero charge, and commuting spectral-frame copies are consequences of the specified four-dimensional inputs. The sole external algebraic ingredient is the cocycle vanishing theorem stated above; the additional three-current conservation step was displayed explicitly.

The result does not make the current algebra associative, remove antisymmetric-label higher-current sectors for unrelated current directions, identify a local stress tensor for the full theory, or bound all local field insertions. It also does not establish higher-point reflection positivity. It replaces the previously open generic spin-two charge spectral-resolution problem by a finite positive Jordan structure, conditional only on the already proved four-dimensional self-charge closure.
