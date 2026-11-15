# Generalized-free factorization inside the original hierarchy

Status: a reduction theorem under the exact weak axioms, obtained on 2026-11-15; not independently reviewed. A real scalar with an exact generalized-free self-four-point function has global radial oscillator modes on the entire one-field Hilbert space. Its joint mode vacuum supplies a residual local-field space, and all original correlators factor into Gaussian Wick-composite factors and correlators of that residual space. Full reflection positivity is equivalent to positivity of the original residual correlators. The latter is not proved, so the fixed universal proposition remains unresolved.

## Statement and established input

Let \(\psi\) be a real scalar of dimension \(\delta\geq(d-2)/2>0\), with exactly generalized-free self-four-point data. Let \(\mathcal H\) be the positive one-field Hilbert completion and \(\mathcal D\) its algebraic finite-energy domain. Then

\[
\boxed{
\mathcal H\simeq\mathcal F_s(\mathcal H_1(\psi))\otimes\mathcal K,
\qquad
D=d\Gamma(d_1)\otimes1+1\otimes D_{\mathcal K},
\qquad D_{\mathcal K}\geq0.
}
\tag{1}
\]

Here \(\mathcal H_1(\psi)\) is the scalar one-particle conformal module. The conformal representation also factors, and the field \(\psi\) acts as its generalized-free field on the first factor. Every finite local state is a finite sum of creation monomials applied to \(\mathcal K\cap\mathcal D\).

The fields corresponding to \(\mathcal K\cap\mathcal D\) will be called residual fields. This is a subspace of the original local-field space, closed under the adjoint and conformal action. Its pair OPE coefficients lie in the same subspace after finite exact-energy aggregation. The theorem does not assume full positivity in order to construct it.

For \(\delta=1/2\), the three-dimensional harmonic case, these conclusions and the all-point factorization were already proved in [the free-scalar note](free-scalar-transfer.md). The argument below covers \(\delta>1/2\), including long scalar modules. Its inputs are:

* [The full angular transition rule](gaussian-spectral-restriction.md): a degree-\(\ell\) matrix coefficient between energies \(h,E\) can be nonzero only if \(E-h=\pm(\delta+\ell+2n)\). At harmonic shortening only \(n=0\) remains.
* [The common-chart commutator](minkowski-frequency-bound.md): the scalar quadratic-form commutator equals its vacuum c-number whenever \(|t_1-t_2|+\theta(\Omega_1,\Omega_2)<2\pi\).
* [The radial field estimate](gaussian-radial-bound.md), its invariant smooth-\(D\) smearing domain, and [bounded-insertion positivity](bounded-insertion-positivity.md).
* [Covariant closed tensor fields](spinning-gaussian-extension.md) and their fixed-input cylinder distributions. This individual-field construction does not require their own four-point functions to be Gaussian.

## From a common chart to the full cylinder

Fix homogeneous finite-energy probes \(u_h,v_k\). Remove the common-time factor \(e^{i(h-k)t_2}\) from their commutator matrix coefficient and subtract the vacuum term times \(\langle u_h,v_k\rangle\). Call the remaining relative-time distribution \(C(t,\Omega_1,\Omega_2)\), with \(t=t_1-t_2\).

In either ordering, the relative-time frequency is a transition frequency of \(\psi\) on one of the external probes. It therefore lies in

\[
S=\{\pm(\delta+N):N\geq0\}.
\tag{2}
\]

The fixed-input outgoing bounds and Cauchy–Schwarz make the spectral coefficients polynomially bounded. Each fixed frequency coefficient is a finite spherical polynomial in both angles: fixing the frequency fixes the intermediate energy, whose state space is finite dimensional.

Smear the angles in a compact neighborhood where \(\theta\leq\theta_0<\pi\). The common-chart identity gives \(C(t)=0\) on

\[
I=(-2\pi+\theta_0,\,2\pi-\theta_0),
\qquad |I|>2\pi.
\tag{3}
\]

The two half-spectra in (2) give a decomposition of tempered distributions

\[
C(t)=e^{i\delta t}F_+(t)+e^{-i\delta t}F_-(t),
\tag{4}
\]

