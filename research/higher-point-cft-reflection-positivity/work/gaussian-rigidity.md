# Gaussian rigidity from the self-four-point function

Status: a restricted rigidity theorem under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. A real scalar whose self-four-point function is exactly generalized free has the Gaussian scalar-only hierarchy at every insertion number. The proof combines the established commutator and energy bounds with a direct identification of its Minkowski vacuum products and radial Euclidean products. No all-point Wightman reconstruction theorem is assumed. Arbitrary mixed-field reflection positivity remains unresolved.

The subsequent [spinning extension](spinning-gaussian-extension.md) proves the corresponding result for an adjoint-closed bosonic tensor multiplet whose complete tensor four-point kernel is Gaussian. Its additional work controls the conformal-frame boost and matrix spectral measure.

The later [mixed spectral restriction](gaussian-spectral-restriction.md) derives the full scalar radial transition rule \(E-h=\pm(\delta+\ell+2n)\) on arbitrary incoming modules. Every mixed pair \(\psi\times A\) has separated accessible energy classes. The subsequent [factorization theorem](gaussian-factorization.md) then proves the full oscillator and all-point residual decomposition inside the original hierarchy.

## Statement and input

Let \(\psi\) be a real scalar primary of dimension \(\delta\geq(d-2)/2>0\), normalized by

\[
C(x,y)=\langle\psi(x)\psi(y)\rangle=|x-y|^{-2\delta}.
\]

Suppose its actual self-four-point function is the sum of the three products of \(C\). Then its prescribed separated Euclidean functions obey

\[
\boxed{
\begin{aligned}
\langle\psi(x_1)\cdots\psi(x_{2m})\rangle
&=\sum_{\mathfrak m\text{ a perfect matching}}
\prod_{(i,j)\in\mathfrak m}C(x_i,x_j),\\
\langle\psi(x_1)\cdots\psi(x_{2m+1})\rangle&=0.
\end{aligned}
}
\tag{1}
\]

Finite derivatives give the corresponding assertion for descendants of these elementary insertions. This theorem concerns the scalar-only hierarchy; it does not assert a tensor factorization of every other local field.

For \(\delta=1/2\), necessarily the three-dimensional free scalar, the earlier [harmonic theorem](polyharmonic-positivity.md) already proves (1). For \(\delta>1/2\), use the following established results:

* The original closed Minkowski field \(\Phi(f)\) has a positive translation Hamiltonian \(H\), an invariant domain \(\mathcal D_\infty(H)\), and a c-number operator commutator on that domain, by [the smeared theorem](gaussian-smeared-bound.md).
* Its vacuum two-point measure is the generalized-free measure, and frequency-gapped negative-frequency smearings annihilate the vacuum, by [the frequency theorem](minkowski-frequency-bound.md).
* The original cylinder field \(T_f\) obeys a linear radial-energy test bound and bounded annular point transfers, by [the radial theorem](gaussian-radial-bound.md).
* Products of those bounded transfers reproduce the prescribed Euclidean scalar hierarchy on a nested open configuration set, by [bounded-insertion positivity](bounded-insertion-positivity.md).

The last item supplies the higher-correlator identification missing from a bare operator construction.

## Wick products in Minkowski space

First take Schwartz tests whose time-frequency supports avoid zero. Split each into its strictly negative and strictly positive parts. With the Fourier convention used in the preceding notes, the negative part lowers energy and annihilates \(\Omega\). The positive part has zero vacuum bra, by adjointness and the same annihilation statement for its conjugate.

All successive products exist on \(\mathcal D_\infty(H)\). Move the negative-frequency part of the first field through the remaining factors. Its commutator with each is a scalar, and its final action on the vacuum is zero. Evaluating that scalar in the vacuum identifies it with the ordered vacuum two-point function. Therefore

\[
\begin{aligned}
\langle\Omega,\Phi(f_1)\cdots\Phi(f_n)\Omega\rangle
=\sum_{j=2}^n
C_M(f_1,f_j)
\langle\Omega,\Phi(f_2)\cdots
\widehat{\Phi(f_j)}\cdots\Phi(f_n)\Omega\rangle,
\end{aligned}
\tag{2}
\]

where the remaining factors retain their order. The hat means omission, and \(C_M(f,g)=\langle\Omega,\Phi(f)\Phi(g)\Omega\rangle\). Iteration gives the Wick formula for these tests, including zero odd moments. Only the already proved operator commutator and its common domain are used.

To remove the frequency gap, take the smooth dyadic partition \(\chi_k\) from the smeared theorem and put

\[
\widehat f^{(K)}(p)=\sum_{|k|\leq K}\chi_k(p^0)\widehat f(p).
\tag{3}
\]

Although this need not converge to \(f\) in Schwartz topology, it has the precise convergence needed for the fields. Bounded overlap and the summable dyadic estimates give, for every fixed \(j\),

\[
\mathcal Q_\delta\bigl(\partial_0^j(f-f^{(K)})\bigr)
\longrightarrow0.
\tag{4}
\]

