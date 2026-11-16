# Finite scalar and charge structure

Status: new finite algebra consequences of the weak-CFT charge identities, obtained on 2026-11-15; not independently reviewed. Internal-current covariance supplements the previously derived skew-derivation identity. Together they force the selected-current commutator to vanish in a substantial symmetric-matrix Jordan comparison class. They do not force the selected charge matrix to be proportional to multiplication by the extracted scalar diagonal: an explicit positive covariant finite model violates that stronger statement. Neither comparison is a complete CFT hierarchy. The general selected-current remainder remains unresolved.

The [entry](../ENTRY.md), [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md), and [input guide](../input/README.md) fix the exploration. The CFT input is the finite action and mixed commutator established in [the bilinear charge note](bilinear-charge-action.md). No Jordan identity, scalar algebra unit, faithfulness of internal-current action, or mixed free four-point data is assumed.

## Finite input and covariance

Write \(V=\mathcal S_2\) for the real dimension-two scalar-primary space in four dimensions. Its positive two-point form and symmetric cubic tensor define

\[
\langle m(A,B),C\rangle=C_{ABC},
\qquad L_A B=m(A,B).
\tag{1}
\]

Thus \(m\) is commutative and metrized, meaning that the displayed trilinear form is symmetric. Every \(L_A\) is self-adjoint.

Let \(W\) be the finite real space of conserved spin-two primaries, with its positive two-point form. Its dilation charges give self-adjoint operators \(S_T\) on \(V\). Rescale the spin-two OPE projection map once by the universal scalar-current flux factor, and denote that normalized map by \(t\), so that

\[
\langle t(A,B),T\rangle_W
=\langle A,S_T B\rangle_V.
\tag{2}
\]

This convention keeps an inessential universal constant out of the finite algebra. The physical spin-two block normalization can be restored by the same fixed factor.

The earlier result says that

\[
[S_T,L_A]\in\operatorname{Der}(m)\cap\mathfrak{so}(V),
\qquad
q_{R_T(A)}|_V=\omega_3[S_T,L_A],
\quad \omega_3=2\pi^2.
\tag{3}
\]

There is another unconditional finite identity. An internal conserved-current charge \(q\) commutes with the geometric conformal action. It therefore preserves \(W\), where it acts skewly by radial adjointness. Its Ward identity on the three-point function \(TAB\) gives

\[
\boxed{\qquad [q,S_T]=S_{qT}.\qquad}
\tag{4}
\]

Equivalently, the map \(t\) is equivariant:

\[
q\,t(A,B)=t(qA,B)+t(A,qB).
\tag{5}
\]

These statements concern the genuine current action on both finite spaces. Assigning derivations on \(V\) while keeping \(W\) inert need not respect the CFT Ward identities.

For a normalized selected scalar \(J\), put

\[
v=m(J,J),\qquad T_J=t(J,J).
\tag{6}
\]

The exact selected four-point kernel fixes the norms of these two projections, in the chosen normalization. In particular \(\|v\|^2=8/N\). It does not by itself fix the positive operator-valued map \(T\mapsto S_T\).

## Orthogonal decomposition

Positivity already gives a useful structural reduction without any Jordan identity:

\[
\boxed{\qquad
V=V_1\perp\cdots\perp V_k\perp Z,
\qquad m(V_i,V_j)=0\ (i\ne j),\quad m(Z,V)=0.
\qquad}
\tag{7}
\]

Each \(V_i\) is a nonzero simple commutative metrized algebra; \(Z\) is the annihilator. Here “simple” refers only to ideals of the finite product \(m\), not to a CFT sector or to its complete OPE.

For the proof, the orthogonal complement of any ideal \(I\) is again an ideal:
\(\langle xy,z\rangle=\langle y,xz\rangle=0\) for \(y\in I^\perp,z\in I\). Products between the two ideals lie in their zero intersection. Repeated finite-dimensional splitting gives (7). Each nonzero simple summand satisfies \(V_i^2=V_i\); zero-product summands combine into \(Z\).

Every derivation preserves each \(V_i\) and \(Z\). Indeed, for \(x,y\in V_i\), the component of \(q(xy)=(qx)y+x(qy)\) in any other ideal vanishes, and \(V_i^2=V_i\). The annihilator is preserved by the same product identity.

Every charge matrix \(S_T\) also preserves this decomposition. For \(x,y\in V_i\), the component outside \(V_i\) of \([S_T,L_x]y\) is the corresponding component of \(S_T(xy)\). Since this commutator is a derivation, that component vanishes. Again \(V_i^2=V_i\) proves the claim; self-adjointness excludes the reverse off-diagonal blocks.

