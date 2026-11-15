# Radial separation and the missing spectral identification

Status: geometric reduction, 2026-11-15. Positive radial evolution supplies more structure than the first scalar seed proposal, but [the semigroup construction](semigroup-seed.md) shows that this additional abstract structure still does not decide the fixed CFT proposition.

## Radial convention

Use the conformal equivalence between the source's north–south quantization and quantization across the unit sphere. Sphere reflection includes inversion and the specified primary, tensor and adjoint factors; no new adjoint convention is introduced. The discussion can first be read for scalar primaries, with fixed tensor components carried by the same finite conformal factors.

For a primary word \(W\) whose points lie strictly inside the sphere, define its formal radial contraction by

\[
U_t W
=e^{-t\sum_a\Delta_a}
\left|\varphi_1(e^{-t}x_1)\cdots\varphi_n(e^{-t}x_n)\right\rangle,
\qquad t\geq0.
\]

This is a notation for transformed correlators when the word has more than two insertions. It is not assumed to be a Hilbert-space vector. Conformal covariance and reflection give

\[
B(U_tW',U_sW)=B(W',U_{t+s}W).
\]

Thus total-cluster contractions give matrix-valued Hankel kernels in \(t+s\). For words of length at most two, the established source Hilbert-space theorem identifies \(U_t\) with the bounded positive semigroup \(e^{-tD}\). Here \(D\) is the radial energy operator on the primary/descendant Hilbert space, with locally finite nonnegative spectrum.

## Pair expansion with a separating annulus

Inside each three-insertion word, choose a close pair and use the same normalized contraction parameter as in [the OPE reduction](ope-kernel-reduction.md):

\[
\widetilde W_a(r)=\sum_i r^{\lambda_i}v_{a,i}
\]

as a scalar OPE statement. Each grouped \(v_{a,i}\) is a finite sum of two-insertion words and therefore is an actual vector in the established low-point Hilbert space. The exponent is the exchanged primary dimension plus descendant level. Keep the source's finite grouping.

Now contract the whole word radially, including its spectator. For a positive annular separation \(\tau\), the coefficient Gram matrix is

\[
A_{bi,aj}(\tau)
=\langle v_{b,i},e^{-\tau D}v_{a,j}\rangle.
\]

The resulting higher-point kernel obeys

\[
\begin{aligned}
K_{ba}(s,r;\tau)
&=B(U_{\tau/2}\widetilde W_b(s),
      U_{\tau/2}\widetilde W_a(r))\\
&=\sum_i s^{\lambda_i}
  \left(\sum_j A_{bi,aj}(\tau)r^{\lambda_j}\right).
\end{aligned}
\]

The two OPE balls can be chosen with a strict common separation margin. Further radial contraction increases their separation from reflected points. The literal single-pair axiom then supplies the two scalar stages for all positive annular separations and for a common interval of close-pair parameters. Neither stage is a simultaneous double expansion.

For every finite coefficient vector \(c\), the lower-point spectral theorem gives

\[
c^*A(\tau)c
=\sum_E e^{-\tau E}
\left\|P_E\sum_i c_i v_i\right\|^2\geq0.
\]

In particular these finite quadratic forms are completely monotone functions of \(\tau\), and \(A(\tau)\) has the same fixed radial generator for all source indices. This information was absent from the original single-matrix counterexample.

## Why that extra information is insufficient abstractly

[The semigroup counterexample](semigroup-seed.md) realizes precisely a positive Hilbert-space semigroup with locally finite finite-multiplicity spectrum and these two absolutely convergent scalar stages for every positive separation, but gives a negative kernel diagonal for every separation. Its source exponents can be included in the same spectrum by an unused direct summand. It can also include an unused vacuum.

The source-index limits do not preserve the intermediate spectral content. In that example all coefficient matrix elements decay at large separation, while the summed higher kernel retains a nonzero contribution at zero energy. That contribution is not the matrix element of the genuine vacuum or any other intermediate Hilbert vector. Total radial Hankel stationarity by itself would not correct such a false spectral contribution.

This construction does not implement conformal primary/descendant intertwining, common three-point constants, or crossing. The full conformal group and the all-channel identities remain available to a CFT proof. A compact positive radial semigroup alone cannot replace them.

The later [one-field probe calculation](spectral-residue.md) gives a specific earlier failure: the semigroup example's source series diverges against its own ground-energy eigenvector. However, simply adding that coefficient identity and the indicated reverse fusion identity is still insufficient abstractly; [fusion-order-lemma.md](fusion-order-lemma.md) supplies a negative example satisfying both, with a Hilbert-valued coordinate limit. Those scalar identities do not control the common cutoff boundary.

## Precise remaining target

For an actual word \(W\), its pairings with finite-energy one-insertion states define coefficients \(c_A(W)\). Conformal covariance gives

\[
B(A,U_tW)=e^{-tE_A}c_A(W).
\]

The unresolved identification is

\[
B(U_tW',U_sW)
\stackrel{?}{=}
\sum_A e^{-(t+s)E_A}
\overline{c_A(W')}c_A(W),
\]

with enough convergence to preserve finite mixed Gram tests. This is the resummed repeated-OPE conclusion, not an available premise. The abstract semigroup example shows that merely knowing the correct coefficients at every finite intermediate energy does not justify the identity.

One possible approach is a quantitative crossing estimate that makes the single-pair reduced-word approximants bounded in the low-point Hilbert norm on an open configuration region. [The multichannel note](multichannel-route.md) proves that such boundedness already suffices by weak convergence. [The conformal transition bound](conformal-bound.md) identifies a concrete missing uniform estimate: control of the collision-asymptotic onset as the incoming primary energy increases.

Another possible approach is to derive a uniform annular clustering or spectral estimate which excludes contributions absent from the finite-energy coefficient data. The source explicitly leaves higher-point clustering unresolved along with positivity in Appendix B; it cannot be inserted as an axiom here.

Ordinary clustering would not be enough even as an added abstract assumption. Shifting the active semigroup generator by a positive constant multiplies its negative counterexample by a decaying exponential; the kernel then tends to zero while remaining negative. The [semigroup note](semigroup-seed.md) records this extension. Any successful spectral estimate must recover the actual intermediate coefficients, rather than only decay or support.
