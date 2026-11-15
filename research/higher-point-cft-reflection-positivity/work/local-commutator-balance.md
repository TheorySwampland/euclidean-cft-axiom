# Energy balance from the local Gaussian commutator

Status: an exact family of finite-input quadratic-form identities under the weak axioms and an exact generalized-free scalar self-four-point function, obtained on 2026-11-15; not independently reviewed. The local commutator gives an energy-weighted transition balance, a finite-cutoff flux identity, and a bound linking a scalar primary's diagonal coupling to its lowering transitions. These identities do not yet bound growing incoming-energy intervals. A positive comparison model shows why the conformal descendant identities must remain part of that next step, even if a global commutator were available. The unrestricted positivity proposition remains unresolved.

## Test and spectral notation

Use the setting and the locally valid c-number quadratic-form commutator of [the cylinder-boundary note](cylinder-boundary.md). The real scalar \(\psi\) has dimension \(\delta>0\), unit two-point normalization, and exact Gaussian self-four-point data. At a fixed sphere point \(e\), put

\[
M_{Au}=\langle A|\psi(e)|u\rangle,
\qquad E_A=\text{energy of }A.
\tag{1}
\]

These are the actual three-point/descendant coefficients. At this unit-sphere point Hermiticity gives \(M_{Au}=\overline{M_{uA}}\) when both indices are normalized homogeneous local states.

Choose a real \(g\in C_c^\infty(\mathbb R)\), supported in an interval whose diameter is smaller than the common local commutator neighborhood. Set

\[
\widehat g(\omega)=\int e^{it\omega}g(t)\,dt,
\qquad f=g+i g'.
\tag{2}
\]

Then

\[
\widehat f(\omega)=(1+\omega)\widehat g(\omega),
\qquad
\widehat{\overline f}(\omega)=(1-\omega)\widehat g(\omega).
\tag{3}
\]

All the time-smeared field vectors below exist in the positive one-field Hilbert space by the finite-input outgoing bound. No vector-valued product of two fields is needed.

The generalized-free cylinder covariance at one sphere point is

\[
C_\delta(\tau,1)
=e^{-\delta\tau}(1-e^{-\tau})^{-2\delta}
=\sum_{n\geq0}a_n e^{-(\delta+n)\tau},
\qquad
a_n=\frac{(2\delta)_n}{n!}.
\tag{4}
\]

Define the finite nonnegative scalar

\[
\kappa_g
=\sum_{n\geq0}(\delta+n)a_n
|\widehat g(\delta+n)|^2.
\tag{5}
\]

Rapid Fourier decay makes (5) converge. The scalar is strictly positive for ordinary choices of a nonzero sufficiently short positive bump; only nonnegativity is needed for the identities.

## Exact quadratic-form identity

Time-translation transport of the local commutator covers every pair of times in the support of \(g\). Smearing it with \(\overline f\) and \(f\) gives

\[
\langle\psi_L(f)u,\psi_L(f)v\rangle
-\langle\psi_L(\overline f)u,\psi_L(\overline f)v\rangle
=4\kappa_g\langle u,v\rangle,
\qquad u,v\in\mathcal D.
\tag{6}
\]

The scalar is obtained by evaluating the same identity on the vacuum and using (3)–(5). Equation (6) is a difference of inner products of existing smeared vectors. It does not assert an operator-domain identity for two successive fields.

For homogeneous inputs of energies \(h_u,h_v\), insert the spectral formulas into (6). The difference of the two Fourier multipliers is

\[
(1+E-h_u)(1+E-h_v)
-(1-E+h_u)(1-E+h_v)
=4\left(E-\frac{h_u+h_v}{2}\right).
\]

Therefore

\[
\boxed{
\sum_A\left(E_A-\frac{h_u+h_v}{2}\right)
\overline{\widehat g(E_A-h_u)}\widehat g(E_A-h_v)
\overline{M_{Au}}M_{Av}
=\kappa_g\langle u,v\rangle.
}
\tag{7}
\]

All sums converge absolutely by the fixed-input polynomial transition bound and rapid Fourier decay. Polarization includes finite combinations of homogeneous inputs.

One can also express this without a basis. Write \(A_g u=\psi_L(g,e)u\). For each finite-energy input, \(A_g u\) lies in the domain of every power of \(D\), because its Fourier multiplier decays rapidly. Equation (7) is

\[
\begin{aligned}
&\langle A_g u,D A_g v\rangle\\
&\quad-\tfrac12\bigl(
\langle A_g D u,A_g v\rangle
+\langle A_g u,A_g D v\rangle\bigr)
=\kappa_g\langle u,v\rangle.
\end{aligned}
\tag{8}
\]

This is the quadratic-form meaning of half the double commutator \([A_g,[D,A_g]]\). That notation does not add a product-domain assertion.

## Upward and downward transition

For a homogeneous normalized input \(u\) of energy \(h\), (7) becomes

\[
\boxed{
\begin{aligned}
&\sum_{E_A>h}(E_A-h)|\widehat g(E_A-h)|^2|M_{Au}|^2\\
&\qquad=\kappa_g
+\sum_{E_A<h}(h-E_A)|\widehat g(h-E_A)|^2|M_{Au}|^2.
\end{aligned}
}
\tag{9}
\]

The downward sum is finite by local spectral finiteness. The use of \(|\widehat g(h-E_A)|\) is valid because \(g\) is real. Equivalently,

\[
\|D^{1/2}A_g u\|^2-h\|A_g u\|^2=\kappa_g.
\tag{10}
\]

