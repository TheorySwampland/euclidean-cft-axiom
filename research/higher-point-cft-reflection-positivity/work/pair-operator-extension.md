# Pair domain and operator extension

Status: a new operator-boundary lemma and a strengthening of the abstract fusion countermechanism, recorded 2026-11-15. These statements do not decide [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md). In particular, no conformal Ward identity or complete Euclidean crossing hierarchy is constructed here.

The source remains exactly the package fixed in [the input guide](../input/README.md). The starting CFT facts are the one- and two-insertion Hilbert realization and the row/column estimates in [the pair-domain note](pair-domain.md). The abstract input for the open-family construction is [the fusion-order counterexample](fusion-order-lemma.md), used without changing its coefficient grouping.

## Boundary identity

Use inner products antilinear in the first argument. Let \(S_0\) be densely defined and symmetric, initially on a finite-energy span \(\mathcal D_0\), and put \(S_{\min}=\overline{S_0}\), \(S_{\max}=S_0^*\). Define its Green form by

\[
\Gamma(p,q)=\langle S_{\max}p,q\rangle-\langle p,S_{\max}q\rangle,
\qquad p,q\in\operatorname{Dom}S_{\max}.
\tag{1}
\]

It vanishes when either argument belongs to \(\operatorname{Dom}S_{\min}\), and therefore descends to the graph-boundary quotient

\[
\mathcal B=\operatorname{Dom}S_{\max}/\operatorname{Dom}S_{\min}.
\tag{2}
\]

A symmetric extension selects a subspace on which \(\Gamma\) vanishes. Thus the relevant issue is not only whether source vectors belong to some extension domain, but whether the field images and the damped probes obey the same boundary condition.

Let \(P_N\) be the canonical finite-energy projections. Suppose \(x,y\in\operatorname{Dom}S_{\max}\). Then

\[
\begin{aligned}
\lim_N\langle S_0P_Nx,y\rangle
&=\lim_N\langle P_Nx,S_{\max}y\rangle\\
&=\langle x,S_{\max}y\rangle\\
&=\langle S_{\max}x,y\rangle-\Gamma(x,y).
\end{aligned}
\tag{3}
\]

The associated scalar series is absolutely convergent by Cauchy–Schwarz, because its terms are the products of the Hilbert coordinates of \(x\) and \(S_{\max}y\). No boundedness of \(S_0P_Nx\) is used. Equation (3) is an exact boundary representation of a possible OPE limit defect even when both coordinate limits are genuine Hilbert vectors.

For a prospective three-word coordinate vector \(h_W=S_{\max}x_W\), an outgoing radial separation gives a probe of the form

\[
y_{W',\tau}=e^{-\tau D}h_{W'}.
\]

