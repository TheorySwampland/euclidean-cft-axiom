# Conformal intertwiner and the boundary contribution

Status: exact two- and three-point consequences, recorded 2026-11-15; not independently reviewed. The fixed CFT proposition remains unresolved. This note strengthens the restrictions on a conformal realization of the [semigroup construction](semigroup-seed.md), and proves that full conformal Ward identities together with cyclic three-point symmetry do not by themselves give the missing uniform incoming-energy estimate. It supplies no crossing-consistent counterexample and no full conformal realization of the negative boundary contribution.

The [fixed proposition](../input/108-higher-point-cft-reflection-positivity.md) and [input guide](../input/README.md) determine the assumptions. The analytic calculations use the scalar three-point function and positive descendant modules from Section 2.3 of [the source](../input/arxiv-2104.02090v2/source/paper2.tex), together with the already derived fixed-input four-point estimate in [the conformal bound](conformal-bound.md). No extra convergence axiom is used in the consequence derived below.

## Full descendant kernel

Let \(O_q,H_h,\psi\) be scalar primaries of dimensions \(q,h,\delta\), respectively, normalized to unit two-point coefficients. Put

\[
f=C_{O_q^\dagger\psi H_h}.
\]

For a fixed unit vector \(e\), define the formal descendant generating function

\[
\mathcal M_{qh}(u,v)
=\langle O_q|e^{u\cdot K}\psi(e)e^{v\cdot P}|H_h\rangle.
\]

This notation means derivatives of the prescribed three-point function near \(u=v=0\); it does not posit a Hilbert-space field operator on arbitrary states. Inversion of the first insertion gives the exact expression

\[
\boxed{
\begin{aligned}
\mathcal M_{qh}(u,v)
={}&f\bigl(1-2e\cdot u+u^2\bigr)^{-(q+\delta-h)/2}\\
&\quad\times\bigl(1-2e\cdot v+v^2\bigr)^{-(h+\delta-q)/2}\\
&\quad\times\bigl(1-2u\cdot v+u^2v^2\bigr)^{-(q+h-\delta)/2}.
\end{aligned}}
\tag{1}
\]

Indeed, the insertion represented by the bra is at \(u/u^2\), with the factor \((u^2)^{-q}\). Substitute this point, \(e\), and \(v\) in the scalar three-point function; all powers of \(u^2\) cancel. Taylor coefficients give every primary-descendant and descendant-descendant matrix element, with the positive descendant Gram matrices used for normalization. Thus (1) incorporates the full \(d\)-dimensional translation, rotation, dilation and special-conformal Ward identities. Its restriction to a line is not a replacement for the transverse relations.

On the line, write \(u=ue\), \(v=ve\). With

\[
a=q+\delta-h,\qquad b=h+\delta-q,\qquad c=q+h-\delta,
\]

one obtains

\[
\boxed{\quad
\mathcal M_{qh}(u,v)
=f(1-u)^{-a}(1-v)^{-b}(1-uv)^{-c}.
\quad}
\tag{2}
\]

The normalized descendant states

\[
|q,m\rangle=\frac{P_e^m|O_q\rangle}{\sqrt{m!(2q)_m}},
\qquad
|h,n\rangle=\frac{P_e^n|H_h\rangle}{\sqrt{n!(2h)_n}}
\]

therefore have matrix elements

\[
\boxed{
\begin{aligned}
\langle q,m|\psi(e)|h,n\rangle
={}&f\sqrt{\frac{m!n!}{(2q)_m(2h)_n}}\\
&\quad\times\sum_{k=0}^{\min(m,n)}
\frac{(a)_{m-k}(b)_{n-k}(c)_k}
{(m-k)!(n-k)!k!}.
\end{aligned}}
\tag{3}
\]

This finite convolution is the concrete obstruction to assigning unrelated matrix entries to descendants. In particular, a freely chosen primary coefficient determines the entire infinite matrix between these two modules.

For generic scalar dimensions strictly above the scalar unitarity bound, no scalar null relation adds a restriction on the primary coefficient. At a shortening value, the null descendant equations must also hold; the example below avoids those values.

## High-primary approximation at the three-point level

The exact descendant kernel does not by itself destroy the high-exponent approximation mechanism. For the three quadratic polynomials in (1), write

