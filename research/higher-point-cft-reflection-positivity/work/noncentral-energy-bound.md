# Noncentral commutator and energy descent

Status: a conditional operator theorem with explicit domains, a sublinear extension, and concrete algebraic mechanisms, obtained on 2026-11-15; not independently reviewed. The theorem replaces the central Gaussian commutator by a one-sided noncentral form bound and retains independence from spectral multiplicity. The original weak CFT axioms provide the individual-field domain and energy-transfer setting, but no general quantitative bound for the noncentral commutator has been derived. The fixed higher-point reflection-positivity proposition remains unresolved.

The starting construction is [the frequency-gap theorem](minkowski-frequency-bound.md), with the Gaussian hypothesis removed from its individual-field and positive-energy statements. [The tensor extension](spinning-gaussian-extension.md) supplies the corresponding individual bosonic tensor fields. This note assumes no new stress tensor, positivity for separated words, spectral-density bound, or repeated-OPE convergence.

## One-sided form theorem

Let \(H\geq0\) be self-adjoint on a Hilbert space. Let \(a,b\) be closed operators and \(\mathcal C\) a common linear domain. Assume the following.

* For every \(L>0\), \(\mathcal C_{<L}:=\mathcal C\cap P_{[0,L)}^H\mathcal H\) is dense in \(P_{[0,L)}^H\mathcal H\).
* The operators are adjointable on the core: \(\langle v,au\rangle=\langle bv,u\rangle\) for \(u,v\in\mathcal C\).
* For some \(\epsilon>0\), \(a\mathcal C_{<L}\subset P_{[0,L-\epsilon)}^H\mathcal H\), with this target interpreted as zero if \(L\leq\epsilon\).
* A nonnegative, nondecreasing, right-continuous finite function \(c\) satisfies

\[
q(u):=\|bu\|^2-\|au\|^2
\leq c(L)\|u\|^2,
\qquad u\in\mathcal C_{<L}.
\tag{1}
\]

The notation \(q\) denotes a quadratic form. It does not require \(ab\), \(ba\), or invariance of \(\mathcal C\) under either field. For a real CFT field and a negative-frequency test, take \(a=\Phi(f)\) and \(b=\Phi(\bar f)\). The core in the frequency-gap note has precisely the density and transfer properties above.

**Theorem.** Every bounded-energy subspace belongs to both closed-operator domains, and

\[
\boxed{
\begin{aligned}
\|aP_{[0,E]}^H\|^2
&\leq\sum_{j=1}^{\lfloor E/\epsilon\rfloor}c(E-j\epsilon),\\
\|bP_{[0,E]}^H\|^2
&\leq\sum_{j=0}^{\lfloor E/\epsilon\rfloor}c(E-j\epsilon).
\end{aligned}}
\tag{2}
\]

Empty sums are zero. No dimension or state-count factor occurs.

For the proof first use strict upper cutoffs. Below \(\epsilon\), \(a=0\) by transfer, and (1) bounds \(b\). Suppose \(b\) has already been bounded below energy \(L-\epsilon\). If \(u\in\mathcal C_{<L}\), the vector \(au\) is in that lower spectral space. Duality against its dense core gives

\[
\|au\|
=\sup_{v\in\mathcal C_{<L-\epsilon},\,\|v\|\leq1}
|\langle bv,u\rangle|
\leq \|bP_{[0,L-\epsilon)}^H\|\,\|u\|.
\tag{3}
\]

Equation (1) then bounds \(b\) below \(L\). A bounded estimate on the dense core extends to its entire spectral subspace by closedness: approximate an arbitrary vector in norm, observe that the images are Cauchy, and use the closed graph. Repeating (3) gives the finite sum over \(L,L-\epsilon,\ldots\), stopping at the first positive cutoff at most \(\epsilon\).

To include an atom at \(E\), apply this result with \(L=E+\eta\), \(\eta>0\), and then let \(\eta\downarrow0\). Right-continuity gives (2). In particular, at \(E=n\epsilon\) the creation sum includes \(c(0)\); the annihilation sum has \(n\) terms. One must not replace \(P_{\leq E}\) by \(P_{<E}\) at this step. If an initially available bound is not right-continuous, replace it by a right-continuous nondecreasing majorant; alternatively retain its explicit right limits in (2).