Whenever that probe belongs to \(\operatorname{Dom}S_{\max}\), and the prescribed single-pair scalar expansion has the left side of (3), its difference from the Hilbert pairing is exactly \(-\Gamma(x_W,y_{W',\tau})\). These domain and scalar-identification hypotheses are not being derived for general CFT words here.

If both vectors belong to one symmetric extension domain, the defect vanishes. Essential selfadjointness also makes it vanish, once the stated maximal-domain memberships have been established. Selfadjointness of an extension containing the source alone does not suffice: the outgoing probe has to obey its boundary condition too.

## A common selfadjoint field with a negative iterated product

The following elementary model separates source-domain Hermiticity from closure under another field action.

Suppose \(S_{\min}\) has equal nonzero deficiency indices. Choose nonzero

\[
f_+\in\ker(S_{\max}-i),\qquad
f_-\in\ker(S_{\max}+i),\qquad
\|f_+\|=\|f_-\|,
\]

and a selfadjoint extension \(S_U\) whose boundary unitary maps \(f_+\) to \(f_-\). Set

\[
f=f_++f_-,\qquad g=S_{\max}f=i(f_+-f_-).
\tag{4}
\]

Then

\[
f\in\operatorname{Dom}S_U,\quad S_Uf=g,\quad
S_{\max}g=-f,
\tag{5}
\]

but \(g\notin\operatorname{Dom}S_U\). Indeed, its deficiency components have the opposite relative sign from the extension's boundary condition. Consequently

\[
\boxed{\quad
\lim_N\langle S_0P_Nf,g\rangle=-\|f\|^2,
\qquad
\langle S_Uf,S_Uf\rangle=\|g\|^2.
\quad}
\tag{6}
\]

The scalar series on the left is absolutely convergent. The discrepancy is

\[
\Gamma(f,g)=\|g\|^2+\|f\|^2>0.
\tag{7}
\]

This avoids the defect of using a single unbalanced deficiency vector: the source \(f\) belongs to an actual selfadjoint field domain, so field Hermiticity on that source is satisfied.

If \(\mathcal D_0\) is invariant under \(S_0\), take an orthonormal basis \(e_n\) in that domain and let

\[
A_{mn}=\langle S_0e_m,S_0e_n\rangle,
\qquad f_n=\langle e_n,f\rangle.
\]

Every finite matrix \(A\) is positive semidefinite. Its rows are in \(\ell^2\), since

\[
A_{mn}=\langle S_0^2e_m,e_n\rangle.
\]

Every inner series below is therefore absolutely convergent, and

\[
\sum_n A_{mn}f_n
=\langle S_0e_m,g\rangle=-f_m.
\]

Both iterated Gram sums consequently converge absolutely at each successive stage and equal

\[
\sum_m\overline{f_m}\left(\sum_n A_{mn}f_n\right)=-\|f\|^2.
\tag{8}
\]

Thus a common Hermitian field, a selfadjoint extension containing the source, a Hilbert-valued coordinate limit, positive finite Gram matrices, and Hermiticity of the iterated product can coexist with a negative iterated value. The missing compatibility is invariance of the chosen boundary condition under the further field action.

A concrete realization is \(S_0=-i\partial_x\) on \(C_c^\infty(0,1)\), with the periodic selfadjoint extension, and

\[
f(x)=e^{-x}+e^{x-1}.
\]

Here \(f(0)=f(1)\), so \(f\) is in the periodic first-derivative domain; its derivative has opposite nonzero endpoint values, so \(f\) is outside the square domain. Nevertheless \(S_{\max}^2f=-f\). The boundary identity is the ordinary integration-by-parts formula

\[
\langle u,-v''\rangle-\langle -iu',-iv'\rangle
=-[\overline u\,v']_0^1.
\tag{9}
\]

This fixed-source model is illustrative. It does not supply an admissible open geometric family. The next construction does supply the open source and output-separation variables of the abstract fusion problem.

## A weight factorization

We need a diagonal factorization of normally absolutely convergent scalar series.

Suppose \(a_i^{(k)}>0\), \(b_i^{(k)}>0\) are nondecreasing in \(k\) and

\[
\sum_i a_i^{(k)}b_i^{(k)}<\infty
\qquad\text{for every }k.
\tag{10}
\]

There exist positive weights \(w_i\) such that, for every \(k\),

\[
\sum_i(w_i a_i^{(k)})^2<\infty,
\qquad
\sum_i(b_i^{(k)}/w_i)^2<\infty.
\tag{11}
\]

To prove this, choose strictly increasing indices \(N_k\) with

\[
\sum_{i\geq N_k}a_i^{(k)}b_i^{(k)}\leq2^{-k}.
\]

For \(N_k\leq i<N_{k+1}\), define

\[
w_i^2=b_i^{(k)}/a_i^{(k)}.
\]

For a fixed \(j\leq k\), both squared terms in (11), restricted to this block, are at most \(a_i^{(k)}b_i^{(k)}\). Sum over \(k\geq j\); the finitely many earlier indices cause no difficulty. If a supplied \(b_i^{(k)}\) can vanish, first add one strictly positive summable sequence. In the application below \(a_i^{(k)}\leq1\), so adding \(2^{-i}\) preserves (10).

## Symmetric doubling of the open fusion example

Retain all notation and results of [the fusion-order construction](fusion-order-lemma.md). In particular it supplies finite-support real vectors \(v_i\in H_{\mathrm o}\), locally finite source exponents \(\lambda_i>0\), output energy \(D_{\mathrm o}\), and

\[
\begin{aligned}
c(z)&=\sum_i e^{-\lambda_i z}v_i,\\
h_i(w;\tau)&=\langle v_i,e^{-\tau D_{\mathrm o}}c(w)\rangle,\\
K(z,w;\tau)&=\sum_i e^{-\lambda_i z}h_i(w;\tau)\\
&=\langle c(z),e^{-\tau D_{\mathrm o}}c(w)\rangle
+g(z)g(w)t(\tau).
\end{aligned}
\tag{12}
\]

These formulas are written for positive real parameters; the local holomorphic extension uses the corresponding bilinear expressions. Each output coordinate receives only finitely many source contributions, each \(v_i\) has finite support, \(c\) is Hilbert-holomorphic, the outer scalar series is normally absolutely convergent, and \(K(1,1;1)<0\).

Choose a nested compact exhaustion of the positive complex half-planes, with source lower real-part bound \(\sigma_k\downarrow0\). Set

\[
a_i^{(k)}=e^{-\sigma_k\lambda_i},\qquad
b_i^{(k)}=2^{-i}+\sup_{(w,\tau)\in C_k\times C_k}|h_i(w;\tau)|.
\tag{13}
\]

The absolute majorants proved in the fusion construction give (10), including the supremum in (13). Apply the weight lemma. On

\[
H=H_{\mathrm s}\oplus H_{\mathrm o},\qquad H_{\mathrm s}=\ell^2(\{i\}),
\]

define on finite vectors

\[
Ve_i=v_i/w_i,
\qquad
S_0=\begin{pmatrix}0&V^\dagger\\V&0\end{pmatrix}.
\tag{14}
\]

Here \(V^\dagger\) denotes the formal transposed matrix on finite vectors. Each row and column is finite, because the old construction has finite adjacent block support. Hence \(S_0\) maps finite vectors to finite vectors, is real symmetric, and is closable. Its source and output energies may be combined into one locally finite positive energy operator.

Put

\[
x(z)=\left((w_i e^{-\lambda_i z})_i,0\right),
\qquad
y(w,\tau)=\left(0,e^{-\tau D_{\mathrm o}}c(w)\right).
\tag{15}
\]

The first estimate in (11) makes \(x(z)\) a locally Hilbert-holomorphic source family. Coordinate evaluation of the adjoint gives

\[
S_{\max}x(z)=(0,c(z)).
\tag{16}
\]

The second estimate in (11) gives

\[
S_{\max}y(w,\tau)=\left((h_i(w;\tau)/w_i)_i,0\right)\in H,
\tag{17}
\]

again locally holomorphically. Both families therefore belong to the maximal domain with its graph topology. Their scalar boundary identity is exactly

\[
\begin{aligned}
\langle x(z),S_{\max}y(w,\tau)\rangle&=K(z,w;\tau),\\
\langle S_{\max}x(z),y(w,\tau)\rangle
&=\langle c(z),e^{-\tau D_{\mathrm o}}c(w)\rangle,\\
\boxed{\quad\Gamma(x(z),y(w,\tau))=-g(z)g(w)t(\tau).\quad}
\end{aligned}
\tag{18}
\]

The weights cancel from every canonical reduced vector:

\[
S_0P_{\leq\Lambda}x(z)
=\left(0,\sum_{\lambda_i\leq\Lambda}e^{-\lambda_i z}v_i\right).
\tag{19}
\]

Thus all previous fusion identities, the open parameter family, the absolute scalar convergence, the negative value, and the divergent canonical norms remain intact. In addition, the source is now a genuine Hilbert vector for the same symmetric field that generates the reduced vectors. For \(z>\beta>0\), it has the actual radial-source form

\[
x(z)=e^{-\beta D}x(z-\beta).
\tag{20}
\]

The extension-domain claim can be strengthened. The domain

\[
\mathcal E=\mathcal D_0+\operatorname{span}\{x(z):z>0\}
\tag{21}
\]

is symmetric for \(S_{\max}\): source-source Green forms vanish because source and output summands are orthogonal, while core-source forms vanish by the adjoint identity. All data are real, so its closure commutes with complex conjugation. Conjugation exchanges its two deficiency spaces, giving equal deficiency indices and hence a selfadjoint extension \(S_{\mathrm{ext}}\); see [Teschl, Theorems 2.27 and 2.29](https://radon.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe2.pdf#page=104). This one extension contains every real-positive source \(x(z)\), with

\[
S_{\mathrm{ext}}x(z)=(0,c(z)).
\tag{22}
\]

It also contains the complex source family. Indeed, its domain is a closed complex subspace of \(\operatorname{Dom}S_{\max}\) with the graph topology. Compose the graph-holomorphic map \(x(z)\) with the quotient by that subspace; the result vanishes for positive real \(z\), so the holomorphic identity theorem makes it vanish on the whole half-plane. Equation (22) therefore holds there as well.

Where the boundary term in (18) is nonzero, the corresponding outgoing probe \(y(w,\tau)\) cannot belong to the same extension domain. In particular, the failure persists despite a common selfadjoint field whose source family is holomorphic in its graph norm. What fails is the boundary condition needed for the damped field image and the canonical spectral truncations.

For any fixed positive annular margin \(a\), this finite-row/finite-column matrix can also be written as a damped common-field matrix

\[
S_0=e^{-aD}M e^{-aD},\qquad M_{AB}=e^{a(E_A+E_B)}(S_0)_{AB}.
\tag{23}
\]

The matrix \(M\) is real symmetric, and every further choice of positive left and right margins retains finite rows and columns. Thus the mere availability of all such annular matrix operators does not eliminate this mechanism. This is an algebraic statement; it supplies no conformal transformation law for \(M\).

## Channel compatibility

Suppose an actual CFT word can be expressed in several channels \(p\), and suppose each channel admits a representation of the kind used in (3), with the same identified Hilbert coordinate vector for that word. If the corresponding boundary forms are \(\Gamma_p\), equality of the prescribed channel values gives

\[
\Gamma_p(x_W^{(p)},y_{W',\tau}^{(p)})
=\Gamma_q(x_W^{(q)},y_{W',\tau}^{(q)}).
\tag{24}
\]

It equates the boundary defects. It does not, as an algebraic statement, set their common value to zero. A proof can finish this route by showing that one allowed channel places both arguments in the same symmetric extension domain, or by showing directly that the common boundary class is zero.

Euclidean permutation symmetry and four-point crossing have not been shown to give that domain compatibility. Finite-core commutation of operators is weaker than strong commutation of chosen selfadjoint extensions, and even strong commutation does not itself put an arbitrary state in the domains of their unbounded products. Invoking commuting resolvents would therefore require both a construction of the appropriate extensions and an argument that their bounded-resolvent relations are the ones selected by the prescribed correlators.

The open doubled construction does not satisfy the full hypotheses of the CFT proposition: its source and output modules are abstract, no prescribed primary-descendant intertwiner is realized, and the other Euclidean pair channels are absent. It nevertheless removes two possible automatic repairs of the abstract fusion example: requiring one common Hermitian field matrix, and requiring all actual source vectors to lie in one selfadjoint field domain. The still viable CFT target is a constraint on the boundary condition of the field image, supplied by the actual conformal intertwiner and the complete locality/crossing hierarchy.

Two later results clarify this target. [The three-channel calculation](triple-channel-boundary.md) shows that the cyclic associator identity annihilates channel differences, without setting their common defect to zero. [The radial-phase smoothing theorem](radial-phase-criterion.md) supplies a sufficient alternative to sharp graph convergence: Hilbert-valued temperedness on an imaginary radial-time line gives norm-convergent smooth source sums after extra contraction. The present negative construction must fail that condition wherever its defect is nonzero, despite its local graph holomorphy.

## Joint tensor multiplication is not closable

A different proposed repair would treat the multiplication of two coherent one-field states as a closed map from their Hilbert tensor product to the low-point Hilbert space. That property already fails in ordinary positive CFTs and must not be confused with closability of a fixed damped field.

Let \(A,B\) have positive dimensions and a nonzero two-point pairing; for example take a real generalized free scalar twice. For two distinct points inside the reflection ball, put

\[
z=|A(x)\rangle\otimes|B(y)\rangle,\qquad
w=|A(x)B(y)\rangle.
\]

Suppose a linear multiplication map \(m\), defined on the coherent tensor states at all contracted separated pairs, sends \(z\) to \(w\) and respects dilation covariance. Its source energy is
\(D_{\rm in}=D_A\otimes1+1\otimes D_B\), bounded below by
\(\Delta_A+\Delta_B>0\). Therefore

\[
z_t=e^{-tD_{\rm in}}z\longrightarrow0
\quad\text{in the tensor-product norm}.
\]

Dilation covariance gives

\[
mz_t=e^{-tD}w\longrightarrow P_0w.
\]

The last limit is strong in the established low-point Hilbert space, by the spectral theorem. Its vacuum component is the nonzero two-point correlator \(\langle A(x)B(y)\rangle\), so \(P_0w\ne0\). This is the defining obstruction to closability.

The argument is conditional only on the proposed multiplication being a well-defined linear map on that coherent span; if finite tensor relations prevented even that definition, they would be an earlier obstruction. Every configuration at finite \(t\) is separated. The singularity appears only as the two points approach their common collision center, where the identity channel compensates the positive input dilation weights.

Thus even a fully positive generalized free theory cannot supply this closed joint tensor-product multiplication. It is an intrinsically stronger and inappropriate domain requirement. The viable fixed-field route instead concerns a specified pair state, a specified damped field, and compatibility of its outgoing image with the correlator's boundary condition.
