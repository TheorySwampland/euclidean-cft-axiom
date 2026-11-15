# Finite-rank negative defects are vacuum components

Status: a conditional restriction on counterexample mechanisms, obtained on 2026-11-15; not independently reviewed. A finite-rank negative residual kernel, after identifying all one-field probe coefficients with Hilbert vectors, can only carry the trivial connected conformal representation. Analyticity and the conformal Ward identities of the residual kernel are derived from those assumptions. Thus the rank-one defect of the static common algebra cannot be shifted to a positive dimension while retaining conformal covariance. An additional vacuum component is not excluded, and the fixed CFT proposition remains unresolved.

## Exact hypothesis

Use the established positive one-field Hilbert space \(\mathcal H\), its finite-energy domain \(\mathcal D\), and its positive radial Hamiltonian \(D\). Work with words inside the unit radial ball and radial reflection. This is conformally equivalent to the half-space formulation of the fixed problem. Include local primary/descendant states at the origin, interpreted against their reflected probes at infinity as permitted by the source.

Let \(\mathcal W\) be a family of finite words containing the local states and closed under the finite differential actions of the conformal generators. For the six-point application it suffices to take words of length at most three, with arbitrary labels and descendants. Finite linear combinations are understood. Denote the actual reflected kernel by \(B(W',W)\).

Make the following two additional hypotheses on this family:

1. For every \(W\), its canonical one-field coefficients are square summable. Thus there is \(q_W\in\mathcal H\) such that

    \[
    \langle a,q_W\rangle=B(a,W),\qquad a\in\mathcal D.
    \tag{1}
    \]

2. The residual kernel

    \[
    J(W',W)=\langle q_{W'},q_W\rangle-B(W',W)
    \tag{2}
    \]

    is positive semidefinite and has finite rank \(r\).

These conditions are not consequences established for a general weak CFT. They hold in [the static canonical model](canonical-algebra-model.md), with \(r=1\). The positivity sign in (2) is substantive: the statement does not cover a residual form with both positive and negative directions or an infinite-rank residual form. It also does not cover nonsquare-summable word coefficients.

**Theorem.** Under (1)–(2), there is a minimal feature map \(f_W\in\mathbb C^r\) with

\[
B(W',W)=\langle q_{W'},q_W\rangle-\langle f_{W'},f_W\rangle.
\tag{3}
\]

Both feature maps are locally real analytic in the insertion coordinates. The conformal generators induced on \(\mathbb C^r\) satisfy

\[
D_f=P_{f,\mu}=K_{f,\mu}=M_{f,\mu\nu}=0.
\tag{4}
\]

In particular, for a homogeneous field tuple with total dimension \(\sigma\), the normalized radial contraction

\[
W(r)=r^\sigma\varphi_1(rx_1)\cdots\varphi_n(rx_n)
\tag{5}
\]

obeys

\[
q_{W(r)}=r^Dq_W,\qquad f_{W(r)}=f_W.
\tag{6}
\]

The second equality is the restriction absent from an abstract semigroup construction. The residual component has radial energy zero, regardless of whether its first nonzero word contains three or more fields.

## Analyticity from the finite negative index

Factor the positive finite-rank kernel \(J\) to obtain a minimal map \(f_W\) spanning \(\mathbb C^r\); no regularity of this initial factorization is assumed. Set

\[
v_W=(q_W,f_W)\in\mathcal K:=\mathcal H\oplus\mathbb C^r,
\qquad
[ (u,a),(v,b) ]=\langle u,v\rangle-\langle a,b\rangle.
\tag{7}
\]

The actual kernel is \([v_{W'},v_W]=B(W',W)\).

For \(a\in\mathcal D\), equation (1) gives \(q_a=a\). Hence \(J(a,a)=0\), and positivity of \(J\) gives \(f_a=0\). The closure of the span of these local vectors contains \(\mathcal H\oplus0\). Minimality of \(f\) then shows that the span of all \(v_W\) is dense in \(\mathcal K\): subtract approximating local vectors from finitely many \(v_W\) whose \(f_W\)'s span \(\mathbb C^r\).

Choose finite linear combinations of words \(R_1,\ldots,R_r\) such that their vectors are sufficiently close to a basis of \(0\oplus\mathbb C^r\). Their Gram matrix

\[
G_{ij}=B(R_i,R_j)
\tag{8}
\]

is strictly negative definite. Their span \(\mathcal N\) is a maximal negative subspace of \(\mathcal K\). Its indefinite orthogonal complement \(\mathcal N^{[\perp]}\) is uniformly positive; the resulting fundamental Hilbert norm is equivalent to the original norm on \(\mathcal H\oplus\mathbb C^r\). This also proves that the negative index of the actual finite-word kernel is exactly \(r\), rather than only at most \(r\).

The projection kernel onto \(\mathcal N\) is

\[
B_{\mathcal N}(W',W)
=B(W',R)G^{-1}B(R,W).
\tag{9}
\]

Every entry on the right is an actual correlator against a fixed finite sum of words, so it is real analytic in the variable insertion coordinates. The complementary kernel

\[
B_+(W',W)=B(W',W)-B_{\mathcal N}(W',W)
\tag{10}
\]

is positive semidefinite and jointly real analytic. A feature map of a jointly real-analytic positive kernel is strongly real analytic: its derivative vectors and their convergent local Taylor series follow from the finite-jet Gram bounds, as in [the analytic-kernel argument](analytic-route.md). Apply this to the \(\mathcal N^{[\perp]}\) projection of \(v_W\). Its \(\mathcal N\) projection has the explicitly analytic coordinates \(G^{-1}B(R,W)\). The full map \(v_W\), and hence each of \(q_W,f_W\), is therefore strongly real analytic.

This step matters because pointwise square summability of separately analytic scalar coefficients would not by itself supply Hilbert-valued analyticity. Here the finite-rank sign condition and the analytic actual kernel provide the missing control.

## Conformal action on the residual space

For a conformal generator \(X\), let \(\mathscr X W\) denote its usual finite differential action on the insertion coordinates and tensor components. The radial Ward identities pair \(D\) with itself and \(P_\mu\) with \(K_\mu\). For example, using (1),

\[
\langle a,\mathscr P_\mu q_W\rangle
=B(a,\mathscr P_\mu W)
=B(K_\mu a,W)
=\langle K_\mu a,q_W\rangle,
\qquad a\in\mathcal D.
\tag{11}
\]

The coordinate derivative on the left is an actual Hilbert vector by the preceding section. Thus the matrix coefficients on the right identify \(q_W\) with an element of the maximal domain of \(P_\mu\), and

\[
P_\mu q_W=\mathscr P_\mu q_W.
\tag{12}
\]

There is no extension ambiguity in this particular generator statement. On the direct sum of positive conformal modules, \(P_\mu\) raises energy by one and \(K_\mu\) lowers it by one. If the formal image lies in \(\mathcal H\), finite-energy truncations converge in the graph norm: the corresponding output truncations differ only by the shifted energy cutoff. Consequently the maximal matrix operator is the closure of its finite-energy restriction. The same argument applies to \(D\), rotations, and \(K_\mu\). Iterated coordinate derivatives give the required common domains for the finite Ward calculations.

It follows that the positive kernel \(\langle q_{W'},q_W\rangle\) satisfies the radial Ward identities. Subtracting the actual kernel shows that \(J\) does too.

Define on the spanning feature vectors

\[
X_f f_W=\mathscr X f_W.
\tag{13}
\]

This is well defined. If \(\sum_i c_i f_{W_i}=0\), pair \(\sum_i c_i\mathscr Xf_{W_i}\) with any \(f_V\), move the generator to \(V\) by the Ward identity, and obtain zero. Since the \(f_V\)'s span \(\mathbb C^r\), the differentiated linear combination vanishes. The induced matrices satisfy the conformal algebra, because the insertion differential actions do, with the state-action convention, and

\[
D_f^*=D_f,\qquad P_{f,\mu}^*=K_{f,\mu}.
\tag{14}
\]

In particular,

\[
[D_f,P_{f,\mu}]=P_{f,\mu},\qquad
[D_f,K_{f,\mu}]=-K_{f,\mu},\qquad
[K_{f,\mu},P_{f,\nu}]
=2\delta_{\mu\nu}D_f-2M_{f,\mu\nu}.
\tag{15}
\]

No global Lorentzian reconstruction or integrated conformal-group representation is used.

## Finite-dimensional positivity forces triviality

Let \(h_{\max}\) and \(h_{\min}\) be the largest and smallest eigenvalues of the Hermitian matrix \(D_f\). On a highest-energy vector \(v\), every \(P_{f,\mu}\) vanishes, since it would raise the energy by one. Hence, for any fixed \(\mu\),

\[
2h_{\max}\|v\|^2
=\langle v,[K_{f,\mu},P_{f,\mu}]v\rangle
=-\|K_{f,\mu}v\|^2\leq0.
\tag{16}
\]

Likewise every \(K_{f,\mu}\) annihilates a lowest-energy vector \(u\), so

\[
2h_{\min}\|u\|^2=\|P_{f,\mu}u\|^2\geq0.
\tag{17}
\]

Thus \(0\leq h_{\min}\leq h_{\max}\leq0\), and \(D_f=0\). The first two commutators in (15) then give \(P_f=K_f=0\), and the last gives \(M_f=0\). This proves (4). Notice that no separate lower bound on the residual energy was needed.

The feature functions therefore obey the vacuum conformal Ward equations. Equation (6) follows by integrating the dilation equation locally and then along the positive contraction interval. For three scalar primaries with dimensions \(\Delta_a,\Delta_b,\Delta_c\), each component has the form

\[
f_{abc,\alpha}(x_1,x_2,x_3)
=\frac{t_{abc,\alpha}}
{|x_{12}|^{\Delta_a+\Delta_b-\Delta_c}
 |x_{13}|^{\Delta_a+\Delta_c-\Delta_b}
 |x_{23}|^{\Delta_b+\Delta_c-\Delta_a}}.
\tag{18}
\]

The constants \(t_{abc,\alpha}\) need not equal the actual vacuum three-point coefficients. For spinning fields the corresponding statement uses the allowed three-point tensor structures. The claim concerns the connected conformal action; it does not add an assumption about disconnected parity transformations.

## Radial concentration of the negative component

Let \(P_0\) be the projection onto the actual dimension-zero local-field space. It is finite dimensional by the source's local finiteness. Thus \(a_0=P_0q_W\) is an allowed finite local-field state. Define

\[
\widetilde W(r)=W(r)-a_0.
\tag{19}
\]

Its one-field vector and residual vector are

\[
q_{\widetilde W(r)}=r^D(1-P_0)q_W,
\qquad
f_{\widetilde W(r)}=f_W.
\tag{20}
\]

There is a positive gap \(\varepsilon\) above the actual zero-energy space. In particular, the positive conformal modules in \(d\geq3\) have the usual nonzero-primary gap, and local finiteness is also enough to exclude accumulation at zero. Therefore

\[
\|q_{\widetilde W(r)}\|
\leq r^\varepsilon\|(1-P_0)q_W\|,
\]

whereas

\[
\boxed{
\lim_{r\downarrow0}B(\widetilde W(r),\widetilde W(r))
=-\|f_W\|^2.
}
\tag{21}
\]

If \(f_W\ne0\), these are negative finite-word tests for all sufficiently small \(r\), even though every normalized one-field pairing tends to zero uniformly. More generally, the mixed limit is

\[
\lim_{r,s\downarrow0}B(W'(s),W(r))
=\langle P_0q_{W'},P_0q_W\rangle
-\langle f_{W'},f_W\rangle.
\tag{22}
\]

The finite-rank defect is consequently an extra vacuum component in this indefinite completion. It is not an additional registered primary: the proof does not justify inserting this cluster limit as a field in the source's OPE system. Calling it a local field and invoking local two-point positivity would assume precisely a missing completion statement.

If the actual hierarchy were known to have radial clustering onto its registered dimension-zero states for every word in \(\mathcal W\), equation (22) would force \(J=0\). That clustering statement is not one of the fixed assumptions and has not been derived here from pointwise single-pair OPE convergence. The limit in (22) scales an entire multi-insertion word, so the usual one-pair identity-dominance argument does not establish it.

## Consequence and boundary

On any already proved positive mixed family containing the local states, \(f_W=0\). To see this, subtract finite local vectors approaching \(q_W\) in (3). Positivity gives \(B(W,W)\geq\|q_W\|^2\), while (3) gives the opposite inequality. In particular, [pair-cover positivity](pair-cover-positivity.md) forces \(t_{abc,\alpha}=0\) whenever at least one pair in that triple has separated accessible energies. A nonzero triple defect must still obey the previously derived three-channel fractional-spectrum restriction.

The [static canonical model](canonical-algebra-model.md) has exactly this vacuum form: its rank-one feature is a constant in position, and all its formal fields have dimension zero. The theorem does not exclude that model or supply its missing locally finite conformal lift. It does show that a lift preserving the finite-rank negative residual cannot assign the residual a positive conformal dimension.

This differs from the abstract [semigroup shift](semigroup-seed.md), where multiplying a negative residual by \(e^{-\mu t}\) makes it decay without changing its sign. A finite-dimensional positive feature space with \(D_f=\mu I\), \(\mu>0\), cannot also have the conformal adjoints and commutators (14)–(15). Thus the abstract clustering example remains valid, but its shifted defect does not meet this additional conformal constraint.

The unrestricted question remains wider. It is not known that every higher word has square-summable one-field coefficients, that its residual kernel has one sign, or that the residual has finite rank. Even within (1)–(2), the extra vacuum component has not been excluded by the exact axioms. The useful next alternatives are therefore a direct control of simultaneous cluster limits, a proof that the field domain contains the resulting finite vacuum space, or a conformal construction with a genuinely infinite residual component.