where \(F_+\) is \(2\pi\)-periodic with frequencies \(N\geq0\) in the exponential convention, and \(F_-\) is periodic with frequencies \(-N\leq0\). If \(2\delta\notin\mathbb Z\), compare (4) at \(t\) and \(t+2\pi\) on the nonempty open overlap of their zero intervals. The phase multipliers \(e^{\pm2\pi i\delta}\) are distinct. The resulting two equations make both summands vanish on that overlap. The one-sided-frequency uniqueness lemma proved in [the rigidity note](gaussian-rigidity.md) then makes each zero everywhere.

If \(2\delta\in\mathbb Z\), the two phase multipliers coincide and \(C\) itself is quasiperiodic with period \(2\pi\). The zero interval (3) already covers a full period, so again \(C=0\) for all times.

This proves the identity on an open angular region for all relative times. Extract each discrete time-frequency coefficient. It is a finite angular polynomial vanishing on that open region, hence vanishes everywhere. This excludes a possible residual distribution supported only on the antipodal angular set. We have proved the full cylinder quadratic-form identity

\[
[\psi_C(t_1,\Omega_1),\psi_C(t_2,\Omega_2)]
=\Delta_\psi(t_1-t_2,\Omega_1,\Omega_2)I.
\tag{5}
\]

It holds first between finite-energy probes. The radial graph estimates and finite-energy cutoff approximation extend the smeared identity to the common smooth-\(D\) product domain. All winding sectors are now covered for this scalar; they were not supplied by geometric transport alone.

## Finite-energy oscillator mode

Choose real orthonormal spherical harmonics. For

\[
i=(n,\ell,m),\qquad \omega_i=\delta+\ell+2n,
\]

define \(B_i^\dagger\) and \(B_i\) by the corresponding positive and negative frequency and angular coefficients of \(\psi_C\). Concretely, on an input of energy \(h\), the raising coefficient uses the finite output projection \(P_{h+\omega_i}\), followed by the angular projection; the lowering coefficient uses \(P_{h-\omega_i}\). Thus both maps are defined directly on \(\mathcal D\) and preserve it. Their radial adjoints satisfy \((B_i)^*=B_i^\dagger\) there.

The scalar vacuum two-point function fixes

\[
c_i=\|B_i^\dagger\Omega\|^2\geq0.
\]

The scalar descendant module contains one copy of the degree-\(\ell\) harmonic at level \(\ell+2n\). In a long module all these coefficients are positive; at harmonic shortening the trace descendants have zero norm. Extracting both times and angles in (5) gives

\[
[B_i,B_j^\dagger]=c_i\delta_{ij}I,
\qquad [B_i,B_j]=[B_i^\dagger,B_j^\dagger]=0
\quad\text{on }\mathcal D.
\tag{6}
\]

This extraction identifies ordinary finite mode products: for each selected frequency the intervening energy space is finite. It does not commute two unrestricted infinite OPE sums.

If \(c_i=0\), the corresponding modes vanish everywhere on \(\mathcal D\). Below energy \(\omega_i\), lowering is zero and (6) makes the creator norm zero. Induct over higher energies, using adjointness against the already vanishing lower-energy creator, and then the same norm identity. After discarding these modes, put \(a_i=B_i/\sqrt{c_i}\). Then

\[
[a_i,a_j^\dagger]=\delta_{ij}I,
\qquad [D,a_i]=-\omega_i a_i,
\qquad [D,a_i^\dagger]=\omega_i a_i^\dagger.
\tag{7}
\]

## Hilbert and conformal factorization

Define

\[
\mathcal K\cap\mathcal D
=\bigcap_i\ker a_i\cap\mathcal D,
\qquad
\mathcal K=\overline{\mathcal K\cap\mathcal D}.
\tag{8}
\]

At any fixed energy, the span of creator images from lower energies is finite dimensional: only finitely many modes can contribute, and all input energy spaces are finite. Its orthogonal complement is precisely the joint annihilator kernel at that energy. Inducting through the locally finite energy levels expresses every finite-energy vector as a finite sum of creator monomials on (8). The process terminates because each lowering step decreases energy by at least \(\delta>0\).

The CCR compute their inner products as the symmetric Fock inner products times the inner product on \(\mathcal K\). They therefore give the unitary decomposition (1), with the displayed energy action and

\[
\delta N\leq D
\tag{9}
\]

for the oscillator number operator. In particular, individual modes have the usual number/energy bounds and act on the smooth-\(D\) domain.

The conformal Ward action on a fixed mode is a finite linear combination of modes. The cylinder Ward operator has first-order derivatives and trigonometric time coefficients; it shifts energy by at most one and angular degree by a bounded amount. For a real skew conformal generator \(X\),