\[
A=1-2e\cdot u+u^2,\qquad
B=1-2e\cdot v+v^2,\qquad
C=1-2u\cdot v+u^2v^2.
\]

Near \(u=v=0\), choose the analytic branches equal to one there and set

\[
R(u,v)=\sqrt{\frac{A}{BC}},\qquad
J_{q,\delta}(u,v)
=A^{-(q+\delta)/2}B^{(q-\delta)/2}C^{(\delta-q)/2}.
\]

Then the dependence on the varying source dimension factors exactly:

\[
\mathcal M_{qh}(u,v)
=f_h J_{q,\delta}(u,v)R(u,v)^h.
\tag{4}
\]

For any finite high-primary block and any scalar coefficients \(a_h\),

\[
\sum_h a_h r^h\mathcal M_{qh}(u,v)
=J_{q,\delta}(u,v)P\bigl(-\log(rR(u,v))\bigr),
\]

\[
P(z)=\sum_h a_hf_h e^{-hz}.
\tag{5}
\]

Consequently, the high-exponent approximation lemma in [the general seed construction](general-seed.md) lifts directly to the whole coherent kernel on any compact complex domain whose image under \(-\log(rR)\) lies in a right half-plane. If \(P_j(z)\to e^{-h_0z}\) locally uniformly, then the corresponding sums in (5) converge locally uniformly to \(r^{h_0}\mathcal M_{q h_0}(u,v)\), with unit target primary coefficient. All finite \(u,v\) derivatives converge there by the Cauchy estimates. This covers every finite descendant coefficient, including transverse descendants in \(d\geq3\), rather than only the primary matrix entry.

The statement is deliberately restricted. Each summand is a genuine three-point intertwiner of source dimension \(h\), but their sum is not thereby a single source primary of fixed dimension. The factor \(r^h\) is only a generating parameter here. No actual pair of fixed external fields has been shown to produce the chosen \(a_h\) and the necessary descendant source coefficients. Indeed the four-point norm constraints for an actual fixed pair are substantial, as are the restrictions below on \(f_h\). Thus (5) establishes that finite descendant relations alone tolerate the approximation mechanism; it does not give the common source-pair OPE, crossing or the negative kernel required by a CFT counterexample.

## Fixed-light exponential bound

The exact descendants improve the primary-only polynomial estimate in [the conformal bound](conformal-bound.md). Fix the incoming scalar primary \(H_q\), the inserted scalar \(\psi\) of dimension \(\delta>0\), and vary an outgoing scalar primary \(O_h\) with \(h\to\infty\). The four-point consequence already established there is

\[
\sum_{E_A\leq\Lambda}
|\langle A|\psi(e)|H_q\rangle|^2
\leq C_q(1+\Lambda)^{2\delta}.
\tag{6}
\]

The constant is independent of the outgoing primary, but may depend on the fixed incoming field. If several orthogonal outgoing scalar primaries have the same dimension, their collinear towers are mutually orthogonal and can all be included.

Set \(a=\delta-q\). The \(n\)-th normalized descendant of \(O_h\) contributes exactly

\[
|f_{h\psi q}|^2
\frac{(h+a)_n^2}{n!(2h)_n}
=
|f_{h\psi q}|^2
\frac{\Gamma(2h)}{\Gamma(h+a)^2}
\frac{\Gamma(n+h+a)^2}{\Gamma(n+1)\Gamma(n+2h)}.
\tag{7}
\]

Uniformly for integers \(h^2\leq n\leq2h^2\), Stirling expansion gives

\[
\frac{\Gamma(2h)}{\Gamma(h+a)^2}
=\frac{4^h}{2\sqrt\pi}h^{1/2-2a}(1+O_a(h^{-1})),
\]

\[
\frac{\Gamma(n+h+a)^2}{\Gamma(n+1)\Gamma(n+2h)}
=n^{2a-1}e^{-h^2/n}(1+O_a(h^{-1})).
\tag{8}
\]

For example, the second expansion follows by applying

\[
\log\Gamma(n+c)
=\log\Gamma(n)+c\log n+\frac{c^2-c}{2n}
+O_a(h^3/n^2)
\]

to \(c=h+a,1,2h\); the additional terms of order \(h/n\) are uniformly \(O_a(h^{-1})\). The constants in (8) depend only on the fixed \(a\).

