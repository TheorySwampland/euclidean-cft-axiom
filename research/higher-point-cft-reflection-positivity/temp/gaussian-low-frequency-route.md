# Low-frequency continuation target

Working memo, 2026-11-15, retained as the original proposal. Both estimate steps are now completed in [the Gaussian smeared-field theorem](../work/gaussian-smeared-bound.md) and [the radial point-field theorem](../work/gaussian-radial-bound.md). The subsequent [bounded-insertion proof](../work/bounded-insertion-positivity.md) establishes the restricted all-length positivity consequence. Prospective language below records the route before those proofs; the linked notes give the current statements and limitations.

## Completed unfiltered estimate

For an exact Gaussian self-four-point scalar, write \(H=H_M\). A frequency band \(\epsilon\leq|\omega|\leq4\epsilon\), split into its two signs, has

\[
\|\Phi(f_\epsilon)P_{\leq E}^{H}\|
\leq C\sqrt{1+E/\epsilon}\,b_\delta(f_\epsilon),
\qquad
b_\delta(f)^2=\|\Phi(f)\Omega\|^2+\|\Phi(\overline f)\Omega\|^2.
\]

Dyadic decomposition of incoming energy and Cauchy–Schwarz should give

\[
\|\Phi(f_\epsilon)u\|
\leq C(1+\epsilon^{-1/2})b_\delta(f_\epsilon)
\|(1+H)u\|.
\]

The input dyadic sum is \(\sum_j2^{j/2}\|P_{[2^j,2^{j+1})}u\|\), bounded by a constant times \(\|(1+H)u\|\). Closedness then extends the estimate to \(\operatorname{Dom}H\).

For the generalized-free vacuum measure, \(\mu_\delta(0<p^0<\epsilon)=O(\epsilon^{2\delta})\). Thus a dyadic low-frequency piece of a fixed Schwartz test has \(b_\delta(f_\epsilon)=O_f(\epsilon^\delta)\). The sum of the displayed field bounds converges at zero for \(\delta>1/2\); high frequencies are harmless by Schwartz decay. This would define a map \(A(f):\operatorname{Dom}H\to\mathcal H\) with a linear \(H\)-graph bound and a fixed Schwartz seminorm in \(f\).

The important remaining identification is \(A(f)u=\Phi(f)u\) for original finite radial-energy inputs. Agreement holds when the test Fourier support stays away from zero, so their scalar difference has time-frequency support at zero and is polynomial under time translation of a test.

For each fixed nonzero frequency band, the field estimate makes a matrix element continuous in the vacuum one-particle \(L^2\) norm. Riesz representation and the absolutely continuous energy marginal of \(\mu_\delta\) should make its translated matrix element tend to zero by Riemann–Lebesgue. The dyadic bounds are summable uniformly in the translation parameter, so the full \(A(f_t)\) matrix element also tends to zero. The original \(\Phi(f_t)\) matrix element between finite radial-energy probes tends to zero by equation (21) of the Minkowski note. Their polynomial difference must then vanish.

These passages are now justified in the linked theorem. The case \(\delta=1/2\), possible here only at the three-dimensional free-scalar bound, has a different answer: the same Minkowski-energy graph bound fails for generic smearings, as an explicit coherent-state sequence shows. Its radial point bound is covered separately by [the harmonic argument](../work/free-scalar-transfer.md).

## Completed radial point estimate

The relation \(\|H_Mu\|\leq C\|(D+1)u\|\) would turn the preceding bound into a radial-energy estimate for compactly supported cylinder tests. Translate and rotate one compact patch to cover the cylinder; time translations and sphere rotations commute with \(D\), so a partition of unity should give a single fixed Schwartz seminorm \(p_N\) with

\[
\|\psi_C(f)u\|\leq C p_N(f)\|(D+1)u\|.
\]

To recover a radially damped point field without counting incoming states, use one common test for the whole input interval \([L,L+1)\). For an output energy \(E\) and input energy \(h\) in that interval, the time frequency is \(\omega=E-h\), and the angular harmonic degree of the matrix coefficient is at most \(E+h\). This follows from the rotation-spin bounds at energies \(E,h\).

Choose a smooth spherical reproducing kernel \(\mathcal K_R(e,\Omega)\) that is exactly the identity on harmonics of degree at most \(R\) and cuts off above \(2R\). A candidate Fourier-space test is

\[
\widehat f_L(\omega,\Omega)
=\eta(\omega+L)e^{-b(\omega+L)}
\mathcal K_{\omega+2L+4}(e,\Omega),
\]

where \(\eta=1\) on \([-1,\infty)\) and vanishes below \(-2\). The kernel radius is positive on the support. It reproduces every actual matrix coefficient in the input interval and should give

\[
\psi_C(f_L)P_{[L,L+1)}
=e^{-bD}\psi(e)e^{b(D-L)}P_{[L,L+1)}.
\]

All Schwartz seminorms of \(f_L\) should grow polynomially in \(L\), for fixed \(b>0\): shift to \(v=\omega+L\geq-2\), use exponential decay in \(v\), and use polynomial bounds for the finite spherical kernel and its derivatives. This would prove a polynomial operator bound on \(e^{-bD}\psi(e)P_{[L,L+1)}\), with no multiplicity factor.

The kernel normalization, angular representation bound, test-space estimates, and passage from the interval identity to the bounded annular operator are now written out in the radial theorem. This solves the incoming-energy problem for the Gaussian-four-point scalar class; the general field problem remains open.

## Subsequent question

The bounded-insertion theorem now implements this step. It proves positivity for an open family obtained by adding any number of controlled insertions outside an established two-word state, identifies its products with the actual correlators by single-pair OPE induction, and then propagates the result analytically.

Gaussian rigidity could next be approached using the global Minkowski commutator on the field-invariant smooth-energy domain. Frequency-gapped creation and annihilation parts should give Wick vacuum products there, followed by the summable low-frequency limit. The remaining identification is specifically between those Minkowski operator products and the prescribed Euclidean scalar hierarchy; the radial products and their restricted reflection positivity have now been identified.