\[
[X,a_i]\Omega=0
\]

because \(a_i\Omega=X\Omega=0\). The one-particle vectors \(a_j^\dagger\Omega\) are independent, so no creator can occur in this commutator. Adjointness gives the converse statement for \([X,a_i^\dagger]\). The latter coefficients are exactly the one-particle conformal action. Hence \(\mathcal K\cap\mathcal D\) is conformally invariant. Finite-energy analytic vectors integrate this to the unitary conformal group, and

\[
U(g)=\Gamma_s(U_1(g))\otimes U_{\mathcal K}(g).
\tag{10}
\]

The scalar field's matrix coefficients are precisely those of the Fock creation and annihilation expansion tensored with the identity. Equality of finite matrix coefficients identifies all damped point maps and the original closed smearings on their finite-energy core. This is a statement on every incoming module, not only the vacuum-generated scalar subspace.

## Residual field and its commutant

Take a homogeneous primary field \(A\) with state in \(\mathcal K\). It may have spin. Its annihilation coefficients in \(\psi(x)A(0)\) vanish. Every remaining coefficient has radial degree \(\ell+2n\) and angular degree \(\ell\), so is an ordinary homogeneous polynomial in \(x\). The literal single-pair OPE, finite exact-energy aggregation, and the polynomial complexification argument therefore make this pair jointly analytic through coincidence inside every prescribed correlator.

The source domain for this extension can be chosen from the geometric OPE margin, independently of the spectator field labels; its norm may depend on them. This is the same distinction used in the Gaussian pair-regularity proof. The separated-pair theorem, now available for every \(\psi\times A\), also justifies the required spectator descendant identities.

Consequently the local quadratic-form commutator between \(\psi\) and \(A\) is zero. Mixed two-field cylinder distributions exist on finite probes: Cauchy–Schwarz combines the two separate fixed-input outgoing bounds. Individual closed-field covariance and simultaneous smooth-cutoff graph approximation transport the zero identity to every common-chart pair, including for spinning \(A\).

Now vary the time of \(\psi\), keeping that of \(A\) fixed. Both orderings have the frequency set (2), since in each ordering \(\psi\) acts next to one external finite-energy probe. The argument (3)–(4), followed by finite angular-frequency extraction, therefore makes this mixed commutator zero on the full cylinder as well.

Extract the \(\psi\) modes to get

\[
a_i A(f)u=A(f)a_i u,
\qquad
a_i^\dagger A(f)u=A(f)a_i^\dagger u,
\qquad u\in\mathcal D.
\tag{11}
\]

Both sides exist. On the right the mode input is finite energy. On the left, the fixed-input cylinder estimate makes \(A(f)u\) smooth in \(D\), while (9) controls the mode. Equality follows by testing the extracted quadratic-form identity against the dense finite-energy core. Thus no field-product domain for a general \(A\) on all smooth-energy vectors has been assumed.

For \(k\in\mathcal K\cap\mathcal D\), equation (11) makes \(A(f)k\) a joint annihilator vacuum. Moving \(A(f)\) through finitely many creators then proves

\[
A(f)=I\otimes A_{\mathcal K}(f)
\quad\text{on algebraic finite-energy inputs.}
\tag{12}
\]

Descendants follow from the finite conformal action and differentiation. Local adjoints preserve \(\mathcal K\): vanishing lowering coefficients are carried to their conjugates by the prescribed three-point Hermiticity, with the same input and output dimensions. No extra index-reflection convention is introduced.

## Closure of the residual pair

The known two-field Hilbert vector of two residual fields lies in \(\mathcal K\). To prove this, test against a finite-energy state with a nonzero Fock excitation. Expand the second insertion near zero as its identity-pair translation series. All its Taylor input states lie in \(\mathcal K\) by (10). Equation (12) makes their matrix elements with the first residual field and that excited output vanish. Analyticity of the actual three-point function then makes the complete coefficient zero at arbitrary separated pair positions. The finite excited states span the orthogonal complement of \(\mathcal K\), so the pair vector belongs to \(\mathcal K\).

Its energy projections do as well. Accordingly, in a single-pair OPE of two residual primaries, every finite exact-energy aggregate of the local output is a residual field. This is the closure statement needed below. It does not require changing the original primary basis or claiming absolute convergence after an infinite multiplicity-dependent change of basis.

