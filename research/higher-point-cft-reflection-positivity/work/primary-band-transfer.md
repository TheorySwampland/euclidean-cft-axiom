# Primary-band transfer and multiplicity

Status: an unconditional operator-norm refinement and an admissible positive comparison model, obtained on 2026-11-15; not independently reviewed. The finite-level transfer reduction works for whole primary-dimension intervals, without a Hilbert–Schmidt trace or a multiplicity factor. The comparison model shows that absolute summability of individual primary-family vectors can fail even when those vectors are mutually orthogonal and their sum converges in Hilbert norm. Thus the preceding absolute-family criterion is strictly stronger than the needed primary-cutoff bound.

The fixed higher-point proposition remains unresolved. The new positive estimate reduces one sufficient operator bound to four-point operator norms on a fixed number of descendant levels in each primary-dimension interval.

The subsequent [free-scalar argument](free-scalar-transfer.md) proves polynomial growth of these quantities when the inserted scalar has dimension \((d-2)/2\). Its harmonic null equation turns the four-point crossing relation into oscillator commutators. No corresponding estimate for a generic insertion is obtained.

The [Gaussian tensor bound](gaussian-tensor-bound.md) supplies another broad proved case: any finite-energy Wick tensor has a polynomial field bound, even with infinite species support and no ambient spectral-density bound. This extends the earlier finite-factor Gaussian estimate but still assumes a Gaussian Wick realization. The later [Gaussian radial theorem](gaussian-radial-bound.md) instead derives a polynomial interval bound for a real scalar from its exact generalized-free self-four-point data, without assuming a common Wick realization of the full theory.

## A finite primary collection

Let \(S\) be a finite collection of complete primary families with dimensions in \([H,H+1)\), and set

\[
R_n=\sum_{A\in S}P_{A,n},\qquad
P_S=\sum_{A\in S}P_A,\qquad
E_S=\sum_{n=0}^{N}R_n,\qquad N=2(d-1).
\tag{1}
\]

Here \(E_S\) denotes a projection, and its range is finite dimensional. Different families can have different spins, dimensions, and multiplicities. The subspaces \(R_n\mathcal H\) are orthogonal, and translations preserve the family label while increasing \(n\).

For a fixed primary multiplet \(\Psi=(\psi_1,\ldots,\psi_r)\), define the finite-input operator

\[
\mathcal T_{S,b}v
=\bigl(e^{-bD}\psi_j(e)E_Sv\bigr)_{j=1}^r,
\qquad
q_S(\Psi,b)=\|\mathcal T_{S,b}\|_{\rm op}^2.
\tag{2}
\]

The quantity \(q_S\) is the largest eigenvalue of a finite Gram matrix of real four-point functions. It is not the trace of that matrix. In particular, it is unchanged by any orthonormal change of basis within the input space.

For every \(b,\eta>0\), there are a common incoming-margin threshold \(a_*\) and a constant \(C\), independent of \(S\) and \(H\), such that

\[
\boxed{
\|e^{-bD}\psi_j(e)e^{-aD}P_S\|_{\rm op}
\leq C e^{-(a-\eta)H}\sqrt{q_S(\Psi,b/2)},
\qquad a\geq a_*.
}
\tag{3}
\]

No factor involving the number of primary families or normalized input states occurs.

## Operator-valued frame proof

The dimension-only lowering estimate from [the finite-level note](finite-level-transfer.md) gives the frame inequality

\[
F_{N+r,N}
=\sum_{|\alpha|=r}\frac{\alpha!}{r!}
\frac{P^\alpha}{\alpha!}R_N\frac{K^\alpha}{\alpha!}
\geq\binom{N+r}{N}R_{N+r}.
\tag{4}
\]

This is the orthogonal sum of the individual-family inequalities, so its constant is unchanged when all families in \(S\) are included.

Put \(T_b=e^{-bD}\psi_j(e)\), and suppose the translated map on the finite seed obeys

\[
\sup_{|y_\mu|\leq R}\|T_be^{y\cdot P}E_S\|_{\rm op}^2\leq B_S.
\tag{5}
\]

Operator-valued Cauchy estimates, followed by (4), imply

\[
\begin{aligned}
\|T_bR_{N+r}\|_{\rm op}^2
&\leq\binom{N+r}{N}^{-1}\|T_bF_{N+r,N}T_b^*\|_{\rm op}\\
&\leq B_S
\frac{\binom{r+d-1}{d-1}}{\binom{N+r}{N}}R^{-2r}.
\end{aligned}
\tag{6}
\]

The Cauchy estimate is applied to each operator \(T_bP^\alpha R_N/\alpha!\), rather than to the images of all seed basis vectors separately. This is why the dimension of the seed space does not appear.

The initial block has minimum energy \(H\), and the \(R_{N+r}\) block has minimum energy \(H+N+r\). Decompose an input into the orthogonal initial block and these higher-level blocks, and use Cauchy–Schwarz on the sequence of their norms. For \(e^{-a}\leq R\), the same numerical series as in the finite-level proof gives

