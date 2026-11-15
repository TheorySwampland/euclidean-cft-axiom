# Triple-channel boundary

Status: exact finite-cutoff identities and an operator-boundary bookkeeping result, recorded 2026-11-15; not independently reviewed. The three channels considered here are the actual pairings \(AB\mid C\), \(AC\mid B\), and \(BC\mid A\) of one triple. The identities obtained do not force their common possible boundary defect to vanish. They do not prove that the full weak-CFT axioms permit such a defect, and they do not settle [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md).

The authority remains [the input guide](../input/README.md). The relevant established ingredients are the low-point Hilbert space, [finite-output pair estimates](pair-domain.md), [source and low-point spectator differentiation](descendant-convergence.md), and the distinction between a maximal operator domain and its boundary condition in [the extension note](pair-operator-extension.md). This note keeps actual CFT geometry separate from a useful position-independent algebraic specialization.

The later [canonical algebra model](canonical-algebra-model.md) realizes a common rank-one negative component in the position-independent specialization, using one associative ambient product and absolute canonical pair expansions at every order. It is stronger than independently cloned channel data, but its zero-dimensional conformal realization has infinite multiplicity and is not an admissible CFT counterexample.

## Actual channel and cutoff

Let \(W=A(x_A)B(x_B)C(x_C)\) be an ordinary triple in the negative half-space. On an open region where the three chosen pair OPEs are allowed, write

\[
V_p^{N}(W)=\sum_{i\in I_p(N)}a_{p,i}(W)T_{p,i}(W),
\qquad p\in\{AB\mid C,AC\mid B,BC\mid A\}.
\tag{1}
\]

Here \(T_{AB\mid C,i}=|\mathcal O_i^{\rm desc}(z_{AB})C(x_C)\rangle\), with analogous definitions for the other channels. Each cutoff retains finitely many complete primary-and-level groups. Finite tensor/component contractions may be resolved inside a retained group. All \(V_p^N\) belong to the same already established Hilbert space \(\mathcal H\) of words of length at most two.

The centers \(z_{AB},z_{AC},z_{BC}\), local radial bases, and source cutoffs need not agree. In particular, no equality between their finite-energy projectors is assumed. All position dependence, adjoints, spin factors, and conformal transport belong to the displayed channel data. A single constant multiplication tensor is not substituted for these data.

For a fixed ordinary one-insertion probe \(Q\), set

\[
h_Q(W)=B(Q,W),\qquad
r_{p,N}(Q;W)=h_Q(W)-\langle Q,V_p^N(W)\rangle.
\tag{2}
\]

The same four-point function supplies \(h_Q\) in all three channels. The literal single-pair OPE gives an absolutely convergent grouped tail for each \(r_{p,N}\), tending to zero. A finite descendant probe has the same conclusion by the low-point spectator result. Therefore the exact finite-cutoff crossing identity is

\[
\boxed{
\langle Q,V_p^N-V_q^M\rangle
=r_{q,M}(Q;W)-r_{p,N}(Q;W).
}
\tag{3}
\]

Every term on the right is a tail of an actual four-point expansion with the common three-point data. Equation (3) is not an identification of independently supplied channel limits.

For a fixed finite-rank output projection \(R_L\) onto homogeneous states, define the finite vector

\[
h_L(W)=\sum_{E_\alpha\le L}h_{e_\alpha}(W)e_\alpha.
\]

Equation (3), applied to these finitely many probes, proves

\[
R_LV_p^N\longrightarrow h_L(W)
\quad\text{in norm for each fixed }L.
\tag{4}
\]

The sharper estimates of the pair-domain note quantify this convergence in a channel's annular coordinates. The finite-dimensional conclusion (4) needs no uniformity in the outgoing cutoff. It does not show that \(h_L\) is bounded as \(L\to\infty\), nor that the original \(V_p^N\) are bounded.

With independently chosen cutoffs in the three channels, their differences satisfy the vector identity

\[
(V_p^N-V_q^M)+(V_q^M-V_r^K)+(V_r^K-V_p^N)=0.
\tag{5}
\]

Thus the cyclic identity supplied by comparing these channels is an identity of **differences**. Its validity does not use a limit. Taking any justified scalar limit preserves that fact; it cannot turn (5) into a sum of three unsigned vertex defects.

## Four-point recontraction before a limit