Only an upper bound for \(q\) is used. Its negative part may be arbitrarily large, and no estimate on \(|q|\) is required.

## Growth and domain consequence

If

\[
c(E)\leq A(1+E)^p,\qquad p\geq0,
\tag{4}
\]

then (2) gives

\[
\begin{aligned}
\|aP_{\leq E}^H\|^2
&\leq\frac{A}{\epsilon(p+1)}
\bigl((1+E)^{p+1}-1\bigr),\\
\|bP_{\leq E}^H\|^2
&\leq A(1+E)^p+
\frac{A}{\epsilon(p+1)}\bigl((1+E)^{p+1}-1\bigr).
\end{aligned}
\tag{5}
\]

For the first inequality, compare each summand with the integral over the following interval of length \(\epsilon\); the sum of these intervals is contained in \([0,E]\). The creation cutoff norm therefore has order \((1+E)^{(p+1)/2}\).

Put \(s=(p+1)/2\). A dyadic energy decomposition and Cauchy–Schwarz give, for every \(\eta>0\),

\[
\boxed{
\|a(1+H)^{-s-\eta}\|+
\|b(1+H)^{-s-\eta}\|
\leq C_{p,\eta}\sqrt A(1+\epsilon^{-1/2}).}
\tag{6}
\]

Indeed, the image of the \(j\)-th dyadic input interval has norm at most \(C2^{js}\) times its input norm, while \(\sum_j2^{-2j\eta}<\infty\). Closedness identifies the resulting extension with the original operators. A cutoff bound alone does not justify silently dropping \(\eta\).

If both fields have bounded transfer, \(\operatorname{tr}(a)\subset[-M,-\epsilon]\) and \(\operatorname{tr}(b)\subset[\epsilon,M]\), the loss can be removed for fixed \(M\). For dyadic input intervals above \(4M\), the possible output intervals have uniformly finite overlap. Almost orthogonality then bounds the squared norm of their sum by a fixed multiple of the sum of squared norms. The finitely many lower intervals are controlled by (5). Thus \(\operatorname{Dom}(1+H)^s\) lies in both domains, with a constant that can depend on \(M\).

Polynomial growth is more than is needed for exponential damping. If \(c(E)=e^{o(E)}\), (2) remains subexponential, and decomposition into unit energy intervals proves

\[
a e^{-tH},\ b e^{-tH}\in B(\mathcal H),\qquad t>0.
\tag{7}
\]

These statements concern the chosen Hamiltonian. A gapped Minkowski translation-energy bound alone does not give the radial damped point-field estimate used by [bounded insertion](bounded-insertion-positivity.md). Once a uniform unfiltered Schwartz-test bound is obtained, the radial continuation below supplies that estimate without a further Gaussian assumption.

## Sublinear self-control

There is a useful alternative that does not first require a numerical bound for \(q\). Suppose instead that for \(\|u\|=1\), \(u\in\mathcal C_{<L}\),

\[
q(u)\leq A(L)+B(L)(1+\|bu\|^2)^\theta,
\qquad 0\leq\theta<1,
\tag{8}
\]

where \(A,B\) are nonnegative, nondecreasing, right-continuous finite functions. The homogeneous version multiplies the first term by \(\|u\|^2\) and the second by \(\|u\|^{2(1-\theta)}\), with \(1\) inside the parentheses replaced by \(\|u\|^2\).

After the lower-energy creation bound is known, (3) controls \(a\). Since \(\theta<1\), the scalar inequality

\[
x\leq x_{\mathrm{prev}}+A+B(1+x)^\theta
\tag{9}
\]

has a finite maximal nonnegative solution. This already gives a uniform bound for \(b\) on the next core interval, so the induction does not assume that the next supremum is finite. Set that bound to be the larger of the previous bound and the maximal solution.

For \(x\geq y\geq0\),

\[
(1+x)^{1-\theta}-(1+y)^{1-\theta}
\leq(x-y)(1+x)^{-\theta}.
\tag{10}
\]