For a vacuum input this controls the full energy-weighted field norm. At positive \(h\), the operator \(D-h\) has a negative part, and (10) is not an upper bound on \(\|A_g u\|\). Large norms can concentrate at output energies close to the input energy. Precisely equal-energy transitions have zero weight in (9).

There is nevertheless a useful constraint on an actual scalar-primary diagonal coefficient. Let \(H\) be a normalized scalar primary of dimension \(h>0\), and let

\[
c_H=\langle H|\psi(e)|H\rangle.
\]

The exact descendant identity from [the conformal transition note](conformal-bound.md) gives

\[
\left\langle\frac{P_eH}{\sqrt{2h}}\middle|\psi(e)\middle|H\right\rangle
=\frac{\delta c_H}{\sqrt{2h}}.
\tag{11}
\]

Keeping this one energy-raising term in (9), for a choice with \(\widehat g(1)\ne0\), yields

\[
\boxed{
\frac{\delta^2|\widehat g(1)|^2}{2h}|c_H|^2
\leq\kappa_g
+\sum_{E_A<h}(h-E_A)|\widehat g(h-E_A)|^2|M_{AH}|^2.
}
\tag{12}
\]

Thus a large diagonal coupling must be accompanied by sufficiently large lowering transition weight. The right side is not uniformly bounded by the axioms proved so far. In particular, replacing every lowering coefficient by a previously obtained fixed-column constant would retain the unresolved incoming-energy dependence.

## Finite-cutoff flux

Sum (9) over an orthonormal homogeneous basis of \(\mathcal E_L=P_{\leq L}\mathcal H\). Every transition whose input and output both lie in \(\mathcal E_L\) cancels with its reverse: its coefficient has the same modulus by Hermiticity and the weight is odd under exchange of the two energies. This gives

\[
\boxed{
\sum_{\substack{h_u\leq L\\E_A>L}}
(E_A-h_u)|\widehat g(E_A-h_u)|^2|M_{Au}|^2
=\kappa_g\dim\mathcal E_L.
}
\tag{13}
\]

Only finitely many incoming vectors are summed, so the cancellation requires no exchange of two infinite series. Equation (13) is an exact trace identity across an energy cutoff. It does not bound the largest eigenvalue uniformly in multiplicity: the factor \(\dim\mathcal E_L\) can grow faster than exponentially under the weak axioms, as the positive comparison in [the primary-sum note](primary-sum-boundary.md) shows.

## Why even a global commutator is not enough without the primary Ward identity

A simple positive Hilbert-space comparison isolates the uncontrolled zero-frequency part. It is not a CFT hierarchy.

Let \(\mathcal F\) be the standard generalized-free Fock space of dimension \(\delta\), with field \(\varphi_L\), and let

\[
\mathcal H_{\rm aux}=\mathbb C\Omega_0
\oplus\bigoplus_{n\geq1}\mathcal V_{h_n},
\qquad h_n=n+(d-2)/2,
\tag{14}
\]

where \(\mathcal V_{h_n}\) is a positive scalar conformal module. The tensor space has the positive locally finite radial generator

\[
D=D_{\mathcal F}\otimes I+I\otimes D_{\rm aux}.
\tag{15}
\]

Define an operator \(Z\), zero on the auxiliary vacuum and equal to \(e^{h_n^2}I\) on \(\mathcal V_{h_n}\). It is defined on the algebraic finite-energy domain and commutes with the conformal generators. Put

\[
\Psi_L(t,\Omega)=\varphi_L(t,\Omega)\otimes I+I\otimes Z.
\tag{16}
\]

Every vacuum self-correlator of \(\Psi\) is Gaussian, and its global commutator is exactly the generalized-free c-number commutator. It has positive Hilbert norms, a locally finite positive spectrum, and polynomial outgoing transition growth for every fixed finite input cutoff. The commutator balances (7)–(10) and (13) hold. The extra term has zero energy transfer and commutes with the Fock field. The additional primary relation (11), and hence its consequence (12), do not hold in this comparison.

Nevertheless, on the normalized state \(u_n=\Omega_{\mathcal F}\otimes|H_n\rangle\),

\[
\|e^{-aD}\Psi_L(0,e)e^{-bD}u_n\|
\geq e^{h_n^2-(a+b)h_n},
\tag{17}
\]

so every fixed doubly damped field is unbounded. The comparison does not contradict a proved CFT field bound: \(\Psi\) fails the primary descendant identities.

Indeed its diagonal primary matrix element is \(c_{H_n}=e^{h_n^2}\), while

\[
\left\langle\frac{P_eH_n}{\sqrt{2h_n}}\middle|\Psi_L(0,e)\middle|H_n\right\rangle=0.
\tag{18}
\]

The extra diagonal term preserves energy, and the Fock term creates a state orthogonal to the auxiliary descendant. Equation (18) contradicts the nonzero value \(\delta e^{h_n^2}/\sqrt{2h_n}\) required by (11). Thus even a complete positive conformal state representation and exact Gaussian vacuum self-correlators do not replace conformal covariance of the field's matrix elements. No common conformal OPE or full correlator system for the auxiliary probes is claimed.

## Remaining estimate

The local commutator now supplies a genuine energy-flow constraint, including the finite-cutoff identity (13). Combining it with the primary descendant relations rules out treating a heavy diagonal coefficient as a freely added static matrix entry. What is still missing is a quantitative control of the lowering terms, near-equal-energy transitions, or their operator norm as the incoming cutoff grows. The trace formula alone loses precisely the multiplicity information that the primary-band route was designed to retain.

The comparison (14)–(18) is a boundary for a proposed shortcut, not a counterexample to the original proposition. It leaves open whether the actual canonical conformal intertwiners, together with the new balance identities, enforce the required growth estimate.
