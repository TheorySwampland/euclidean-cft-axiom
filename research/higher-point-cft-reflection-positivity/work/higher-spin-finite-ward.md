# Finite higher-spin Ward action and formal pairing

Status: two reusable steps can be carried out before constructing a global bilocal operator. First, one-field unitarity and the finite flux theorem give the exact finite action of a null-polarized higher-spin charge on a twist-two symmetric current, with all current multiplicities retained. Second, finitely many odd-derivative Ward equations force a formal endpoint series to decompose over perfect matchings. The second result is conditional on the endpoint action of the charges; that action is not determined by the selected scalar four-point function. Neither result proves a free all-point hierarchy or the fixed reflection-positivity proposition. Recorded 2026-11-15; not independently reviewed.

The [entry](../ENTRY.md) and [input guide](../input/README.md) fix the exploration and source boundary. This note uses the [finite current flux](current-charge.md), its [adjoint and covariance](charge-algebra.md), and the local harmonic coefficient of [the bilinear route](bilinear-rigidity-route.md). It does not assume a global bilocal, full reflection positivity, a unique stress tensor, or convergence of simultaneous pair expansions.

## Literature step and limitation

[Alba–Diab, Section 2](https://arxiv.org/html/1510.02535v1#S2), organizes higher-spin Ward identities using finite current action and two-point reciprocity. Its equation (2.1) is the finite pattern derived below. The theorem also assumes a unique stress tensor and clustering. Its Section 3 must eliminate an odd-current remainder and match the even-current combination before obtaining the simple endpoint action. Those are substantive steps with current multiplicities present here. [Section 4.2](https://arxiv.org/html/1510.02535v1#S4.SS2) then uses odd-derivative Ward equations to obtain pairing dependence, referring to Appendix E of [Maldacena–Zhiboedov](https://arxiv.org/abs/1112.1016). The formal algebra argument below replaces that particular passage; it does not import either classification theorem.

## Finite action on twist two

Work in \(d=4\). Let \(j_t^a(x,z)\) be a symmetric traceless conserved primary of spin \(t\geq1\), dimension \(t+2\), and multiplicity label \(a\), contracted with a complex null polarization \(z\), so \(z^2=0\). Permit \(t=0\) to mean a dimension-two scalar, with no conservation condition. Let \(Q_s^c(z)\) be the constant-tensor flux of a spin-\(s\) conserved current, contracted with \(s-1\) copies of the same \(z\). Put \(\partial_z=z\cdot\partial_x\).

The finite flux theorem gives a local output of energy \(s+t+1\). Its polarization degree is \(L=s+t-1\); because every free polarization is the same null vector, it is the symmetric traceless spin-\(L\) component. One-field unitarity implies

\[
\boxed{
Q_s^c(z)j_t^a(x,z)
=\sum_{\ell=\max(t-s+1,0)}^{s+t-1}
\sum_b A^{c;b}_{s,t,a;\ell}\,
\partial_z^{\,s+t-1-\ell}j_\ell^b(x,z).
}
\tag{1}
\]

Every multiplicity sum is finite. The lower bound will follow from the two-point Ward identity. No multiplicity-one or even-spin restriction is built into (1).

### Representation restriction

Consider any primary module contributing to the spin-\(L\), energy-\(L+2\) output. Label its \(SU(2)\times SU(2)\) representation by \((a,b)\), its dimension by \(\Delta\), and its descendant level by \(n=L+2-\Delta\). A level-\(n\) derivative carries left and right spins at most \(n/2\). Therefore a necessary condition to reach \((L/2,L/2)\) is

\[
n\geq L-2\min(a,b).
\tag{2}
\]

For \(a,b>0\), the positive conformal-module bound is \(\Delta\geq a+b+2\). Consequently

\[
n\leq L-a-b.
\tag{3}
\]

Combining (2)–(3) forces \(a=b\), saturation \(\Delta=2a+2\), and \(n=L-2a\). This is a symmetric conserved current. Its maximal-spin descendant has the unique form \(\partial_z^n j_{2a}(z)\).

For a scalar primary, a symmetric derivative of level \(n\) contains spin \(L\) only if \(n-L\) is an even nonnegative integer. Thus \(\Delta=L+2-n\) is a nonnegative even integer at most two. Dimension zero contributes only null derivatives; the remaining possibility is \(\Delta=2\).

For a nontrivial chiral tensor \((a,0)\), bosonic tensor representations have integer \(a\geq1\) and bound \(\Delta\geq a+1\). The right-spin condition requires \(n\geq L\), hence \(\Delta\leq2\). Only \((a,\Delta)=(1,2)\), the Maxwell representation, remains. Its level is \(n=L\). To turn a two-form and \(L\) derivatives into a symmetric rank-\(L\) tensor, an index of the two-form must contract with a derivative; this gives its null divergence. Leaving both two-form indices free gives zero after symmetrization. The dual two-form is eliminated by the same chiral null relation. Thus the Maxwell possibility contributes nothing. The opposite chirality is identical.

These exhaust the positive bosonic modules. Orthogonal modules cannot cancel each other's one-field components, and null decoupling makes their null relations valid in every prescribed correlator. This proves the upper range and the derivative form in (1), using only finite local states.

### Two-point reciprocity

Choose an orthogonal real basis of symmetric currents, with two-point coefficient \(N_{t,a}>0\). Their same-null-polarization two-point function is

\[
\langle j_t^a(x,z)j_t^a(0,z)\rangle
=N_{t,a}(-2)^t\frac{(z\cdot x)^{2t}}{(x^2)^{2t+2}}.
\tag{4}
\]

Its \(n\)-th \(\partial_z\) derivative multiplies the numerator and denominator by the appropriate powers with coefficient

\[
(-2)^n(2t+2)_n.
\tag{5}
\]

Apply the exact two-point charge Ward identity to \(j_t^a(x,z)\) and \(j_\ell^b(0,z)\). The two derivative orders are

\[
n_\ell=s+t-1-\ell,
\qquad n_t=s+\ell-1-t.
\tag{6}
\]

If \(n_t<0\), the reverse action cannot reach spin \(t\), while the forward differentiated two-point function is nonzero. Hence its coefficient must vanish. This yields \(\ell\geq t-s+1\). When both orders are nonnegative, the coefficients obey

\[
\boxed{
A^{c;b}_{s,t,a;\ell}
=(-1)^s2^{\ell-t}
\frac{N_{t,a}}{N_{\ell,b}}
\frac{(2t+2)_{s+\ell-1-t}}{(2\ell+2)_{s+t-1-\ell}}
A^{c;a}_{s,\ell,b;t}.
}
\tag{7}
\]

The conventions here use outward Euclidean flux without an additional factor of \(i\). Complex bases require the corresponding adjoint pairing. In particular, a nonzero coupling in one direction forces a nonzero reverse coupling. Equation (7) retains the full finite matrices; it does not replace them by one coefficient per spin.

## A concrete unresolved finite family

For a dimension-two scalar \(A\), equation (1) specializes at spin four to

\[
Q_4(z)A
=\partial_z^3 B_0
+\partial_z^2 B_1(z)
+\partial_z B_2(z)
+B_3(z),
\tag{8}
\]

where \(B_0\) is a finite dimension-two scalar combination and \(B_\ell\) is a finite conserved spin-\(\ell\) combination for \(\ell=1,2,3\). This is an exact weak-axiom identity, not a proposed ansatz. It extends the known scalar-plus-vector form of the spin-two action.

The Ward identity on three identical scalars cannot determine the odd-current terms in (8): \(\langle B_1AA\rangle=\langle B_3AA\rangle=0\) by exchange symmetry. Those terms are therefore invisible in that particular three-point Ward equation. The selected \(A^4\) gives the projections of \(A\times A\) onto even current spaces, but does not give the mixed coefficients \(\langle j_4 A B_1\rangle\) and \(\langle j_4 A B_3\rangle\) that determine the odd images.

One can now test a proposed endpoint action coefficient by coefficient using a finite local null test. If \(V\) is the local harmonic generating series and the proposed identity is

\[
Q_s(z)V(x,y)
=\bigl((z\cdot\partial_x)^{s-1}+(z\cdot\partial_y)^{s-1}\bigr)V(x,y),
\tag{9}
\]

each fixed Taylor coefficient of the difference is a finite local field \(R_{s,k}\) at one definite energy. Pairing it with all primaries and descendants at that energy, or showing its one-field norm zero, proves that coefficient vanishes in every correlator. This does not require a bilocal operator domain. However, its matrix elements involve mixed current data that the vacuum kernel \(\langle VV\rangle\) does not specify. The existence of an idempotent spin-two conformal copy alone does not supply these higher-spin mixed matrices or show that a chosen tower is invariant under them.

## Formal pairing lemma

There is a separate algebraic replacement for the step from endpoint Ward identities to pairing dependence. Let

\[
F(t_1,\ldots,t_{2n})\in\mathbb C[[t_1,\ldots,t_{2n}]]
\]

be a formal power series. Suppose only the following \(n\) identities hold:

\[
\boxed{\qquad
\sum_{i=1}^{2n}\partial_{t_i}^{\,2r+1}F=0,
\qquad r=0,\ldots,n-1.
\qquad}
\tag{10}
\]

Then there are formal series \(F_\pi\), indexed by the finitely many perfect matchings \(\pi\) of \(\{1,\ldots,2n\}\), such that

\[
\boxed{\qquad
F(t)=\sum_\pi
F_\pi\bigl(t_{i_1}-t_{j_1},\ldots,t_{i_n}-t_{j_n}\bigr),
\qquad \pi=\{\{i_a,j_a\}\}_{a=1}^n.
\qquad}
\tag{11}
\]

The decomposition need not be unique or convergent. No Fourier transform or global distribution is used.

### Polynomial proof

Set \(R=\mathbb C[p_1,\ldots,p_{2n}]\), and let \(I\) be the ideal generated by the odd power sums of degrees \(1,3,\ldots,2n-1\). Newton's identities show

\[
I=(e_1,e_3,\ldots,e_{2n-1}),
\tag{12}
\]

where \(e_k\) are the elementary symmetric polynomials. Its zero set consists of tuples whose characteristic polynomial \(\prod_i(u-p_i)\) is even. Their roots can therefore be paired as \(p_i=-p_j\), including zero roots with even multiplicity. Thus the zero set is exactly the union of the matching planes

\[
L_\pi=\{p_i+p_j=0:\{i,j\}\in\pi\}.
\tag{13}
\]

Each plane has dimension \(n\). The ideal has height \(n\) and \(n\) generators in the polynomial ring, so it is a complete intersection and has no embedded associated prime. At a generic point of any plane, choose one coordinate from each pair, with nonzero distinct squared values. The Jacobian of the odd power sums has the \(n\times n\) minor

\[
\bigl((2r+1)p_{i_a}^{2r}\bigr)_{0\leq r<n,\ 1\leq a\leq n},
\tag{14}
\]

a nonzero Vandermonde determinant. Hence the complete intersection is reduced at every generic component. Absence of embedded primes then makes the whole ideal radical:

\[
I=\bigcap_\pi I(L_\pi).
\tag{15}
\]

To finish without any analytic division, associate to \(F\) the linear functional \(\Lambda_F(p^\alpha)=\partial^\alpha F(0)\). Equation (10), including all its formal derivatives, says precisely that \(\Lambda_F\) vanishes on \(I\). The injection

\[
R/I\longrightarrow\bigoplus_\pi R/I(L_\pi)
\tag{16}
\]

allows this linear functional to be extended to the finite direct sum on the right. Its finitely many component functionals correspond to formal series annihilated by \(\partial_{t_i}+\partial_{t_j}\) for every matched pair. Each therefore depends only on the matched differences, proving (11).

## Application before bilocal continuation

Take \(n\) distinct local centers \(a_1,\ldots,a_n\), and formally substitute

\[
V(a_1+t_1z,a_1+t_2z)\cdots
V(a_n+t_{2n-1}z,a_n+t_{2n}z)
\tag{17}
\]

inside a correlator. Each fixed Taylor coefficient is an ordinary correlator of finitely many local fields at distinct centers, so this formal series is meaningful even when no simultaneous convergent bilocal expansion has been proved. The complex-null direction is used only as a contraction of finite derivative jets.

If the coefficientwise endpoint action (9) is proved for spins \(4,6,\ldots,2n\), the all-point finite-charge Ward theorem supplies (10). The order-one equation comes directly from geometric translation covariance. Thus the formal pairing conclusion needs only finitely many charge spins at any fixed insertion count. For three bilocal germs, geometric translations and the spin-four and spin-six endpoint actions suffice; the answer is a formal sum over the fifteen matchings of six endpoints.

This bypasses global bilocal continuation for that combinatorial step. It does not justify convergence of the formal correlator or of the summands in (11). It also does not by itself impose the remaining transverse dependence, conformal covariance of each chosen summand, a common Wick normalization across insertion counts, or the absence of contractions within one normal-ordered bilocal. Those tasks must be addressed through finite coefficient identities or a separate analytic argument.

The bounded next target is consequently explicit: determine the finite action matrices in (8) and their analogues on the selected current tower, then test the first nontrivial coefficients of (9) in the positive one-field space. Success would unlock the formal matching reduction without first constructing a global bilocal operator. At present the finite action theorem and the conditional formal pairing lemma are established; the endpoint closure and the free-hierarchy conclusion remain open.