## All-point factorization

For residual fields \(A_1,\ldots,A_n\), we claim

\[
\boxed{
G(\psi(x_1),\ldots,\psi(x_r),A_1(y_1),\ldots,A_n(y_n))
=G_{\rm Wick}(\psi(x_1),\ldots,\psi(x_r))
G(A_1(y_1),\ldots,A_n(y_n)).
}
\tag{13}
\]

For \(n\leq2\), the bounded-insertion theorem already identifies the actual function with its canonical annular Hilbert product. Put the residual pair inside the outer scalar insertions. Its vector belongs to \(\mathcal K\), and (1) makes every outer scalar act on the Fock factor. The residual radial damping drops out against the invariant vacuum bra. This gives (13) on an open nested seed, then everywhere by analyticity. An identity insertion handles the one-residual-field case in the same pair construction. Pure Gaussian rigidity handles \(n=0\).

Induct on \(n\), first for residual primary fields. In a nonempty open configuration set, expand only the pair \(A_1,A_2\), which can be chosen close together away from all other points. Its exact-energy outputs are residual fields by the preceding section. The induction hypothesis applies to each reduced correlator. Descendant outputs are legitimate because the lower-\(n\) identity has already been differentiated; its Wick factor has no dependence on the residual insertion positions.

The original absolutely convergent single-pair sum may be finitely aggregated by exact energy. Each term then factors, and the remaining sum is the same single-pair expansion of \(G(A_1,\ldots,A_n)\). This proves (13) on that open set. Analytic uniqueness propagates it to all separated configurations. Differentiate the resulting identity to include residual descendants, and use finite linearity for all of \(\mathcal K\cap\mathcal D\). This induction replaces the harmonic Liouville step used at the free-scalar endpoint.

Every original finite local field has the finite state decomposition

\[
\sum_\alpha a_{i_1}^\dagger\cdots a_{i_{s_\alpha}}^\dagger A_\alpha,
\qquad A_\alpha\in\mathcal K\cap\mathcal D.
\tag{14}
\]

Each creation operation is a finite regular Taylor coefficient in the OPE \(\psi(x)A(0)\), after subtracting its finitely many lowering terms. The latter are finite because lowering decreases the input energy by at least \(\delta\). The remaining powers are homogeneous polynomials, so their all-point regular coefficient identities follow from the same complexification argument. Repeated extraction in (14) is a finite sequence of operations on actual correlators, with all other insertions separated at each step.

Applying these operations to (13) gives the Wick-composite factorization for all original local fields. The regular extraction removes exactly the within-composite Gaussian contractions; its derivatives act on the elementary scalar coordinates while the residual coordinate is fixed. Thus the field represented by a creation monomial is its finite Gaussian Wick jet times the corresponding residual field, in the sense of all prescribed correlators. The already proved local-null decoupling makes the state identification unambiguous.

In particular, pure Gaussian Wick-composite fields have the corresponding Wick-operator matrices tensored with the identity on \(\mathcal K\). Their polynomial incoming-energy bounds on the entire Hilbert space follow from [the Gaussian tensor estimate](gaussian-tensor-bound.md), with nonnegative \(D_{\mathcal K}\) as a spectator.

## Positivity reduction and grouping qualification

Full reflection positivity for the original hierarchy is equivalent to reflection positivity for its correlators restricted to arbitrary finite words of residual fields.

One implication is restriction. For the other, decompose every test field by the finite sum (14). The factorized point Gram kernel is a finite linear combination of products of a positive Gaussian Wick-word kernel and the assumed positive residual-word kernel. Such product kernels are positive by their tensor-product Hilbert realization. Finite sums, component contractions, descendants, empty words, and the specified compact smearing preserve this conclusion. The smearing need not factor between the two sectors; positivity of the product point kernel suffices for its Riemann approximations.

This proves a reduction inside the original hierarchy. It does not prove positivity of arbitrary residual words. Nor is an independently admissible weak-CFT system in a newly adapted residual primary basis asserted: absolute convergence in the source's exact primary-and-level grouping can be sensitive to basis changes in growing multiplicity spaces. The proof used only finite original grouping and exact-energy aggregation where absolute convergence had already been given.

The unrestricted problem therefore remains after removing this generalized-free factor. A negative test, if one exists, must persist in the residual correlators; adding the Gaussian factor cannot create or cure it.