This follows from \(r^{1-\theta}\geq r\), \(0\leq r\leq1\). Apply (10) to (9). Each descent step increases \((1+x)^{1-\theta}\) by at most \(A+B\). The endpoint procedure used above yields

\[
\boxed{
\|bP_{\leq E}^H\|^2
\leq
\left[1+\sum_{j=0}^{\lfloor E/\epsilon\rfloor}
\bigl(A(E-j\epsilon)+B(E-j\epsilon)\bigr)\right]^{1/(1-\theta)}-1.}
\tag{11}
\]

The annihilator is bounded by the corresponding expression at \(E-\epsilon\). If \(A+B=O((1+E)^p)\), the field cutoff norm is \(O((1+E)^{(p+1)/(2(1-\theta))})\). In particular, a commutator controlled linearly by the unknown creation norm has \(\theta=1/2\) and gives a polynomial bound without an antecedent field-energy bound.

The same argument works for a finite family \((a_i,b_i)\) with a common lowering gap when the right side of every (8) uses \(\max_i\|b_i u\|^2\). Take the maximum at each fixed input before the scalar estimate. A finite sum of norms can be substituted, changing the constant by a power of the family size. This size is unrelated to energy-space multiplicity.

A commutator closing on unrelated zero-transfer operators does not meet (8). Their norms must be controlled by an actual algebraic relation or included in a family for which the stated estimate is proved.

## Frequency summation

The frequency gap cannot simply be sent to zero in (2). Let \(f_k\) be dyadic negative-frequency pieces, with transfers in \([-2^{k+1},-2^{k-1}]\), and suppose one common exponent \(p\) satisfies

\[
c_{f_k}(E)\leq \beta_k(f)^2(1+E)^p.
\tag{12}
\]

Equation (6) implies absolute convergence of the field sum from \(\operatorname{Dom}(1+H)^{(p+1)/2+\eta}\) to \(\mathcal H\) if

\[
\boxed{\quad
\sum_{k\in\mathbb Z}(1+2^{-k/2})\beta_k(f)<\infty.
\quad}
\tag{13}
\]

Positive-frequency pieces use the adjoints. If the coefficient of \((1+E)^p\) in (12) is \(O(2^{k\alpha})\) as \(k\to-\infty\), the simple sufficient infrared condition is \(\alpha>1\). The Gaussian case has \(\alpha=2\delta\), recovering \(\delta>1/2\). A noncentral scaling law of the form

\[
c_{f_k}(E)\leq C2^{k\alpha}(1+2^{-k}E)^p
\tag{14}
\]

is weaker for small frequency: its sufficient infrared condition is \(\alpha>p+1\). The dependence on the incoming energy cannot be omitted from this rescaling. High-frequency decay must also make (13) finite, normally through the Fourier decay of the test and controlled test dependence of the commutator estimate.

For a continuous field on the whole Schwartz test space, require the sum in (13) to be bounded by a fixed finite Schwartz seminorm of \(f\), with one common graph exponent. Mere convergence for a single chosen test would not justify calling the eventual zero-transfer difference a tempered distribution.

Convergence in (13) constructs a field away from zero transfer. To identify it with the original closed field, a separate zero-transfer argument is necessary. For the scalar construction already available here, the following sufficient route uses no vacuum spectral-measure representation for the noncentral commutator.

* For fixed finite radial-energy probes, the actual Minkowski one-field coefficient is smooth and vanishes at Minkowski infinity, as in equation (21) of [the frequency-gap note](minkowski-frequency-bound.md). Therefore its smearing against any fixed translated Schwartz test tends to zero in the time-translation limit.
* Every individual dyadic band inherits this decay because it is an original field smearing. Time covariance makes its weighted operator norm unchanged by translating the test, since the spectral weight is a function of \(H\). Thus (13) allows dominated convergence over bands.
* The difference between the original field and the summed field is a tempered scalar distribution supported at zero time frequency. Its pairing with a translated test is a polynomial in translation time. Both terms tend to zero by the preceding steps, so this polynomial is zero.