Consequently the finite identities prevent charge mixing between distinct nonzero cubic ideals or between such an ideal and \(Z\). They impose no restriction on \(S_T|_Z\) through (3), since all multiplication operators vanish there. Calling \(Z\) a generalized-free sector would require further correlator information.

On a simple summand with no nonzero derivations, each \(S_T\) is scalar. Indeed, it then commutes with all \(L_A\); its orthogonal eigenspaces are ideals, so simplicity permits only one eigenvalue.

There is also a short conditional identification when a summand has an algebra unit \(e\):

\[
\boxed{\qquad S_T=L_{S_Te}.\qquad}
\tag{8}
\]

Every derivation annihilates \(e\). Applying \([S_T,L_A]\) to \(e\) therefore gives \(S_TA=L_A(S_Te)\). The element \(e\), if it exists, is a dimension-two scalar-algebra unit, not the dimension-zero vacuum field. Its existence is not one of the weak axioms.

## Covariant matrix-Jordan theorem

The following is a genuine finite theorem, conditional on a specific scalar algebra. Suppose

\[
V=\operatorname{Sym}_n(\mathbb R),\qquad
m(A,B)=A\circ B=\frac12(AB+BA),\qquad
\langle A,B\rangle=\operatorname{tr}(AB).
\tag{9}
\]

Let \(W\) be any positive finite space and let \(f:W\to V\) be linear. Define

\[
S_T=L_{fT},\qquad t(A,B)=f^*(A\circ B).
\tag{10}
\]

These are the most general charge matrices allowed by (8), since the scalar algebra in (9) is unital. Assume the covariance (4) for every derivation generated by (3), with a skew action on \(W\). Then, for every \(J\in V\),

\[
\boxed{\qquad
[S_{t(J,J)},L_J]=0.
\qquad}
\tag{11}
\]

Here is a direct proof. Put \(G=ff^*\), a positive self-adjoint operator on \(V\). For \(X=fT\), the generated derivation has the form

\[
q=[L_X,L_A],\qquad qB=\frac14[[X,A],B].
\tag{12}
\]

Covariance says \(qf=fq_W\), with \(q_W\) skew. Taking its adjoint gives \(qG=Gq\). It also makes \(\operatorname{im}f\) invariant under all these derivations.

If \(\operatorname{im}f\) consists of scalar matrices, every selected charge commutes with \(L_J\) immediately. Otherwise choose a noncentral \(X\in\operatorname{im}f\) and diagonalize it. Some eigenvalues \(x_i,x_j\) differ. Take \(A=E_{ij}+E_{ji}\). Then \(qX\) is a nonzero multiple of \(E_{ij}+E_{ji}\), so this off-diagonal matrix belongs to \(\operatorname{im}f\). Its commutators with arbitrary symmetric matrices generate the elementary skew matrices involving \(i\) or \(j\); their Lie brackets generate all of \(\mathfrak{so}(n)\).

Thus \(G\) commutes with conjugation by \(SO(n)\). The scalar and traceless symmetric subspaces are inequivalent irreducible real representations; a self-adjoint commuting operator has the form

\[
G=aP_{\mathrm{tf}}+bP_{\mathrm{sc}},
\qquad a,b\geq0.
\tag{13}
\]

For \(n=2\), the traceless space is the ordinary real rotation representation of twice the angle, and the same self-adjoint conclusion follows directly. The case \(n=1\) is central.

The matrix labeling the selected charge is consequently

\[
f(t(J,J))=G(J^2)
=aJ^2+\frac{b-a}{n}\operatorname{tr}(J^2)I.
\tag{14}
\]

It commutes with \(J\) as a matrix. Equation (12) proves (11).

This theorem explains why an attempted positive countermodel with a fixed noncentral spin-two direction is misleading if that direction is declared inert under internal charges: covariance moves it and enlarges the current space. It does not prove that an arbitrary CFT scalar algebra is (9). Even if (11) were established in an actual CFT, (3) would only make \(R_{T_J}(J)\) act trivially on \(V\). Concluding that the current field itself vanishes still requires faithfulness on this space or another mixed identity.

## Positive comparison against proportionality

The stronger proposed identification

\[
S_{T_J}\ \text{is proportional to}\ L_v
\tag{15}
\]

already fails in the positive covariant class (9)–(10).

Take \(n=2\), \(W=V\) with the same trace metric, and

\[
f=P_{\mathrm{tf}}+2P_{\mathrm{sc}},
\qquad
J=\frac1{\sqrt5}
\begin{pmatrix}1&0\\0&2\end{pmatrix}.
\tag{16}
\]