Indeed, only dyadic indices within a fixed distance of the omitted tails contribute after another partition multiplier; their norms are dominated by the summable series for \(\partial_0^j f\). The vacuum spectral measure has no atom at zero, so its value at that single frequency causes no term.

The graph estimates of the smeared theorem imply, for every fixed integer \(r\),

\[
\Phi(f^{(K)})\longrightarrow\Phi(f)
\quad\text{as operators }
\operatorname{Dom}(1+H)^{r+1}\longrightarrow
\operatorname{Dom}(1+H)^r,
\tag{5}
\]

in the corresponding graph operator norm. The approximating operator norms are uniformly bounded. A finite telescoping expansion, with one energy power reserved for each field, consequently gives convergence of every finite vacuum product. The two-point functions converge as well. Taking the limit in the gapped Wick formula proves it for all Minkowski Schwartz tests.

This establishes Gaussian Minkowski vacuum products of the original closed field. The remaining sections identify them with the original Euclidean functions rather than assuming that identification.

## A cylinder product domain and its spectrum

The radial test estimate is

\[
\|T_f u\|\leq C s(f)\|(1+D)u\|.
\tag{6}
\]

Differentiate the closed cylinder time covariance exactly as in the Minkowski domain argument. The right side of the covariance identity is differentiable in the \(D\)-graph norm, so no domain for the differentiated left side is assumed in advance. Iteration gives finite continuous test seminorms \(s_r\) such that

\[
\|(1+D)^r T_f u\|
\leq C_r s_r(f)\|(1+D)^{r+1}u\|.
\tag{7}
\]

Thus \(\mathcal D_\infty(D)=\bigcap_r\operatorname{Dom}D^r\) is invariant under every cylinder Schwartz smearing. The vacuum products

\[
W_n^C(f_1,\ldots,f_n)
=\langle\Omega,T_{f_1}\cdots T_{f_n}\Omega\rangle
\tag{8}
\]

are continuous multilinear functionals and hence tempered time distributions with smooth angular test variables. These are products on a proved common domain.

Insert \(P_\Lambda=P_{\leq\Lambda}^D\) between successive fields. It is a contraction in every \(D\)-graph norm. Equation (7) therefore gives uniform product seminorm bounds, independent of \(\Lambda\), and strong convergence on the relevant smooth-energy domains gives

\[
W_{n,\Lambda}^C\longrightarrow W_n^C
\quad\text{as distributions.}
\tag{9}
\]

One can first check convergence on tensor products of tests; their density and the uniform bounds extend it to the full test space.

For fixed angular tests, the finite-cutoff expression is a finite sum

\[
\sum_{E_1,\ldots,E_{n-1}\geq0}
c_{E_1,\ldots,E_{n-1}}
\exp\left[-i\sum_{j=1}^{n-1}E_j(t_j-t_{j+1})\right].
\tag{10}
\]

The cutoffs restrict all intermediate energies to a finite set. Vacuum invariance makes the limiting distribution independent of the common time translation. In the difference variables \(s_j=t_j-t_{j+1}\), its Fourier support is therefore contained in

\[
[0,\infty)^{n-1}.
\tag{11}
\]

This follows from (9), because each finite spectral sum has that support. No positivity of unknown higher-point distributions is being used to infer it.

## Local equality determines the positive-energy distribution

Choose a time interval \(J\) and an angular ball \(B\) whose closed product lies inside one Minkowski chart. A cylinder test supported there is the conformal transform of a compactly supported Minkowski test. The two original closed fields agree under that transformation. Their products on the vacuum agree as well: starting with \(\Omega\), each successive vector belongs to both relevant smooth-energy domains, since each is invariant under its version of the same field.

The Minkowski Wick formula thus identifies \(W_n^C\) with the Wick products of its cylinder vacuum two-point distribution on

\[
J^n\times B^n.
\tag{12}
\]

The Wick cylinder distribution also has the support (11). For example, a vacuum contraction between factors \(i<j\) contributes nonnegative frequency to each difference variable \(s_i,\ldots,s_{j-1}\), by the positive-energy expansion of the two-point function. Summing its pairings preserves this property.

We use the following elementary uniqueness statement: a tempered distribution on \(\mathbb R^q\) whose Fourier transform is supported in \([0,\infty)^q\) and which vanishes on a nonempty open box is zero.

Here is a direct proof. In one variable, convolve the distribution with a compactly supported smooth approximate identity of sufficiently small support. The resulting smooth function still has nonnegative Fourier support and vanishes on a smaller interval. Its Fourier–Laplace transform is holomorphic in the lower half-plane and continuous up to the real axis. Explicitly, after a smooth cutoff below frequency zero, its transform pairs the original tempered Fourier distribution with

\[
\widehat\rho_\epsilon(\omega)e^{-i\omega z},
\qquad \operatorname{Im}z<0.
\]

The multiplier is Schwartz on the supported half-line and converges in Schwartz topology as \(z\) approaches a real point. This verifies the boundary continuity. A continuous holomorphic function with zero boundary values on an interval extends by zero across that interval, by the elementary Morera gluing argument. Analytic uniqueness makes it zero throughout the lower half-plane. The convolved distribution is consequently zero; sending the approximate-identity width to zero proves the one-variable claim.

