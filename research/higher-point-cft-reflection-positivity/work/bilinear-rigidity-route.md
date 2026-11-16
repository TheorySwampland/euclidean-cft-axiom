# Bilinear four-point rigidity route

Status: new consequences and a scope correction under the fixed weak axioms, obtained on 2026-11-15; not independently reviewed. In four spacetime dimensions, the selected normalized free-bilinear self-four-point family admits a complete weak-CFT realization **if and only if \(N\geq1\)**. Necessity follows from its dimension-six scalar block, whose coefficient is \((2/3)(1-1/N)\); weighted free bilinears give positive full completions for every real \(N\geq1\). Thus the parameter need not be integral. The exact four-point function also forces a locally defined symmetric biharmonic pair coefficient, a scalar cubic inequality, and a global Minkowski polynomial-locality identity on finite conformal-orbit probes. It does **not** identify the scalar with that coefficient's diagonal or classify its possible completions.

The unrestricted higher-point reflection-positivity question remains open. This note uses the original positive one-field Hilbert space, the established two-word realization, local-null decoupling, and literal single-pair convergence. It does not assume a Wightman reconstruction, full reflection positivity, global rationality, a unique stress tensor, or a bilocal Lie algebra.

## Selected datum

Work first in spacetime dimension four. Put

\[
\rho_{ij}=|x_i-x_j|^2,\qquad C_{ij}=\rho_{ij}^{-1}.
\]

Let \(J\) be a real scalar primary of dimension two, normalized by \(\langle J_1J_2\rangle=C_{12}^2\). Suppose its exact four-point function is

\[
\begin{aligned}
\langle J_1J_2J_3J_4\rangle
={}&C_{12}^2C_{34}^2+C_{13}^2C_{24}^2+C_{14}^2C_{23}^2\\
&+\frac4N\bigl(C_{12}C_{23}C_{34}C_{14}
+C_{12}C_{24}C_{34}C_{13}
+C_{13}C_{23}C_{24}C_{14}\bigr),\qquad N>0.
\end{aligned}
\tag{1}
\]

Only this selected four-point function is prescribed. In particular, no value of \(C_{JJJ}\) and no multiplicity-one assumption at dimension two is included.

## Admissible parameter

The full conformal-block decomposition supplies a restriction not detected by the centered pair kernel below. In the standard reduced variables \(u=z\bar z\) and \(v=(1-z)(1-\bar z)\), equation (1) is

\[
F_N(u,v)=G_2(u,v)+\frac4N R_2(u,v),
\qquad
G_2=1+u^2+(u/v)^2,\qquad
R_2=u+u/v+u^2/v.
\tag{B1}
\]