The finite-radial domain \(\mathcal D\) is a graph core for every \(H_M^m\), not merely contained in its domain. Here is the needed argument. The finite-band estimates (7)–(8) of [the orbit-domain note](conformal-orbit-domain.md) make \(\mathcal D\) invariant under \(H_M\), dense, and composed of analytic vectors. For \(u\in\mathcal D\), its spectral measure \(\mu_u\) therefore has a positive exponential moment. Polynomials are dense in

\[
L^2\bigl((1+\lambda^{2m})\,d\mu_u(\lambda)\bigr).
\tag{G}
\]

Indeed, an orthogonal vector would define a finite signed measure with a smaller positive exponential moment and all moments zero; its Fourier transform is analytic in a strip, vanishes near zero by its Taylor coefficients, and hence is identically zero. Thus every compact spectral cutoff \(\chi(H_M)u\) is approximable in the \(H_M^m\)-graph norm by \(p_n(H_M)u\in\mathcal D\). Such cutoffs of vectors from \(\mathcal D\) are graph-dense in \(\operatorname{Dom}H_M^m\): first cut off an arbitrary graph-domain vector spectrally, then approximate it in Hilbert norm by \(\mathcal D\), using that a fixed compact spectral cutoff maps Hilbert norm boundedly into graph norm. This proves the assertion. Choosing an integer \(m\) above the exponent in (6) therefore extends the identified unfiltered scalar field to its original closed realization on \(\operatorname{Dom}H_M^m\).

## Radial continuation

Suppose the preceding descent, summation, and identification steps establish for a primary multiplet \(F\) an unfiltered bound

\[
\|\Phi_F(f)u\|\leq C_F p_F(f)\|(1+H_M)^m u\|,
\qquad u\in\operatorname{Dom}H_M^m,
\tag{R1}
\]

with one integer \(m\) and a finite Schwartz seminorm \(p_F\), independent of the incoming state. For tensors use the finite-component test sections and the prescribed adjoint convention. The following implication is independent of Gaussian four-point data.

The finite-band conformal-generator estimates give

\[
\|(1+H_M)^m u\|\leq C_m\|(1+D)^m u\|,
\qquad u\in\mathcal D.
\tag{R2}
\]

To justify the power estimate, the bandwidth-one property and the first-order generator bound imply \(\|(1+D)^jH_Mu\|\leq C_j\|(1+D)^{j+1}u\|\); weighting each input and output energy interval changes the first-order bound only by a constant because their energies differ by at most one. Iterate this inequality and expand \((1+H_M)^m\). No state-count estimate occurs.

On a fixed compact patch inside a Minkowski chart, the conformal inverse test map is continuous in finitely many derivatives. Equations (R1)–(R2) therefore bound the cylinder smearing on that patch by the \(D^m\)-graph norm. A finite angular patch cover and integer time translates give a global partition with uniform derivative bounds. Rotations and cylinder time translations commute with \(D\); summing the patch bounds with a summable time weight yields a finite cylinder Schwartz seminorm \(s_F\) such that

\[
\|T_F(g)u\|\leq C_F' s_F(g)\|(1+D)^m u\|,
\qquad u\in\mathcal D.
\tag{R3}
\]

This is exactly the input to the reproducing-test argument in [the radial point-field note](gaussian-radial-bound.md). For completeness, fix a component \(F_a\), a direction \(e\), a damping \(b>0\), and the entire incoming interval \([L,L+1)\). The rotation bound for its matrix coefficient is \(\ell\leq E+h+c_\rho\), with a fixed component-frame offset \(c_\rho\), as established in [the spin extension](spinning-gaussian-extension.md). Use the single test

\[
\widehat g_{L,a}(\omega,\Omega)
=\eta(\omega+L)e^{-b(\omega+L)}
K_{\omega+2L+c_\rho+4}(e,\Omega),
\tag{R4}
\]

with the fixed component selector understood. Here \(\eta=1\) on \([-1,\infty)\), \(\eta=0\) on \(( -\infty,-2]\), and \(K_R\) is the smooth angular reproducing kernel from that note. For every transition \(h\in[L,L+1)\to E\geq0\), \(\omega=E-h\) makes \(\eta=1\) and the angular cutoff larger than \(E+h+c_\rho\). Hence, as a canonical finite-input matrix identity,