For several variables, smear all but the first variable with tests supported in their respective box intervals. The remaining distribution has nonnegative Fourier support and vanishes on the first interval, so the one-variable result makes it zero for every first-variable test. Now repeat for the second variable, with the first-variable test arbitrary, and continue. Tensor-product density proves the claim. The usual cone Fourier–Laplace framework is described in [Suwa–Yoshino, Theorem 4.4](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms110104.pdf); the needed local uniqueness has been proved here directly.

Apply this statement to the difference between the two cylinder distributions, after fixing arbitrary angular tests supported in \(B\). Condition (12) gives zero on an open box in the difference variables: keep their sizes sufficiently small and smear the common time inside \(J\). Their common spectral support (11) then gives

\[
W_n^C=W_{n,\mathrm{Wick}}^C
\quad\text{for all real times and angular tests in }B.
\tag{13}
\]

This step only extends vacuum products. It asserts no global winding-sector commutator on arbitrary incoming states.

## Identification at ordered Euclidean radii

A tempered distribution with support (11) has a unique Fourier–Laplace transform at complex differences

\[
z_j=s_j-i a_j,\qquad a_j>0.
\tag{14}
\]

For the finite-cutoff functions (10), this is just the additional factor \(e^{-\sum_j a_jE_j}\). Their limits are the matrix products obtained by splitting each positive gap into two annular margins. The endpoint vectors are vacuum-to-field vectors with positive outgoing damping; every interior field has both incoming and outgoing damping and is bounded by the radial theorem. Strong convergence of the intervening spectral projections therefore proves convergence of these products.

This product limit is exactly the Fourier–Laplace transform of (9), not an alternative continuation. Multiply the Fourier distribution by a smooth function equal to \(e^{-\sum_j a_jE_j}\) near the positive orthant and vanishing sufficiently far on each negative side. That multiplier times \(e^{-iE\cdot s}\) is a Schwartz test. Distributional convergence in (9) evaluates directly on this test, giving the same finite-cutoff limit. Consequently (13) identifies the damped products with their Wick values at every (14).

Put \(r_j=e^{\tau_j}\), with \(\tau_1>\cdots>\tau_n\), and take

\[
z_j=-i(\tau_j-\tau_{j+1}).
\]

The bounded-insertion theorem identifies this canonical radial product with

\[
\left(\prod_{j=1}^n r_j^\delta\right)
\langle\psi(r_1\Omega_1)\cdots\psi(r_n\Omega_n)\rangle.
\tag{15}
\]

One explicit way to obtain this particular product identification is to include the identity as an extra insertion at zero. Fuse it with the innermost \(\psi\). Their ordinary pair vector is the one-field state, which equals the first damped annular map applied to \(\Omega\), by the known low-point matrix entries. All remaining insertions are bounded annular maps. The original correlator is unchanged by that identity insertion, so the bounded-insertion theorem gives precisely (15), including the innermost field action on the vacuum.

A common shift of all \(\tau_j\), using vacuum dilation invariance, puts the configuration inside the unit reflection ball if needed. Its two-point factors have exactly the same radial conformal factors. Equation (13) and the Fourier–Laplace identification therefore prove (1) when the radii are strictly ordered and all angles lie in \(B\).

Angular test equality gives point equality there, since the separated Euclidean functions are smooth. This is a nonempty open set of Euclidean configurations. Both the prescribed function and the Wick function are real analytic on the connected separated configuration space, so analytic uniqueness proves (1) everywhere. No arbitrary-spin or arbitrary-field Lorentzian reconstruction has entered the argument.

## Consequence for the remaining question

An admissible completion with an exact generalized-free self-four-point scalar cannot add a non-Gaussian higher term to that scalar's own hierarchy. In particular, the covariant pair-regular higher kernels recorded earlier cannot occur as a first scalar-only deviation while preserving the exact weak axioms and that four-point function.

The [finite-prefix construction](gaussian-prefix-positivity.md) now applies at every degree. It forces the entire algebraic space of local Wick jets of \(\psi\), with its Gaussian two-point form, conformal action, and finite-degree pair closure. The restricted mixed positivity result extends to words containing any number of these Wick composites and at most two arbitrary other insertions. To see this without asserting an additional composite operator bound, replace each composite by its established finite point-splitting and subtraction expression. Before its collision limit, every term is a word of elementary \(\psi\) insertions with the same at most two exceptions, hence belongs to the positive family. The all-point regular point-splitting identities give the Gram-entry limits, and the cone of finite positive semidefinite matrices is closed. Successive composite limits suffice; no simultaneous OPE assumption is needed.

Mixed words containing arbitrarily many such scalars and at most two arbitrary other fields already have positivity by the bounded-insertion theorem. The present rigidity proof does not control words with three unrestricted fields, prove tensor factorization of the entire local algebra, or bound a general noncentral commutator. Those remain outside its scope and keep the full proposition unresolved.