There is a second exact identity which makes more use of the shared field data. Let \(W'\) and \(W\) be two triples, with channels \(p\) and \(q\). Write \(S_p\) for the uncontracted field of the first channel and \(S_q\) for that of the second. The finite mixed Gram entry is

\[
\begin{aligned}
\langle V_p^N(W'),V_q^M(W)\rangle
=\sum_{i\in I_p(N)}\sum_{j\in I_q(M)}
\overline{a_{p,i}(W')}a_{q,j}(W)\,
G_4\bigl(S_p^\dagger(\theta x'_p),
\mathcal O_i^\dagger(\theta z'_p),
\mathcal O_j(z_q),S_q(x_q)\bigr).
\end{aligned}
\tag{6}
\]

The indicated output fields include their finite derivatives and prescribed reflected tensor factors. Suppose the pair \(S_p^\dagger(\theta x'_p),S_q(x_q)\) has an admissible OPE ball avoiding the two remaining output centers. Its OPE coefficients are independent of \(i,j\). Denote their primary-and-level group by \(\kappa\), and let

\[
F_{pq,\kappa}^{N,M}
=\sum_{i,j}\overline{a_{p,i}}a_{q,j}
\bigl[\text{the \(\kappa\)-group of the above OPE, contracted with }
G_3(\mathcal O_i^\dagger,\mathcal O_\kappa,\mathcal O_j)\bigr].
\tag{7}
\]

Then four-point crossing gives

\[
\boxed{
\langle V_p^N(W'),V_q^M(W)\rangle
=\sum_\kappa F_{pq,\kappa}^{N,M},
\qquad
\sum_\kappa|F_{pq,\kappa}^{N,M}|<\infty.
}
\tag{8}
\]

This is a genuine recontraction of different pair channels. The three-point function in (7) and the spectator-pair coefficient come from the same complete CFT tensor data. No common geometry for all three spectator-pair OPEs is asserted; (8) applies whenever its stated pair ball is admissible.

There is no hidden double-limit interchange in (8). At fixed \(N,M\), the \(i,j\) sum is finite. Each entry has an absolutely convergent four-point OPE, including its finite descendant spectators by the low-point differentiation theorem. The triangle inequality therefore bounds the sum of absolute values in (8) by a finite sum of the corresponding entrywise absolute sums. This proves the interchange with the finite source cutoffs only.

The diagonal version of (8) includes the familiar \(S_p^\dagger S_p\) identity-channel term. The crossed versions instead have spectator pairs such as \(C^\dagger B\), \(B^\dagger A\), and \(A^\dagger C\). Cyclicity of the common three-point data relates the entries inside each expression after its prescribed coordinate transport. It does not make these three distinct pair OPEs an alternating sum. No cutoff-independent bound on the absolute sum in (8) follows from the finite-sum argument.

Consequently, sending \(N,M\to\infty\) inside (8) is exactly a further assertion. For each fixed exchanged \(\kappa\), the increasing finite source combinations in (7) are again probes whose Hilbert norm or operator graph norm may grow. The fact that all their individual entries are actual three- and four-point functions does not by itself control this growth.

## Shared cyclic tensor specialization

The following algebraic calculation isolates the sign of the proposed cyclic relation. It is useful because it imposes one genuinely common tensor and all its quadratic crossing relations. It is not a replacement of a position-dependent CFT intertwiner by a constant product.

Let \(H\) be a real Hilbert space with an orthonormal basis, and let \(\mathcal D\) be its finite span. Suppose a symmetric tensor defines

\[
m(a,b)\in H,\qquad
\langle c,m(a,b)\rangle=C(a,b,c)=C(a,c,b)
\quad(a,b,c\in\mathcal D),
\tag{9}
\]

where \(C\) is fully symmetric, and assume every four-field crossing identity

\[
\langle m(a,b),m(c,d)\rangle
=\langle m(a,c),m(b,d)\rangle
=\langle m(a,d),m(b,c)\rangle.
\tag{10}
\]

These are convergent Hilbert pairings, so their basis sums converge absolutely by Cauchy–Schwarz. For a finite basis projection \(P_N\), put \(Q_N=1-P_N\) and \(m_N=P_Nm\). If \(a,b,c,d\in P_NH\), cyclicity of (9) gives

\[
\begin{aligned}
\langle d,m_N(m_N(a,b),c)\rangle
&=\langle P_Nm(a,b),P_Nm(c,d)\rangle.
\end{aligned}
\tag{11}
\]

Using (10), subtract the \(AC\mid B\) version. The exact cutoff associator is

\[
\begin{aligned}
&\langle d,m_N(m_N(a,b),c)-m_N(m_N(a,c),b)\rangle\\
&\quad=-\langle Q_Nm(a,b),Q_Nm(c,d)\rangle
+\langle Q_Nm(a,c),Q_Nm(b,d)\rangle.
\end{aligned}
\tag{12}
\]

This identity explicitly uses both the shared cyclic tensor and all-field four-point crossing. It expresses the finite-cutoff associator as a difference of pair-state tails. For fixed \(a,b,c,d\), its right side tends to zero because each of the four pair states is a fixed Hilbert vector. No infinite sum is rearranged.

Define the three-channel associator

\[
\mathcal A_N(a,b,c)
=m_N(m_N(a,b),c)-m_N(m_N(b,c),a).
\tag{13}
\]

Then commutativity alone gives

\[
\mathcal A_N(a,b,c)+\mathcal A_N(b,c,a)
+\mathcal A_N(c,a,b)=0.
\tag{14}
\]

Equations (12) and (14) are compatible: the tail terms also cancel by successive subtraction. Crucially, (14) is not

\[
m_N(m_N(a,b),c)+m_N(m_N(b,c),a)
+m_N(m_N(c,a),b)=0.
\]

The latter statement is false even for ordinary finite-dimensional commutative associative algebras.

The unresolved limit becomes concrete if the fourth test \(d=d_N\) is an increasing finite approximation to a triple. From (12), one only obtains

\[
\begin{aligned}
|\langle d_N,\text{channel difference}\rangle|
\le{}&\|Q_Nm(a,b)\|\,\|Q_Nm(c,d_N)\|\\
&+\|Q_Nm(a,c)\|\,\|Q_Nm(b,d_N)\|.
\end{aligned}
\tag{15}
\]

The first factor in each product tends to zero. The second is a different pair-state tail at every \(N\); neither (9) nor the pointwise limit for a fixed label bounds it uniformly. Thus (12) pinpoints the required estimate rather than proving it. A proof that the products in (15) vanish would be an additional result, not an application of the fixed-label four-point identity.

## Boundary cochain and orientation

One can state the same issue without assuming that all point fields are symmetric operators on one chosen radial slice. For each channel let

\[
T_p:\mathcal D_p\subset H_p\longrightarrow H,
\qquad
R_p:\mathcal E\subset H\longrightarrow H_p
\]

be a densely defined formal adjoint pair, so \(\langle T_pu,v\rangle=\langle u,R_pv\rangle\) on the two finite cores. The maps include the actual annular and coordinate transports. Put \(T_{p,\max}=R_p^*\). For

\[
x_p\in\operatorname{Dom}R_p^*,
\qquad y\in\operatorname{Dom}T_p^*,
\]

define

\[
\beta_p(x_p,y)=
\langle R_p^*x_p,y\rangle-\langle x_p,T_p^*y\rangle.
\tag{16}
\]

For a symmetric field this reduces to the Green form of the extension note. If \(P_{p,N}\) is its source-core projection, then

\[
\lim_N\langle T_pP_{p,N}x_p,y\rangle
=\langle x_p,T_p^*y\rangle
=\langle R_p^*x_p,y\rangle-\beta_p(x_p,y).
\tag{17}
\]

The limit in (17) follows from strong convergence of \(P_{p,N}x_p\) in \(H_p\). In an orthonormal source basis its scalar series is absolutely convergent by Cauchy–Schwarz. No norm bound on \(T_pP_{p,N}x_p\) is asserted.

Now suppose the three coordinate vectors are already Hilbert vectors and four-point crossing identifies

\[
R_p^*x_p=h_W\qquad\text{for all }p.
\tag{18}
\]

Suppose also that the displayed domain conditions hold for one common outgoing probe \(y\), and that its scalar OPE pairings all have the prescribed common value \(L(W,y)\). These are explicit extra domain and identification hypotheses for the present calculation; the weak axioms have not been shown to supply them in general. Equations (17)–(18) give

\[
\boxed{
\beta_p(x_p,y)=\langle h_W,y\rangle-L(W,y)=:\delta(W,y)
\quad\text{for every }p.
}
\tag{19}
\]

Define the oriented edge cochain \(b_{pq}=\beta_p-\beta_q\). The triangle identity is

\[
b_{pq}+b_{qr}+b_{rp}=0.
\tag{20}
\]

It holds before imposing crossing, because it is a telescoping difference. Crossing sets each edge to zero. The remaining channel vector is

\[
(\beta_p,\beta_q,\beta_r)=(\delta,\delta,\delta).
\tag{21}
\]

In the permutation representation on the three pair choices, crossing removes the two-dimensional difference component and leaves the one-dimensional invariant component. The cyclic identity (20) has no action on that invariant component. An unsigned identity \(\beta_p+\beta_q+\beta_r=0\) would imply \(\delta=0\), but it is not (20) or (14). It requires an additional argument. Swapping the two arguments of an individual symmetric Green form changes its conjugate sign; changing which pair of a fixed triple is fused does not perform that swap.

This conclusion concerns the identities derived here. It does not claim that all consequences of exact conformal crossing have been exhausted. In particular, an estimate using the position dependence of the common conformal intertwiners could still kill the invariant component.

## Remaining target

The genuine three-channel calculation has two useful outputs. Equation (8) is an exact finite-cutoff recontraction through the actual shared three-point data. Equation (12) is its position-independent shared-tensor diagnostic: finite associativity defects live in explicit products of Hilbert tails. Both isolate the same issue when the probe grows with the cutoff.

A successful continuation can establish a uniform bound or a vanishing product for those growing probes, place a source and the relevant outgoing image in one compatible closed operator domain, or derive a genuinely new relation acting on the common component \((\delta,\delta,\delta)\). Equality of the three source-channel limits and the cyclic associator identity by themselves do none of these. No cloned-channel counterexample is used or claimed.