Summing the \(O(h^2)\) levels in this window yields

\[
\begin{aligned}
\sum_{\lceil h^2\rceil\leq n\leq\lfloor2h^2\rfloor}
|\langle h,n|\psi(e)|H_q\rangle|^2
={}&|f_{h\psi q}|^2 4^h h^{2\delta-2q+1/2}\\
&\quad\times\bigl(J_{\delta-q}+O_{\delta-q}(h^{-1})\bigr),
\end{aligned}
\tag{9}
\]

where the strictly positive finite constant is

\[
J_a=\frac{1}{2\sqrt\pi}\int_1^2 s^{2a-1}e^{-1/s}\,ds.
\]

All these descendants have energy at most \(h+2h^2\). Combining (6) and (9) proves

\[
\boxed{\quad
|f_{h\psi q}|^2
\leq C'_q\,4^{-h}h^{2\delta+2q-1/2}
\qquad(h\text{ sufficiently large}).
\quad}
\tag{10}
\]

The same reasoning gives a bound for a full dyadic shell of scalar primaries. For every outgoing \(h\in[H,2H]\), choose its own window \(n\in[h^2,2h^2]\); all such states have energy at most \(2H+8H^2\). Orthogonality, (9), and (6) imply

\[
\boxed{\quad
\sum_{\substack{O_h\text{ scalar primary}\\H\leq h\leq2H}}
4^h|f_{h\psi q}|^2
\leq C''_q H^{2\delta+2q-1/2}.
\quad}
\tag{11}
\]

This controls multiplicity as well as individual coefficients. It uses only an orthonormal collinear subsector of each full \(d\)-dimensional module, so (10)–(11) are necessary for the exact \(d\geq3\) problem as well.

By cyclic symmetry and adjointness of the primary tensor, (10) also constrains a heavy incoming primary against every fixed outgoing scalar primary. Consequently, an attempted realization of the abstract source vectors as \(\psi\)-intertwiner columns must satisfy exponential primary suppression in both fixed-light directions, with the appropriate conjugate field if \(\psi\) is not Hermitian. Arbitrary primary assignments from the abstract example have not been checked against this condition.

There is a useful concrete limitation on the free approximation in (5). Suppose \(a_h=C_{\phi\chi O_h}\) are the actual primary coefficients of two fixed scalar fields of dimensions \(\Delta_\phi,\Delta_\chi>0\), and \(f_h=C_{O_h^\dagger\psi H_q}\) has fixed \(q\). Apply (11) to each of these two fixed-input pairs and use Cauchy–Schwarz to obtain

\[
\sum_{H\leq h\leq2H}|a_hf_h|
\leq C\,4^{-H}
H^{\Delta_\phi+\Delta_\chi+\delta+q-1/2}.
\]

More precisely, retaining the weight inside the Cauchy–Schwarz estimate bounds \(\sum_{H\leq h\leq2H}4^h|a_hf_h|\) by the displayed polynomial. Therefore the primary-only series \(\sum_h a_hf_h(rR)^h\) converges absolutely and has tails tending uniformly to zero on every compact subset of \(|rR|<4\). The arbitrary finite blocks in (5) cannot approximate a nonzero low-primary term there while simultaneously using these actual fixed-pair coefficients. This concerns fixed outgoing \(q\) and the primary source coefficient; it neither sums the full source descendant OPE nor controls a contribution escaping to \(q\to\infty\).