\[
T_F(g_{L,a})P_{[L,L+1)}
=e^{-bD}F_a(e)e^{b(D-L)}P_{[L,L+1)}.
\tag{R5}
\]

All seminorms \(s_F(g_{L,a})\) grow polynomially in \(L\): the kernel and its derivatives have polynomial cutoff growth, and \(e^{-b(\omega+L)}\) controls the remaining positive-frequency tail. Equations (R3)–(R5), followed by the contraction \(e^{-b(D-L)}\) on the incoming interval, prove

\[
\boxed{
\|e^{-bD}F_a(e)P_{[L,L+1)}\|\leq C_{F,b}(1+L)^{M_F},
\qquad
e^{-bD}F_a(e)e^{-aD}\in B(\mathcal H)\quad(a,b>0).
}
\tag{R6}
\]

The second assertion follows by summing incoming unit intervals against their exponential damping. Constants are locally uniform for positive damping margins. Fixed angular or time derivatives modify (R4) only by additional polynomial factors, so finite descendants obey the same type of bound. Conformal radial scaling then gives bounded canonical transfers across every annulus with positive inner and outer margins.

Consequently [bounded-insertion positivity](bounded-insertion-positivity.md) applies to any adjoint-closed class of multiplets meeting (R1), including a class obtained through the present noncentral commutator hypotheses. Every mixed finite reflection Gram matrix on words with at most two insertions outside that class is positive, with no restriction on the number of insertions from the class; the prescribed single-pair OPE identifies its actual correlators. If every primary multiplet satisfies these hypotheses, the fixed all-point positivity proposition follows. The remaining generic task is to prove the test-uniform unfiltered estimate (R1), not an additional Gaussian-dependent conversion from (R1) to point or annular bounds.

## Algebraic mechanism

Several mechanisms would supply (1) or (8) without assuming the desired field bound.

**Geometric conformal closure.** If a smeared commutator form is a finite linear combination of the identity and the already constructed geometric conformal generators, their representation-theoretic bounds give \(c_f(E)=O(1+E)\) for \(H=D\). The elementary example is

\[
[D,K_e]=-K_e,\qquad K_e^*=P_e,\qquad
[K_e,P_e]=2D.
\tag{15}
\]

Equation (2), with \(c(E)=2E\) and \(\epsilon=1\), yields linear cutoff norms for \(P_e,K_e\). These are globally defined symmetry generators, requiring no local stress tensor. For a local CFT field, however, an identity reducing its form commutator to these specific geometric generators would still have to be proved. Closure on a charge that merely transforms like a conformal generator is insufficient; [the charge note](charge-algebra.md) explicitly distinguishes such charges from the geometric action.

**Acyclic field closure.** Suppose a field's smeared commutator is a finite sum of form matrix elements of previously controlled fields, with continuous bilinear maps from the two original tests to their output tests. Cauchy–Schwarz then gives (1) from those preceding field estimates. This is a genuine inductive mechanism if the dependence graph of the field classes is acyclic and begins at bounded operators, geometric generators, or an established Gaussian sector. A finite OPE primary list alone does not give the required smearing maps or this acyclic structure.

**Finite self-closure.** A finite family whose commutator is linear in the same field norms can meet (8) with \(\theta=1/2\). Equation (11) then closes the estimate without a prior field-energy bound. The substantive task is to handle zero-transfer outputs and to establish a uniform bound on the associated test maps. An exact single-frequency commutator preserves energy, so it cannot literally close on nonzero-frequency modes alone.

**Compact root positivity.** There is a concrete noncentral algebraic template in positive-energy affine \(\mathfrak{su}(2)\), outside the present \(d\geq3\) input class. Let the central level be \(k\), let negative modes cost positive integer energy, and let \(J_0^3\) be the Cartan charge. On a joint positive-mode vacuum \(u\), the two opposite-root adjoint identities give

\[
\|J^-_{-1}u\|^2=\langle u,(k+2J_0^3)u\rangle,
\qquad
\|J^+_{-1}u\|^2=\langle u,(k-2J_0^3)u\rangle.
\tag{16}
\]