\[
\|T_be^{-aD}P_S\|_{\rm op}^2
\leq e^{-2aH}B_S
\left(1+e^{-2aN}\frac d{d-2}\right).
\tag{7}
\]

This argument defines the bounded extension from the algebraic descendant domain; it does not presuppose a bounded point field.

The damped conformal-generator argument in [the real-configuration note](real-transfer-quantity.md) applies in operator norm to the entire finite seed. Its maximum energy is less than \(H+1+N\), so after choosing a sufficiently small common polydisk,

\[
B_S\leq C_0 e^{2\eta(H+1+N)}q_S(\Psi,b/2).
\tag{8}
\]

All rotations and dilations in that argument preserve the collection \(S\). The bounded translation acts on the full Hilbert space. Thus its constants do not depend on the number of families in \(S\). Combining (7)–(8), and absorbing the fixed factor \(e^{2\eta(1+N)}\), proves (3).

## A basis-independent sufficient target

Let \(S_m\) contain all primary families with dimensions in \([m,m+1)\), and write

\[
q_m=q_{S_m}(\Psi,b/2),\qquad u_m=P_{S_m}u
\]

for an actual pair state \(u\). Local finiteness makes every \(S_m\) finite. Equation (3) yields

\[
\|e^{-bD}\psi_j(e)e^{-aD}u_m\|
\leq C e^{-(a-\eta)m}\sqrt{q_m}\,\|u_m\|.
\tag{9}
\]

Therefore the source-specific condition

\[
\sum_{m\geq0}e^{-(a-\eta)m}\sqrt{q_m}\,\|u_m\|<\infty
\tag{10}
\]

gives norm convergence after summing these intervals. The same bound controls any partial interval because its finite seed is a subspace of the full interval seed, so its \(q_S\) is at most \(q_m\). Thus (10) also bounds the actual complete-primary cutoffs \(\sum_{\Delta_A\leq L}V_A\), not merely cutoffs at integer interval boundaries. The [primary-iterate criterion](primary-iterate.md) then gives six-point positivity on the corresponding seed.

An exponential bound \(q_m\leq C_1e^{2\kappa m}\) is a stronger sufficient condition, now independent of the source. Taking \(a>\eta+\kappa\), Cauchy–Schwarz gives

\[
\sum_m e^{-(a-\eta-\kappa)m}\|u_m\|
\leq
\left(\sum_m e^{-2(a-\eta-\kappa)m}\right)^{1/2}\|u\|.
\tag{11}
\]

Hence the doubly damped field is bounded on the full one-field Hilbert space. No spectral count is needed.

There is a converse at the finite-level scale. If the stacked operator \((e^{-bD}\psi_j(e)e^{-aD})_j\) is bounded by \(M\), then

\[
q_{S_m}(\Psi,b)
\leq M^2e^{2a(m+1+N)}.
\tag{12}
\]

Indeed the seed energies are below \(m+1+N\), so one may undo the input damping on that finite subspace. Thus, allowing the outgoing margin to change from \(b/2\) to \(b\), exponential growth of these fixed-level operator norms characterizes the sufficient doubly damped-field boundedness property. The weak CFT axioms have not established this growth condition.

One can retain still more source information. In an isotypic component \(\mathcal H_\lambda\otimes\mathbb C^{M_\lambda}\), let \(F_\lambda(u)\) be the span of the multiplicity vectors obtained by contracting \(u\) with vectors in \(\mathcal H_\lambda\). Then \(\mathcal H_\lambda\otimes F_\lambda(u)\) is a conformal submodule containing the corresponding part of \(u\). In each primary interval there are finitely many such components. Restricting the finite seed in (2) to their direct sum gives a basis-independent quantity \(q_m(u)\leq q_m\), and the same proof establishes (9)–(10) with \(q_m(u)\). For a pair of scalar primaries, each allowed output dimension and spin has only one three-point tensor structure, so the corresponding multiplicity span has dimension at most one: all descendant coefficients carry the same multiplicity coefficient vector.

## A positive model with divergent absolute family sum

The trace-free formulation is needed even when actual source weights are retained. Here is a complete positive example, built by the same countable generalized-free construction used in [the primary-sum comparison](primary-sum-boundary.md).

Take three independent scalar generalized-free fields \(\phi_1,\phi_2,\chi\), all of integer dimension \(\delta=d\). In the sector with one \(\phi_1\) particle and one \(\phi_2\) particle, there is one scalar bilinear primary \(A_n\) at each dimension

\[
\Delta_n=2\delta+2n,\qquad n=0,1,\ldots.
\tag{13}
\]

One way to see this is to divide the tensor-product descendant character by the common translation character. The resulting primary character is \(q^{2\delta}/\det(1-qV)\); decomposing \(\operatorname{Sym}^kV\) into traceless symmetric tensors gives one primary of spin \(\ell\) and dimension \(2\delta+\ell+2n\). All these dimensions are strictly above shortening, so there is no null correction to the character count.