All internal derivations act on \(W\) by the same conjugation as on \(V\), so (4) holds. Equations (3) hold because commutators of Jordan multiplication operators are skew derivations. More explicitly one may take the conserved-vector comparison space to be \(\mathfrak{so}(2)\) with its positive form \(-\operatorname{tr}(CD)\), action \(q_C B=[C,B]\), and
\(R_T(A)=\tfrac{\omega_3}{4}[fT,A]\), which realizes the normalization in (3).

The selected quantities are

\[
v=J^2=
\begin{pmatrix}1/5&0\\0&4/5\end{pmatrix},\qquad
T_J=fv=
\begin{pmatrix}7/10&0\\0&13/10\end{pmatrix},
\]

\[
fT_J=Gv=
\begin{pmatrix}17/10&0\\0&23/10\end{pmatrix}.
\tag{17}
\]

Thus \(S_{T_J}=L_{Gv}\) is not proportional to \(L_v\). Its action on \(J\) is also not proportional to \(L_vJ=J^3\). Nevertheless \([S_{T_J},L_J]=0\), and the displayed faithful comparison current has \(R_{T_J}(J)=0\).

The selected scalar norm is \(\|v\|^2=17/25\), corresponding to \(N=200/17\), and
\[
C_{JJJ}=\frac9{5\sqrt5},
\qquad C_{JJJ}^2=\frac{81}{125}<\frac{17}{25}.
\]
The selected current norm is \(\|T_J\|^2=109/50\). Replacing \(f\) by a positive scalar multiple adjusts this norm to any prescribed positive ratio to \(\|v\|^2\), including the ratio fixed by the physical selected spin-two block normalization. It preserves every finite identity above and does not restore (15).

This is a comparison of positive finite OPE-coefficient spaces and the derived charge identities. It shows that the selected scalar and spin-two norm data, even with the finite Ward covariance, do not establish (15). It is **not** a complete mixed four-point system or a CFT counterexample. No unspecified current-current OPE, higher-spin action, or all-point charge hierarchy is claimed.

For contrast, dropping covariance would even permit failure of (11). In (9) take \(n=2\), \(W=\mathbb R\), \(S_T=T L_X\), \(X=\operatorname{diag}(1,0)\), and \(t(A,B)=\operatorname{tr}(X(A\circ B))\). With \(J=\bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)\), one has \(t(J,J)=2\) and
\[
[S_{t(J,J)},L_J]X
=-\frac12\begin{pmatrix}0&1\\1&0\end{pmatrix}\ne0.
\]
This last example is excluded by (4): a skew action on one-dimensional \(W\) is zero, whereas the generated derivations move \(X\). It is included only to make the role of the additional CFT Ward identity explicit.

## Specific mixed four-point target

There is an exact finite criterion for the missing proportionality statement. In the convention (2), for any proposed constant \(\gamma\),

\[
\boxed{
S_{t(J,J)}=\gamma L_{m(J,J)}
\quad\Longleftrightarrow\quad
\langle t(J,J),t(A,B)\rangle_W
=\gamma\langle m(J,J),m(A,B)\rangle_V
\quad\text{for all }A,B\in V.
}
\tag{18}
\]

The two sides on the right are respectively the spin-two and scalar primary-channel coefficient pairings in the mixed four-point function \(JJAB\), with fixed known conformal normalizations. Thus (18) is a concrete mixed four-point coefficient identity to prove or test. The selected \(JJJJ\) gives only its \(A=B=J\) instance, fixing a norm ratio. The positive comparison (16)–(17) can satisfy that one instance after rescaling \(f\) while failing the full matrix identity.

Within the matrix class, a stronger family of selected data would suffice: if the same ratio \(\gamma\) obeyed
\[
\|t(A,A)\|^2=\gamma\|m(A,A)\|^2
\quad\text{for every }A\in V,
\tag{19}
\]
then \(\langle A^2,(G-\gamma I)A^2\rangle=0\) for every symmetric \(A\). Every positive definite symmetric matrix is a square, so this quadratic polynomial vanishes on an open set and hence everywhere. Self-adjointness gives \(G=\gamma I\), which proves (18) for all \(J,A,B\). The locked hypothesis supplies the exact bilinear kernel for one chosen \(J\), not for all its scalar linear combinations.

The unconditional progress is (4)–(8); the matrix theorem (11), comparison (16)–(17), and mixed target (18) identify what additional algebraic information would be effective. No proof of \(R_{T_J}(J)=0\) in the general weak-CFT class, nor of higher-point reflection positivity, is obtained.
