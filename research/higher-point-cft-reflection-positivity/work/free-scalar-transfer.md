# Transfer bound from a free scalar null equation

Status: an unconditional field-specific operator bound under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. For a scalar \(\varphi\) of dimension \(\nu=(d-2)/2\), harmonicity and the four-point single-pair OPE give oscillator relations on the original positive one-field Hilbert space. They imply a polynomial incoming-energy bound and bounded doubly damped fields. No positivity of arbitrary higher-point words is assumed. The unrestricted proposition remains unresolved.

The [polyharmonic positivity argument](polyharmonic-positivity.md) separately proves an all-point mixed-word consequence. The present purpose is to exhibit a concrete mechanism that controls the finite-level operator quantities from [the primary-band reduction](primary-band-transfer.md).

For a long scalar with an exact generalized-free four-point function, [pair-collision regularity](gaussian-four-point-route.md) survives with arbitrary spectators. The harmonic mode argument below does not yet extend to that case; its global commutator and operator bound remain unproved.

## Sector and finite domain

Use the finite positive dimension-zero central decomposition already established in [the local consistency note](cft-specific-route.md). Work first in one sector where \(\varphi\) is nonzero and normalize

\[
\langle\varphi(x)\varphi(y)\rangle=|x-y|^{-2\nu}.
\tag{1}
\]

The field is taken real. A complex scalar can be resolved into real components. Zero two-point directions are local null fields and decouple. At the end there are only finitely many sectors, so their finite normalization factors do not affect the existence of any bound.

Let \(\mathcal D\) be the algebraic finite-energy domain in the established one-field Hilbert space \(\mathcal H\). It contains all finite local primary/descendant states. Local finiteness makes each energy space finite dimensional. The scalar null identity gives

\[
\Box\varphi=0
\tag{2}
\]

in every separated correlator.

Choose real spherical harmonics \(Y_{\ell m}\), orthonormal with respect to standard area measure on \(S^{d-1}\), and put

\[
\omega_\ell=\nu+\ell,\qquad
c_\ell=\frac{\nu |S^{d-1}|}{\nu+\ell}.
\tag{3}
\]

The scalar Green-kernel expansion is