Use the Dolan–Osborn normalization and notation from [the crossing-ray derivation](crossing-realization.md#full-block-coefficient):

\[
g_{\Delta,\ell}(z,\bar z)
=\frac{z\bar z}{z-\bar z}
\left[k_{\Delta+\ell}(z)k_{\Delta-\ell-2}(\bar z)
-k_{\Delta+\ell}(\bar z)k_{\Delta-\ell-2}(z)\right],
\]

\[
k_{2n}(z)=z^n{}_2F_1(n,n;2n;z),\quad k_0=1,\qquad
\Delta=n+m+1,\quad\ell=n-m-1,\quad n>m\geq0,
\]

\[
B_n=\frac{(n-1)!^2}{(2n-2)!},\qquad
J_n=n(n-1),\qquad s_n=(-1)^{n-1}\quad(n\geq1).
\tag{B2}
\]

The identity coefficient is one. All other coefficients vanish when \(n-m\) is even. For \(m=0\) and odd \(n\), the coefficient is

\[
c_{n0}=\frac8N B_n.
\tag{B3}
\]

For \(n>m\geq1\) of opposite parity, it is

\[
\boxed{
c_{nm}=2B_nB_m
\begin{cases}
J_n-J_m-4/N,&n\ \text{odd},\ m\ \text{even},\\
J_n-J_m+4/N,&n\ \text{even},\ m\ \text{odd}.
\end{cases}
}
\tag{B4}
\]

In particular, \(n=3,m=2\) is the scalar block with \(\Delta=6,\ell=0\), and

\[
\boxed{\qquad c_{32}=\frac23\left(1-\frac1N\right).\qquad}
\tag{B5}
\]

This coefficient is negative for \(0<N<1\), contradicting the positive squared OPE coefficients required already by the weak axioms. For \(N\geq1\), every coefficient is nonnegative: the plus case in (B4) is positive, while the minus case has \(m\geq2\) and

\[
J_n-J_m\geq J_{m+1}-J_m=2m\geq4.
\tag{B6}
\]

The \(m=0\) exchanges have twist two and even spin; \(n=1\) gives the dimension-two scalar, and the other cases are conserved currents. All \(m\geq1\) exchanges have even spin and twist \(2m+2\geq4\), above their unitarity bound. Thus (B3)–(B6) establish full conformal-block positivity exactly for \(N\geq1\), not merely collinear or centered-kernel positivity. The [weighted completion](#weighted-completion) below realizes every such value as an entire positive CFT hierarchy. Consequently

\[
\boxed{\quad
\text{The selected family (1) has a complete weak-CFT realization}
\ \Longleftrightarrow\ N\geq1.
\quad}
\tag{B7}
\]

### Finite coefficient derivation

The normally convergent triangular identities and Casimir operator used in [the crossing-ray derivation](crossing-realization.md#coefficient-derivation) are

\[
a(z):=\frac z{1-z}=\sum_{n\geq1}B_nk_{2n}(z),
\qquad
z=\sum_{n\geq1}s_nB_nk_{2n}(z),
\]

\[
\mathcal D=z^2\bigl[(1-z)\partial_z^2-\partial_z\bigr],
\qquad
\mathcal Dk_{2n}=J_nk_{2n}.
\tag{B8}
\]

Only the following finite rational identities are needed:

\[
z^2=-\mathcal Dz,\qquad
\frac{z^2}{(1-z)^2}=\mathcal Da,\qquad
\frac z{(1-z)^2}=(1+\mathcal D)a,\qquad
\frac{z^2}{1-z}=a-z.
\tag{B9}
\]

For a term \(u^p/v^q\), put \(f(z)=z^p/(1-z)^q\) and \(h(z)=z^{p-1}/(1-z)^q\). After multiplying by \((z-\bar z)/(z\bar z)\), its numerator is \(f(z)h(\bar z)-h(z)f(\bar z)\). Its block coefficient is therefore \(f_nh_m-h_nf_m\), where \(f_n,h_n\) denote their \(k_{2n}\) coefficients.

For \(n,m\geq1\), the two nonidentity terms of \(G_2\) give, after division by \(B_nB_m\),

\[
-s_ns_m(J_n-J_m)+(J_n-J_m)
=(1-s_ns_m)(J_n-J_m).
\tag{B10}
\]

The three terms of \(R_2\) give \(s_m-s_n\). For \(m=0\), \(G_2-1\) contributes zero and \(R_2\) contributes \((s_n+1)B_n\). These expressions give (B3)–(B4), including the cancellation of odd-spin coefficients. The finite rational identities and the symbolic coefficient polynomials were checked by [the accompanying derivation](../temp/bilinear-block.py). From the repository root, the verified command is `uv run --with sympy python research/higher-point-cft-reflection-positivity/temp/bilinear-block.py`.

### Normal convergence

On compact subsets of the usual cut plane with

\[
r(z)=\frac{z}{(1+\sqrt{1-z})^2},\qquad |r(z)|<1,
\]

the series (B8) converge normally. The estimates used in the crossing-ray derivation give \(B_n=O(\sqrt n\,4^{-n})\) and a compact-dependent polynomial bound times \((4|r(z)|)^n\) for \(k_{2n}(z)\). Multiplication by \(J_n\), as in the finitely many Casimir operations (B9), preserves normal convergence. Their finite products therefore give absolutely and normally convergent double series in (B10) and the corresponding expression for \(R_2\).

At \(z=\bar z\), the block numerator is antisymmetric and the quotient by \(z-\bar z\) has a removable singularity. A derivative estimate on a slightly larger compact subset contributes at most another polynomial factor in \(n,m\), leaving the double geometric majorant summable. Thus (B3)–(B4) are the coefficients of an analytic, normally convergent full-block expansion throughout the ordinary Euclidean OPE domain, rather than only a formal Taylor identity. The triangular leading terms of the blocks identify these coefficients uniquely. In particular, a hypothetical weak-CFT completion cannot replace the negative coefficient (B5) by another positive decomposition.

### Finite scalar interpretation

There is also a finite Wick-polynomial explanation of the coefficient (B5). This is a computation in the formal continued equal-weight free model, not an assumption that an arbitrary completion contains its normal products. With full normal ordering understood, put

\[
Q=\phi_i\phi_i,\qquad
R=Q\,\partial_\mu\phi_j\partial_\mu\phi_j,\qquad
S=(\phi_i\partial_\mu\phi_i)(\phi_j\partial_\mu\phi_j),
\qquad E=R-S.
\tag{B11}
\]

The free scalar has dimension one. Its conformal action gives
\(K_\nu R=K_\nu S=4Q\phi_i\partial_\nu\phi_i\), so \(E\) is a scalar primary of dimension six. The equation of motion gives

\[
\square:Q^2:=4R+8S,\qquad
R=\frac1{12}\square:Q^2:+\frac23E.
\tag{B12}
\]

For a unit-normalized angular average in four dimensions, the quartic contribution to \(J(r\omega)J(0)\), with \(J=Q/\sqrt{2N}\), has \(r^2\) coefficient \(R/(8N)\). Its primary \(E\) coefficient is therefore \(1/(12N)\). For each derivative direction, \(E\) is a two-row Gram determinant; the row norms are \(1\) and \(2\). The determinant formula in [the continued-singlet note](continued-singlet.md#negative-primary), followed by the sum over four orthogonal derivative directions, yields

\[
\|E\|^2=96N(N-1),\qquad
\left(\frac1{12N}\right)^2\|E\|^2
=\frac23\left(1-\frac1N\right).
\tag{B13}
\]

These finite Wick identities hold polynomially in the color parameter. They provide an independent algebraic expression for the same selected block coefficient, without requiring the full continued singlet hierarchy to be an admissible theory.

This also explains why the positive centered kernel below does not detect the obstruction. Its scalar Taylor coefficient contains \(R\), while isolating \(E\) requires subtracting the translation descendant \(\square:Q^2:\). Derivatives of the pair center are needed to form that descendant. Positivity on the family with the second insertion fixed at zero does not provide positivity after this enlargement; the full weak-CFT two-word construction does.

The cancellation is finite and exact. The centered quartic coefficient \(w=R/(8N)\) has norm one, while its orthogonal descendant and primary contributions from (B12) are

\[
\|w\|^2
=\frac{N+2}{3N}+\frac{2(N-1)}{3N}=1.
\tag{B14}
\]

Here \(\|:Q^2:\|^2=8N(N+2)\) and its dimension-four scalar Laplacian descendant has norm multiplier \(384\). A positive centered coefficient can therefore conceal the negative primary contribution when \(N<1\).

## Scaled pair kernel

Let \(u(z)=|J(z)J(0)\rangle\) be the canonical two-word vector in a radial ball, and write \(z^2=z\cdot z\) on real Euclidean coordinates. Define

\[
F(z)=z^2u(z)-(z^2)^{-1}\Omega,
\qquad
q(w,z)=1-2w\cdot z+w^2z^2.
\tag{2}
\]

For complex coordinates, the first variable of the Hilbert kernel is conjugated in the usual way. Directly applying inversion to (1) gives

\[
\boxed{
\langle F(w),F(z)\rangle
=w^2z^2\bigl(1+q(w,z)^{-2}\bigr)
+\frac4N\bigl(1+q(w,z)^{-1}+w^2z^2q(w,z)^{-1}\bigr).
}
\tag{3}
\]

This is analytic at \((w,z)=(0,0)\). Thus \(F\) has a Hilbert-valued analytic extension through zero. One way to justify this last step is to construct its Taylor feature vectors from the derivatives of the analytic positive kernel; their norm series converges on a smaller polydisk and agrees with \(F\) on the punctured real set by equality of the Gram kernel. No positive reference model at the parameter \(N\) is needed.

Radial covariance gives

\[
F(rz)=r^{D-2}F(z).
\tag{4}
\]

Consequently the degree-\(n\) Taylor coefficient is a finite local-field vector of energy \(2+n\), and there is no other nonidentity pair energy. Local finiteness makes each exact-energy projection finite dimensional. These are polynomial vector coefficients, not merely polynomial squared norms.

Contracting the original literal single-pair OPE with any fixed spectator word \(Y\) therefore gives a homogeneous-polynomial expansion for

\[
U(x,y;Y)
=\rho_{xy}\langle J(x)J(y)Y\rangle
-\rho_{xy}^{-1}\langle Y\rangle.
\tag{5}
\]

Absolute convergence on a real source cube, followed by the homogeneous-polynomial complexification argument from [pair regularity](gaussian-four-point-route.md), makes (5) analytic through \(x=y\). The cross argument there gives joint analyticity with the remaining real parameters. A smaller source radius depends only on the geometric OPE margin; bounds may depend on the spectator labels. All finite spectator descendants are included after differentiating this established identity.

## Local harmonic extraction

For an analytic function of \(z=x-y\), decompose each homogeneous Taylor polynomial uniquely as

\[
p_n(z)=h_n(z)+z^2r_{n-2}(z),\qquad \square_z h_n=0.
\tag{6}
\]

The harmonic projection of an analytic Taylor series converges on a smaller neighborhood. This can be proved from the finite harmonic-projection formula with exponential-in-degree coefficient estimates and a radius shrink; an explicit local analytic construction is also given by Lemma 3.1 of [Nikolov–Rehren–Todorov](https://arxiv.org/html/0704.1960v4#S3.SS1). That analytic lemma is used without the paper's global Wightman assumptions.

Apply this operation to (5). Its coefficients are finite local fields, so it defines \(V(x,y)\) through its values in arbitrary prescribed correlators. There is an analytic local remainder \(W(x,y)\) with

\[
\boxed{
J(x)J(y)=\rho_{xy}^{-2}\mathbf1
+\rho_{xy}^{-1}V(x,y)+W(x,y)
}
\tag{7}
\]

inside every correlator, locally near the pair diagonal. In particular, \(V\) and \(W\) are universal local coefficient series, not spectator-dependent choices.

The projection is especially transparent in (3). In four dimensions, \(q(w,z)^{-1}\) is harmonic in both \(z\) and \(w\). Every other term in (3), except \((4/N)(1+q^{-1})\), is divisible by \(z^2w^2\). Hence

\[
\langle V(w,0),V(z,0)\rangle
=\frac4N\bigl(1+q(w,z)^{-1}\bigr),
\tag{8}
\]

and the harmonic and regular coefficient vectors are orthogonal, including at resonant equal energies. The regular coefficient kernel is

\[
\langle W(w,0),W(z,0)\rangle
=1+q(w,z)^{-2}+\frac4Nq(w,z)^{-1}.
\tag{9}
\]

The general local bilocal two-point function follows by the same extraction from (1):

\[
\boxed{
\langle V(x_1,x_2)V(x_3,x_4)\rangle
=\frac4N\bigl(C_{13}C_{24}+C_{14}C_{23}\bigr).
}
\tag{10}
\]

For example, after multiplying the identity-subtracted four-point function by \(\rho_{12}\rho_{34}\), the two cycle terms containing \(C_{12}C_{34}\) become the two terms on the right of (10). Every remaining term is divisible by \(\rho_{12}\), and disappears under the first harmonic projection. Equation (10) initially concerns two small, separated pairs, which suffices to identify all finite Taylor coefficient forms.

The differences \(V(x,y)-V(y,x)\), \(\square_xV(x,y)\), and \(\square_yV(x,y)\) have zero coefficient norms by (10). Local-null decoupling and the convergent local series then imply, inside every correlator,

\[
V(x,y)=V(y,x),\qquad
\square_xV(x,y)=\square_yV(x,y)=0.
\tag{11}
\]

These equations establish a **local biharmonic coefficient**. The word “bilocal” in (7) is descriptive of its two arguments; it does not assert the global Huygens bilocality used in the classification literature.

The coefficient has conformal weights \((1,1)\) wherever the local expressions on both sides of a conformal transformation are defined. Indeed, the left side of (5) already has these two weights, the scalar harmonic equation is conformally covariant at weight one, and the transformed remainder still has a factor \(\rho_{xy}\). Uniqueness of the local decomposition (6) identifies the transformed harmonic part. Thus the diagonal

\[
v(x)=V(x,x)
\tag{12}
\]

is a finite real scalar-primary combination of dimension two.

## Cubic inequality and saturation

Equations (10) and (12), together with the original three-point function, give

\[
\|v\|^2=\frac8N,\qquad
\langle v,J\rangle=C_{JJJ},\qquad \|J\|^2=1.
\tag{13}
\]

Positive local two-point forms therefore imply the exact restriction

\[
\boxed{\quad C_{JJJ}^{\,2}\leq\frac8N.\quad}
\tag{14}
\]

The orthogonal scalar component is explicit:

\[
v=C_{JJJ}J+v_\perp,
\qquad
\|v_\perp\|^2=\frac8N-C_{JJJ}^{\,2}.
\tag{15}
\]

If equality holds, local-null decoupling gives \(v=C_{JJJ}J\) inside every correlator. In particular, uniqueness of the dimension-two scalar space would force equality, but uniqueness is an additional hypothesis. Equality removes the diagonal ambiguity; it does not by itself prove a global bilocal commutator algebra or higher-point rigidity.

The displayed restricted kernel, with the second insertion fixed at the radial center, is positive for every \(N>0\): (8) and (9) are positive kernels, since \(q^{-1}\) and \(q^{-2}\) are the radial kernels of positive scalar conformal modules. Positivity of this restricted kernel alone therefore yields no lower bound \(N\geq1\). The separate full-block calculation (B5) does yield that bound: for \(0<N<1\), positivity fails after allowing arbitrary pair positions and the associated descendant subtraction. The harmonic extraction assumes the actual weak-CFT hierarchy, whose two-word positivity is already available and hence whose parameter necessarily satisfies \(N\geq1\).

## Weighted completion

For any spacetime dimension \(d\geq3\), let \(\phi_i\) be independent ordinary free massless real scalars, with \(C(x,y)=|x-y|^{-(d-2)}\). For a finite real coefficient vector \(a\), put

\[
S_k=\sum_i a_i^k,\qquad
J_a=\frac{\sum_i a_i:\phi_i^2:}{\sqrt{2S_2}}.
\tag{16}
\]

Wick contraction gives (1), with the appropriate free propagator and

\[
\boxed{\quad N_{\mathrm{eff}}=\frac{S_2^2}{S_4}.\quad}
\tag{17}
\]

Its cubic coefficient and local harmonic coefficient are

\[
C_{J_aJ_aJ_a}=\frac{2\sqrt2 S_3}{S_2^{3/2}},
\qquad
V_a(x,y)=\frac2{S_2}\sum_i a_i^2:\phi_i(x)\phi_i(y):.
\tag{18}
\]

Every real \(N_{\mathrm{eff}}\geq1\) is attained with finitely many free fields. For example, fix \(M\geq N_{\mathrm{eff}}\), choose nonnegative \(p_i\) summing to one with \(\sum p_i^2=1/N_{\mathrm{eff}}\), and take \(a_i=\sqrt{p_i}\). Such \(p_i\) exist because \((t,(1-t)/(M-1),\ldots)\), for \(1/M\leq t\leq1\), continuously interpolates between purity \(1/M\) and one. The case \(M=1\) is immediate.

A particularly simple example is

\[
J_- = \frac{:\phi_1^2:-:\phi_2^2:}{2}.
\tag{19}
\]

It has the same self-four-point function as the normalized equal-weight \(N=2\) square, but its odd correlators vanish by the interchange \(\phi_1\leftrightarrow\phi_2\). Its extracted diagonal is \(v=2J_+\), where \(J_+=( :\phi_1^2:+:\phi_2^2:)/2\), and \(C_{J_-J_-J_-}=0\). Thus even at integer \(N\), self-four-point data do not fix the pure-scalar higher hierarchy.

The inequality (14) becomes \(S_3^2\leq S_2S_4\). Equality holds precisely when all nonzero \(a_i\) have one common value: it is equality in Cauchy–Schwarz for the vectors \((a_i)\) and \((a_i^2)\). In this explicit class, cubic saturation therefore restores an integer equal-weight color number. The distinction between the original scalar and the bilocal diagonal is also made in [Nikolov–Stanev–Todorov, Section 2, equations (2.10)–(2.18)](https://arxiv.org/pdf/hep-th/0110230); the all-point statement there fixes the cubic datum as well as the quartic one.

This explains why the negative-primary result for the **continued full equal-weight singlet hierarchy** in [the continued-singlet note](continued-singlet.md) does not exclude arbitrary completions of its selected self-four-point function. A weighted completion changes the unknown higher mixed data and, generally, the selected cubic datum.

## Matrix-power target

In the explicit weighted model, successive singular pair coefficients generate the local bilinears with weights \(a_i^k\). In matrix notation, if \(J\) corresponds to a real symmetric matrix \(M\), the first harmonic coefficient corresponds to \(M^2\), and a single contraction between the bilinears for \(M^r\) and \(M^s\) produces the bilocal for \(M^{r+s}\).

This is why a proposed commutator algebra containing only the first \(V\) is generally too small: its self-commutator introduces \(M^4\). For a finite matrix, polynomial interpolation in its distinct nonzero eigenvalues produces their spectral projectors. The resulting local OPE algebra decomposes into ordinary equal-weight blocks, one for each nonzero eigenvalue, with integer multiplicities. The full OPE-generated algebra consists of the corresponding free singlet factors and their Wick composites. These statements concern the explicit free construction; they are a target for an abstract weak-axiom theorem, not a theorem about every completion of (1).

Local finiteness makes the full dimension-two scalar space finite dimensional. If the harmonic collision operation could be shown to close on such a space and to obey an associative or Jordan identity, this would turn the matrix-power target into a finite algebraic problem. At present, the selected four-point function controls \(J\times J\) and the norms of its harmonic coefficients; it does not control the next \(v\times J\) or \(v\times v\) pair kernels. Silently using their free values would be the unresolved step.

The subsequent [charge-action theorem](bilinear-charge-action.md) gives a finite mixed identity: \(q_{R_T(A)}=2\pi^2[S_T,L_A]\), and this commutator is a skew derivation of the dimension-two cubic algebra. It does not yet identify the selected \(S_T\) with multiplication by \(v\). That note also gives complete generalized-free dilution examples. A classification must allow their charge-inert dimension-two Gaussian components, even when the selected conserved-vector remainder vanishes.

## Operator boundary

Equation (7) also gives an operator route shorter than immediate classification. On a local cylinder neighborhood where the established fixed-probe boundary construction applies, its weak commutator is supported on the null cone and has pole order at most two:

\[
\rho_{xy}^{\,2}[J(x),J(y)]=0.
\tag{20}
\]

This follows locally because the remainder and \(V\) extend holomorphically through coincidence, while the two boundary-value discontinuities are those of \(\rho^{-2}\) and \(\rho^{-1}\). The second is multiplied by the operator-valued local \(V\). The [cylinder-boundary construction](cylinder-boundary.md) provides the finite-probe interpretation; the same continuation does not provide an unrestricted product domain for arbitrary higher words.

The individual-field [orbit-domain theorem](conformal-orbit-domain.md) makes (20) transportable. The simultaneous conformal map multiplies the squared separation by nonzero endpoint factors, so its polynomial-annihilation identity is preserved. The common-chart orbit covers every pair in one ordinary Minkowski spacetime, by [the chart theorem](minkowski-frequency-bound.md). Partitioning compact pair-test supports into transported neighborhoods consequently gives the global quadratic-form distribution identity

\[
\boxed{\quad
\bigl((X-Y)^2\bigr)^2[J_M(X),J_M(Y)]=0
\quad\text{on finite conformal-orbit probes.}
\quad}
\tag{21}
\]

Here \((X-Y)^2\) is the Lorentzian squared separation. The quadratic form is defined by the inner products of the two individual smeared fields; successive field domains are not assumed. Their Schwartz continuity on those probes extends the compact-test identity to Schwartz pair tests. In particular, the commutator vanishes at every nonnull pair, including timelike pairs. This is a weak Huygens property for \(J\) on ordinary Minkowski space, obtained without first extending \(V\) globally.

A proof of all cylinder winding sectors, a global bilocal coefficient algebra, the required mode identities, and suitable incoming-energy bounds has not been supplied here. In contrast with the Gaussian route, the lightcone coefficient is not central, and weighted examples show that repeated commutators need an enlarged coefficient algebra. Equation (21) alone supplies neither an invariant product domain nor a justified Jacobi calculation for arbitrary field products.

The literature's global classification supplies useful targets but additional hypotheses. [Nikolov–Rehren–Todorov, Sections 2–4](https://arxiv.org/html/0704.1960v4) work with Minkowski GCI Wightman fields. Their local harmonic convergence result precedes the harder global step: rational Laurent correlators and a single-pole property give Huygens bilocality. The single-pole property is automatic at four points and does not certify higher-point bilocality. The paper's dimension-two theorem obtains it using further pole and cluster information. None of that global rational structure is established by (1) and (7).

The representation theorem of [Bakalov–Nikolov–Rehren–Todorov](https://arxiv.org/pdf/math-ph/0604069) begins with a global bilocal Lie algebra; its conformal-energy or determinant-identity hypotheses must also be matched before importing its quantization conclusion. The present strongest unconditional conclusions are the exact admissible parameter range \(N\geq1\) in (B7), the local decomposition (7), biharmonicity (11), the cubic bound (14), the positive weighted completions (16)–(19), and the weak polynomial-locality identity (21). Classifying every completion for \(N\geq1\), or proving a weighted free-sector reduction inside it, remains unresolved under the fixed weak axioms.