Fix the actual pair state

\[
u=|\phi_1(e/4)\phi_2(0)\rangle,
\qquad
\alpha_n=|\langle A_n,u\rangle|>0,
\tag{14}
\]

with normalized \(A_n\). The scalar three-point coefficient cannot vanish: otherwise \(A_n\) would be orthogonal to all coherent \(\phi_1\phi_2\) pair states, which span this tensor-product sector. Its unique scalar three-point structure is nonzero at the geometry in (14).

Choose finite integers

\[
M_n\geq e^{2\Delta_n^2}/\alpha_n^2,
\tag{15}
\]

and add \(M_n-1\) independent generalized-free scalar species of dimension \(\Delta_n\). Their normalized fundamental primaries and \(A_n\) span an \(M_n\)-dimensional multiplicity space of the same conformal representation. Rotate this space by a real orthogonal matrix whose column along \(A_n\) has every entry \(M_n^{-1/2}\). Denote the resulting primary basis by \(B_{n,j}\), \(1\leq j\leq M_n\).

Include all finite Wick fields and their complete primary decomposition. This is an admissible, fully reflection-positive hierarchy. Below every finite energy there are finitely many species and finitely many particles, so the spectrum is locally finite despite the large \(M_n\). Every fixed finite collection of the rotated fields uses finitely many original species. Orthogonal finite-energy decompositions and Cauchy–Schwarz give the literal absolute single-pair OPE in the rotated basis as well. Changing the primary basis has not changed any correlator or its positivity.

The components of \(u\) along the new families have

\[
\|P_{B_{n,j},0}u\|=\alpha_n/\sqrt{M_n}.
\tag{16}
\]

Use \(\psi=\chi\) for the third insertion. All these source states are in the \(\chi\)-vacuum sector. If

\[
h_b=e^{-bD_\chi}\chi(e)|0\rangle,\qquad
\kappa_b=\|h_b\|>0,
\]

then on that sector the exact transfer formula is

\[
e^{-bD}\chi(e)e^{-aD}v
=h_b\otimes e^{-(a+b)D_{\rm rest}}v.
\tag{17}
\]

Consequently the vectors
\(V_{n,j}=e^{-bD}\chi(e)e^{-aD}P_{B_{n,j}}u\)
are mutually orthogonal, and

\[
\begin{aligned}
\sum_{j=1}^{M_n}\|V_{n,j}\|
&\geq\kappa_b e^{-(a+b)\Delta_n}\alpha_n\sqrt{M_n}\\
&\geq\kappa_b e^{\Delta_n^2-(a+b)\Delta_n}.
\end{aligned}
\tag{18}
\]

Thus the sum of individual family norms diverges for every finite \(a,b>0\). Nevertheless their Hilbert sum converges unconditionally: by (17), its squared norm is bounded by \(\kappa_b^2\|u\|^2\), and distinct conformal source families stay orthogonal after this transfer. Complete-primary cutoffs converge in norm to the actual positive triple state.

The sufficient weighted real four-point sum from [the preceding note](real-transfer-quantity.md) fails too. Its individual-family quantity obeys

\[
Q_{B_{n,j}}(\chi,b/2)\geq\kappa_{b/2}^2e^{-b\Delta_n},
\]

by retaining just the normalized primary input. Hence its contribution from the rotated multiplicity space is at least

\[
\kappa_{b/2}
e^{\Delta_n^2-(a-\eta+b/2)\Delta_n},
\tag{19}
\]

which diverges for every fixed choice of margins. The failure requires no cancellation of output vectors; orthogonal accumulation is enough.

The fixed damped \(\chi\) field is nonetheless bounded on the full Fock space for positive incoming and outgoing margins, by the creation/annihilation estimate in the earlier comparison note. Therefore (12) gives an exponential bound on the interval operator quantities \(q_m\). The interval criterion succeeds after sufficient input damping, while the absolute individual-family criterion fails at every damping margin in this chosen primary basis.

This example does not rule out choosing a primary basis adapted to the source before attempting an absolute-family estimate. The source multiplicity submodule just described recovers the original \(A_n\) directions here. It does show that absolute summability in an arbitrary supplied primary basis is not a necessary consequence of full positivity, whereas complete-primary cutoffs and the interval operator formulation are unaffected by that basis choice.

## Remaining issue

The correct strengthened target is an operator norm or an actual-source norm of complete primary intervals. The first \(2d-1\) normalized descendant levels suffice for its finite input data, and the comparison model shows why a trace or an absolute sum over an arbitrarily chosen multiplicity basis can be excessive.

The still-missing step is an exponential bound on the four-point operator quantities \(q_m\), or the weaker source-weighted summability in (10), from the common CFT crossing relations. Neither bound is proved here. The comparison model is fully positive and refutes only an unnecessarily strong auxiliary convergence requirement.