\[
|r\Omega-s\Omega'|^{-2\nu}
=\sum_{\ell,m}c_\ell
r_<^\ell r_>^{-\ell-2\nu}
Y_{\ell m}(\Omega)Y_{\ell m}(\Omega').
\tag{4}
\]

This follows by separating the harmonic equation on a sphere and matching the fundamental-solution jump; the \(\ell=0\) coefficient is fixed by the area normalization. Equivalently, it is the Gegenbauer generating function together with the spherical-harmonic addition formula.

## Finite-energy mode

For a homogeneous input \(u\in\mathcal D\) of energy \(E_u\), every matrix element \(\langle q|\varphi(r\Omega)|u\rangle\) is homogeneous in \(r\) and harmonic. Its only degree-\(\ell\) possibilities are \(r^\ell\) and \(r^{-\ell-2\nu}\). Define modes on \(\mathcal D\) by the matrix identity

\[
\varphi(r\Omega)
=\sum_{\ell,m}\sqrt{c_\ell}Y_{\ell m}(\Omega)
\left(r^\ell a_{\ell m}^{\dagger}
+r^{-\ell-2\nu}a_{\ell m}\right).
\tag{5}
\]

The energy shifts are

\[
[D,a_{\ell m}^{\dagger}]=\omega_\ell a_{\ell m}^{\dagger},
\qquad
[D,a_{\ell m}]=-\omega_\ell a_{\ell m}.
\tag{6}
\]

Each individual mode takes a finite-energy input into one finite-dimensional energy space, so it is an actual endomorphism of \(\mathcal D\). If \(\omega_\ell>E_u\), the annihilation mode kills \(u\). No undamped point vector is required to define a mode.

For a harmonic function \(f\), write \(f_{\ell m}(r)=\int Y_{\ell m}(\Omega)f(r\Omega)\,d\Omega\). The two coefficient extractors are explicitly

\[
\begin{aligned}
L_{\ell m}^{+}f
&=\frac{r^{-\ell}}{2\omega_\ell\sqrt{c_\ell}}
\left(r\partial_r+\ell+2\nu\right)f_{\ell m}(r),\\
L_{\ell m}^{-}f
&=\frac{r^{\ell+2\nu}}{2\omega_\ell\sqrt{c_\ell}}
\left(\ell-r\partial_r\right)f_{\ell m}(r).
\end{aligned}
\tag{7}
\]

They are independent of \(r\) inside an annulus where \(f\) is harmonic, and are continuous functionals of its Cauchy data on one compact sphere. Equation (7) extracts \(a^\dagger\) and \(a\), respectively. Radial Hermiticity \(\varphi(r\Omega)^*=r^{-2\nu}\varphi(r^{-1}\Omega)\) gives the indicated adjoint relation on \(\mathcal D\).

## Commutator from the four-point singularity

For fixed finite-energy \(u,v\), consider

\[
G(x,y)=\langle v|\varphi(x)\varphi(y)|u\rangle,
\tag{8}
\]

with the input at zero and the probe at infinity. Take \(x,y\) in an annulus avoiding these two insertions. The two \(\varphi\) fields have only the identity singularity in their mutual OPE, as proved in the companion note. Therefore

\[
H(x,y)=G(x,y)-|x-y|^{-2\nu}\langle v,u\rangle
\tag{9}
\]

extends across \(x=y\) and is harmonic in both variables on the product annulus.

For clarity about convergence in this step, the \(\varphi\varphi\) OPE has the separated energy set \(\{0\}\cup\{2\nu+\ell:\ell\geq0\}\). Its nonidentity homogeneous terms are regular harmonic polynomials. The derived separated-spectrum spectator estimate and source normality give a locally normal regular expansion with the fixed descendants \(u,v\) as spectators. Thus subtracting (1) leaves a jointly analytic remainder near every diagonal point. Away from the diagonal this is the original analytic four-point function. No higher-point Hilbert interpretation is used.

For \(|x|>|y|\), applying \(L_i^-\) in \(x\) and \(L_j^+\) in \(y\) to (8) gives \(\langle v,a_i a_j^\dagger u\rangle\). Reversing the radial order gives \(\langle v,a_j^\dagger a_i u\rangle\). These identifications use the single-pair OPE against a fixed mode: after the inner extraction, (6) selects one finite energy space. Thus no simultaneous infinite mode sum is involved.

The contribution of \(H\) to the difference is zero, because each extractor in (7) may be moved through the other's radius while staying in a harmonic product annulus. For the explicit kernel (4), the first order gives \(\delta_{ij}\), and the reverse order gives zero. The same argument with two regular or two singular extractors has zero jump. Hence, on \(\mathcal D\),

\[
\boxed{
[a_i,a_j^\dagger]=\delta_{ij}I,
\qquad [a_i,a_j]=[a_i^\dagger,a_j^\dagger]=0.
}
\tag{10}
\]

These are consequences of harmonicity, the identity pole, crossing of the common four-point function, and the already positive finite-energy domain. They are not imposed as an additional canonical-quantization axiom.

## Positive-energy oscillator decomposition

The relations have a particularly simple representation because every \(a_i\) lowers the nonnegative energy by \(\omega_i\geq\nu>0\). On each finite-energy space the number operators \(N_i=a_i^\dagger a_i\) are commuting positive Hermitian matrices. Only finitely many \(i\) can act nontrivially there.

Their joint eigenvalues are nonnegative integers. To see this without assuming a Fock representation, repeatedly apply a fixed annihilation operator to a number eigenvector. The energy eventually becomes negative unless the chain terminates. The relation \([N_i,a_i]=-a_i\), positivity, and the last nonzero vector force the initial eigenvalue to be an integer. The norm recursion is the usual factorial recursion following from (10).

Lowering all occupied modes yields a nonzero vector in

\[
\mathcal K=\bigcap_i\ker a_i.
\]

Its energy is \(E-\sum_i\omega_i n_i\geq0\). Conversely, normalized creation monomials over such vectors are orthogonal by (10), and the finite-energy argument exhausts \(\mathcal D\). Completion therefore gives

\[
\mathcal H\simeq\mathcal F_s(\mathfrak h_\varphi)\otimes\mathcal K,
\qquad
D=d\Gamma(d_1)\otimes I+I\otimes D_{\mathcal K},
\qquad D_{\mathcal K}\geq0,
\tag{11}
\]

where \(d_1\) has eigenvalues \(\omega_\ell\) with spherical-harmonic multiplicity. In particular, for the total oscillator number \(N\),

\[
\nu N\leq D.
\tag{12}
\]

Equation (11) is a decomposition of the original one-field Hilbert space and the scalar mode action. It does not assert reflection positivity of arbitrary correlators of the remaining fields, nor does it assume that their higher-point functions have already been reconstructed on \(\mathcal K\).

## Damped point field

At a fixed unit direction \(e\), let \(h_e\) be the formal one-particle evaluation vector with components \(\sqrt{c_\ell}Y_{\ell m}(e)\). Its damped versions are genuine vectors, with

\[
\kappa_t^2:=\|e^{-td_1}h_e\|^2
=e^{-2\nu t}(1-e^{-2t})^{-2\nu},
\qquad t>0.
\tag{13}
\]

Equation (13) follows from (4) at equal directions. On \(\mathcal D\), the damped version of (5) agrees with
\(a^\dagger(h_e)+a(h_e)\): the creation sum converges after outgoing damping, while only finitely many annihilation modes can act on each input. Equality of all finite one-field probe coefficients identifies this with the actual two-field Hilbert vector.

For \(a,b>0\), commuting the damping through creation and using (12) gives

\[
\begin{aligned}
\|e^{-bD}a^\dagger(h_e)e^{-aD}\|
&\leq \kappa_b\sup_{n\geq0}\sqrt{n+1}\,e^{-(a+b)\nu n}.
\end{aligned}
\tag{14}
\]

The annihilation estimate is the adjoint of the same estimate with \(a,b\) interchanged. Consequently,

\[
\boxed{
\|e^{-bD}\varphi(e)e^{-aD}\|
\leq(\kappa_a+\kappa_b)
\sup_{n\geq0}\sqrt{n+1}\,e^{-(a+b)\nu n}<\infty.
}
\tag{15}
\]

This bound is uniform over every incoming primary, descendant, and multiplicity sector. In contrast to the general transfer criterion, no unspecified primary-dependent four-point constant remains.

## Polynomial incoming-energy bound

The same argument is stronger when only the output is damped and the input energy is truncated. The creation part is at most

\[
\kappa_b\sqrt{E/\nu+1}
\]

on \(P_{\leq E}\mathcal H\). In the annihilation part, only one-particle energies at most \(E\) occur. If \(L=\lfloor E-\nu\rfloor\geq0\), then

\[
\|1_{[0,E]}(d_1)h_e\|^2
=\sum_{\ell=0}^{L}\binom{\ell+d-3}{d-3}
=\binom{L+d-2}{d-2}
\leq C_d(1+E)^{d-2}.
\tag{16}
\]

The annihilation norm is bounded by this vector norm times \(\sqrt{E/\nu}\); outgoing damping is a contraction. Thus

\[
\boxed{
\|e^{-bD}\varphi(e)P_{\leq E}\|
\leq C_{b,\varphi,d}(1+E)^{(d-1)/2}.
}
\tag{17}
\]

For the finite-level primary interval projection from [the band theorem](primary-band-transfer.md), all seed energies are below \(m+1+2(d-1)\). Therefore

\[
q_m(\varphi,b)\leq C_{b,\varphi,d}'(1+m)^{d-1}.
\tag{18}
\]

The same conclusion holds after restoring the finitely many central sectors and for a finite collection of scalar components. The constants may depend on their finite central normalizations, but not on incoming primary labels or spectral multiplicity.

## Correlator factorization on the mode vacuum

There is also an all-point statement about the algebraic mode-vacuum space \(\mathcal K\cap\mathcal D\). Associate each of its vectors with the corresponding finite local field \(A\). Every singular coefficient in \(\varphi(x)A(0)\) is an annihilation mode applied to \(A\), hence is zero as a one-field vector. All-point local-null decoupling makes that coefficient vanish with arbitrary spectators. The remaining expansion is regular harmonic near the insertion. The separated spectrum of this pair justifies the coefficient statement with arbitrary finite descendant spectators.

It follows that, for such fields \(A_1,\ldots,A_n\),

\[
\boxed{
G\bigl(\varphi(x_1),\ldots,\varphi(x_r),A_1(y_1),\ldots,A_n(y_n)\bigr)
=G_{\rm Wick}\bigl(\varphi(x_1),\ldots,\varphi(x_r)\bigr)
G\bigl(A_1(y_1),\ldots,A_n(y_n)\bigr).
}
\tag{19}
\]

To prove this, regard the left side as a harmonic function of \(x_1\). There is no singularity at any \(y_j\). Its only singularities are the identity Green kernels at the other \(x_i\). Subtract their Wick recursion terms. The difference extends to an entire harmonic function and decays at infinity by the primary transformation law of \(\varphi\), so it vanishes. Induction on \(r\) proves (19). No positivity of the \(A\)-correlator is used. Three-point Hermiticity with real \(\varphi\) shows that \(\mathcal K\cap\mathcal D\) is closed under the local adjoint: vanishing annihilation coefficients are carried to their complex conjugates.

Every finite-energy local field is a finite linear combination of creation monomials

\[
a_{i_1}^\dagger\cdots a_{i_s}^\dagger A,
\qquad A\in\mathcal K\cap\mathcal D,
\tag{20}
\]

by the finite-energy proof of (11). Each creation operation is precisely the regular harmonic OPE coefficient in (7). Its identity inside arbitrary correlators follows from the single-pair OPE, after exact-energy aggregation; extracting it leaves one finite energy space. Repeated extraction in (20) is a finite sequence of such operations, with the other insertions held separated at each step. It does not interchange two infinite OPE sums.

Applying these coefficient operations to (19) identifies the correlator of the fields (20) with the corresponding free Wick-composite correlator times the correlator of their \(\mathcal K\)-fields, extended by finite linearity. The regular extraction removes the free-field self-contractions at each composite insertion, as ordinary Wick ordering does. Thus the mode decomposition has an algebraic correlator factorization as well; it is not merely an equality of one-field norms.

In particular, full reflection positivity in this sector is equivalent to positivity of the original correlators restricted to arbitrary finite words of \(\mathcal K\)-fields. One direction is restriction. For the other, expand every test field by the finite decomposition (20). Its reflected Gram matrix is then a finite sum of tensor-product Gram forms: the free Wick factor is positive, and the remaining factor is positive by the stated restricted assumption. Descendants and compact smearing follow by the same finite-difference and approximation operations used elsewhere in this unit.

This equivalence does not settle positivity on \(\mathcal K\). Nor is a new independently admissible weak-CFT system on \(\mathcal K\) being asserted here: checking a newly chosen primary basis against the source's precise absolute \((k,n)\) grouping is a separate issue. The factorization and positivity reduction are statements inside the original hierarchy and do not require such a basis change.

## Scope and general obstruction

The subsequent [generalized-free factorization theorem](gaussian-factorization.md) extends the oscillator and all-point reduction to a long scalar with exact generalized-free self-four-point data. It uses the full mixed transition rule and the two cylinder frequency classes; residual-pair OPE induction replaces the harmonic Liouville argument.

This proves the previously missing interval-growth estimate for an insertion at the scalar unitarity bound. It also implies the primary-cutoff criterion for every triple containing such an insertion. The separate polyharmonic replacement argument proves the larger family of arbitrary words with at most two other fields.

The essential feature is the finite singularity of \(\varphi\varphi\): after subtracting its identity Green kernel, the four-point function is harmonic across the diagonal, so radial mode extraction has only the central jump (10). A generic scalar has no harmonic null equation. Its self-OPE can contain infinitely many noninteger homogeneities and does not supply this oscillator commutator or the number-energy inequality. Extending the mechanism to those fields remains open.