There is no uniformity here when both external module dimensions grow. The constant \(C'_q\) and even the power in (10) depend on the fixed dimension \(q\). This is therefore not the missing estimate on growing incoming shells. Selecting descendant levels \(n\asymp h^\alpha\) instead gives an exponential loss when \(\alpha<2\), and the weaker power \(2\delta+(2\alpha-2)q-1/2\) when \(\alpha>2\), for \(q>0\). Thus the quadratic level window is the useful scale for this argument.

## What Ward identity alone permits

There is a simple exact construction of covariant two- and three-point data which rules out deriving the needed incoming-energy bound from Ward identities and cyclic three-point symmetry alone.

Fix \(d\geq3\), take a Hermitian scalar \(\psi\) of generic dimension \(\delta>(d-2)/2\), and take Hermitian scalar primaries \(H_j\) of generic dimensions \(h_j\to\infty\), with finitely many below every cutoff. Include the identity and all descendants. Give each primary its positive standard two-point module, mutually orthogonal to the other primary modules. In addition to the identity normalization tensors, choose

\[
C_{\psi H_jH_j}=f_j\in\mathbb R,
\tag{12}
\]

including all permutations, and set other unspecified primary three-point coefficients to zero. The sequence \(f_j\) is arbitrary at this level. Formula (1) generates the full descendant tensors. They obey all conformal Ward identities, bosonic permutation symmetry and the adjoint relation. This is one common primary field \(\psi\) with a fixed dimension and one cyclic tensor, not separately chosen descendant matrices.

These data already show the absence of a uniform bound. The primary-to-primary component gives, for any \(a>0\),

\[
\|e^{-aD}\psi(e)|H_j\rangle\|
\geq e^{-ah_j}|f_j|,
\tag{13}
\]

whenever the damped column is interpreted as a Hilbert vector; the same inequality holds for the norm of its finite-energy projections and requires no operator-domain assumption. Choosing \(f_j=e^{h_j^2}\) defeats every fixed exponential incoming-energy bound. The obstruction is visible in a single finite-energy component.

The line descendant matrix also describes this freedom concretely. For \(q=h=h_j\), equation (2) becomes

\[
f_j(1-u)^{-\delta}(1-v)^{-\delta}(1-uv)^{-(2h_j-\delta)}.
\]

For every pair of fixed descendant levels \(m,n\), equation (3) gives

\[
\frac{\langle h_j,m|\psi(e)|h_j,n\rangle}{f_j}
\longrightarrow\delta_{mn}
\qquad(h_j\to\infty).
\tag{14}
\]

The term \(k=\min(m,n)\) has the largest power of \(h_j\); it is of order \(h_j^{-|m-n|/2}\), and for \(m=n\) its coefficient tends to one. Low descendant levels therefore transmit the arbitrarily large diagonal primary coefficient, rather than suppressing it.

This construction deliberately stops at two and three points. It is not known to extend to crossing-consistent four-point functions, and it is not a candidate hierarchy for the fixed proposition. In particular, a finite list of intermediate modules in \(\psi H_j\) does not generally supply the universal identity singularity in the crossed \(\psi\psi\) channel. The construction proves a logical limitation of the Ward-identity route; it does not show that the complete weak axioms permit the choice (12).

## Consequence for the semigroup realization

The semigroup's diagonal spectrum \(D=\operatorname{diag}(1,2,\ldots)\) can be made the dilation spectrum of a positive \(\mathfrak{sl}_2\) lowest-weight module of weight one:

\[
D|n\rangle=(n+1)|n\rangle,\qquad
P|n\rangle=\sqrt{(n+1)(n+2)}|n+1\rangle,
\]

\[
K|n\rangle=\sqrt{n(n+1)}|n-1\rangle.
\tag{15}
\]

These satisfy \([D,P]=P\), \([D,K]=-K\), \([K,P]=2D\), and \(P^*=K\). Conjugating all three generators by the unitary that diagonalizes the birth–death operator gives an abstract full \(\mathfrak{sl}_2\) action on that Hilbert space. The affine shift in the most immediate birth–death Lie-algebra formula is therefore not a universal obstruction to a positive conformal representation.

However, choosing generators does not turn the separately chosen vectors \(v_i\) into matrix elements of one primary field. They must obey (1)–(3) for actual source and target modules and one fixed \(\delta\), together with cyclicity and the crossed constraints such as (10)–(11). A full \(d\)-dimensional extension also includes the transverse descendants and their multiplicities. Merely appending unused modules to match a list of source energies supplies none of these identities.

Conversely, the arbitrary diagonal construction shows that imposing the full Lie algebra and cyclic three-point symmetry is still insufficient to exclude large growing-input behavior. The decisive issue lies in four-point crossing and its dependence on the two growing external dimensions, or in further consequences of the complete all-point single-pair OPE.

No negative kernel has been produced from the actual intertwiner formula (1). No proof has been given that high-primary finite blocks cannot approximate a boundary contribution while satisfying all crossing equations. The specific progress here is the exact covariant matrix that such a construction must use, the exponential fixed-light restriction (10)–(11), and a precise demonstration that Ward identities alone cannot provide the required uniform bound.