Zero modes preserve this lowest space, so positivity and the finite-dimensional unitary \(\mathfrak{su}(2)\) representation bound its spin by \(k/2\). Negative modes change charge by at most one and cost at least one energy unit. Positive-energy orthogonal-complement induction and the PBW ordering therefore give

\[
|J_0^3|\leq k/2+H
\tag{17}
\]

on the algebraic finite-energy domain, independently of the number of lowest spaces or their multiplicity. The noncentral current commutator consequently has \(c(E)=O(1+E)\). This derivation uses positivity of finite mode images and the graded Lie algebra, not a stress-tensor energy identity. It illustrates the kind of paired positivity needed for a bilocal algebra; it is not imported as an assumption or theorem about the source's general higher-dimensional CFT.

**Noncompact closure needs an energy relation.** An isolated \(\mathfrak{su}(1,1)\) algebra does not have the compact-root mechanism. On \(|m\rangle\), \(m\geq0\), put

\[
a|m\rangle=\sqrt{m(2\kappa+m-1)}|m-1\rangle,
\qquad H|m\rangle=(h+\epsilon m)|m\rangle.
\tag{18}
\]

Then \([a,a^*]|m\rangle=2(\kappa+m)|m\rangle\), with positive inner product and exact gap \(\epsilon\), while the lowest weight \(\kappa>0\) is unrelated to \(h\geq0\). A direct sum with \(\epsilon=1\), \(h_n=n\), and \(\kappa_n=e^{n^2}\) has locally finite positive energy but superexponential commutator norm at the ground energies. This is only a graded Lie representation, not a conformal field hierarchy. It shows that noncentral Lie closure must either identify its intrinsic Hamiltonian with the geometric one, prove an operator comparison, or impose an additional representation constraint through other commutators. The missing relation cannot be replaced by local finiteness.

The current parallel bilocal route is a plausible place to seek this relation: an exact harmonic bilocal algebra may have enough opposite-root modes to constrain its lowest sectors, or may identify an intrinsic positive Hamiltonian with \(D\). The single oscillator-type subalgebra (18) would not suffice. There is also a concrete closure caution from that route: for a weighted free bilinear \(J\propto\sum_i a_i\phi_i^2\), its extracted harmonic bilocal has weights \(a_i^2\), while the latter's commutator produces weights \(a_i^4\). Thus even an exact selected free-bilinear four-point kernel need not close on one bilocal; a power tower or a further algebraic saturation condition must be handled.

## OPE boundary

For a scalar field of dimension \(\delta\), a typical homogeneous primary contribution to its Euclidean self-OPE has the local form

\[
(z^2)^{(\Delta-2\delta-\ell)/2}H_\ell(z),
\tag{19}
\]

where \(H_\ell\) is harmonic homogeneous of degree \(\ell\). On a timelike ray its two boundary values differ by a factor proportional to

\[
2i\sin\!\left(\frac{\pi}{2}(\Delta-2\delta-\ell)\right).
\tag{20}
\]

This can be nonzero even when the Euclidean term vanishes to arbitrarily high positive order at the origin. Thus finitely many Euclidean singular terms do not imply that only finitely many fields contribute to the Lorentzian commutator. The Gaussian argument worked because its nonidentity remainder was holomorphic in a common complex source neighborhood, a much stronger statement than boundedness or a finite-order zero. Light-cone boundary values and descendant resummation also need their own justified test maps.

Higher-dimensional rational/Huygens frameworks do have stronger finite-pole structures, but the literature derives them with extra global conformal and Wightman hypotheses; see [Nikolov–Todorov, abstract and Section 1](https://arxiv.org/abs/math-ph/0405005v2). They cannot simply be assigned to the weak input class. Likewise [Carpi–Tomassini's extension theorem](https://arxiv.org/abs/2303.14097v2) starts with an energy-bounded unitary VOA subalgebra containing the conformal vector and additional extension hypotheses; it is a useful structural analogy, not a shortcut through the present missing implication.

The precise new target is therefore a controlled noncentral commutator on the existing one-field core, preferably obtained from an exact finite or bilocal algebra with a proved relation to geometric energy. Once its incoming-energy and test-frequency dependence are known, (2), (11), and (13) provide the required descent and summation steps without a multiplicity assumption.
