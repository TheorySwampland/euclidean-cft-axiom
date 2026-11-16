# Weak bilocal continuation from a separating sphere

Status: a new continuation theorem for the local harmonic coefficient in the selected dimension-two bilinear class, obtained on 2026-11-15; not independently reviewed. Between arbitrary finite one-field probes, the local coefficient has a unique analytic continuation whenever a Euclidean sphere separates its two arguments from both probes. For probes at zero and infinity, this covers every pair except antiparallel collinearity. This construction uses the globally known vacuum bilocal kernel and two-word positivity; it does not require a domain for successive field products. Extending across the exceptional set, obtaining a global bilocal commutator algebra, and proving incoming-energy bounds remain unresolved.

The [bilinear route](bilinear-rigidity-route.md) fixes the selected data, proves their exact admissible range \(N\geq1\), and constructs the symmetric local coefficient

\[
J(x)J(y)=\rho_{xy}^{-2}\mathbf1+\rho_{xy}^{-1}V(x,y)+W(x,y),
\qquad
\square_xV=\square_yV=0.
\tag{1}
\]

Its conformal weights are \((1,1)\), and its exact local vacuum two-point function is

\[
\langle V(x_1,x_2)V(x_3,x_4)\rangle
=\frac4N\bigl(C_{13}C_{24}+C_{14}C_{23}\bigr),
\qquad C_{ij}=\rho_{ij}^{-1}.
\tag{2}
\]

The original local-field Hilbert space is positive. The [two-word construction](pair-domain.md) is available for arbitrary local labels, including finite descendants. The global weak Minkowski polynomial-locality identity for \(J\) is also established, but the theorem immediately below does not need it.

## Vacuum continuation

Fix a radial ball \(B\), and use its conformal chart to identify the corresponding one-field Hilbert space \(\mathcal H_B\) with the standard one. Initially, (1) defines a Hilbert-valued analytic vacuum vector \(|V(x,y)\rangle_B\) for close \(x,y\) inside \(B\). This follows from the analytic positive scaled-pair kernel, independently of any spectator field.

Equation (2), after the radial adjoint appropriate to \(B\), identifies its Gram kernel with a positive free bilocal vacuum kernel. Concretely, a single normalized ordinary free scalar supplies the reference feature vector

\[
\frac2{\sqrt N}:\phi(x)\phi(y):\,\Omega_F.
\tag{3}
\]

The free vector exists and is Hilbert-valued analytic for all \((x,y)\in B\times B\), including \(x=y\). The closed span of its vectors on any nonempty open local diagonal neighborhood already contains every vector (3) in \(B\times B\): a vector orthogonal to that local family has an analytic scalar matrix coefficient vanishing on an open set, and therefore vanishes against the whole connected family. The local Gram-kernel isometry consequently transports (3) to a unique vector

\[
\boxed{\qquad
\mathcal V_B(x,y)\in\mathcal H_B,\qquad (x,y)\in B\times B.
\qquad}
\tag{4}
\]

It agrees with the original local coefficient near the diagonal, retains the exact kernel (2), and is symmetric and separately harmonic. This is a continuation of a **vacuum vector family**, not yet a claim about the action of a bilocal on arbitrary incoming states. The free reference is used only for the positive kernel and analytic feature map. No free realization of the original full hierarchy is assumed.

## Separating sphere

Let \(A(a)\) and \(B(b)\) be two arbitrary local probe fields, with finite descendants permitted. Suppose a Euclidean ball \(B_0\) contains \(x,y\) and its closure excludes \(a,b\). A probe at infinity is interpreted in its standard local chart and lies outside every finite ball.

Radial reflection in \(\partial B_0\) turns the exterior probe pair into a canonical two-word vector \(\Xi_{A,B}^{B_0}\in\mathcal H_{B_0}\), with the prescribed adjoints and conformal factors. Define

\[
\mathcal V_{A,B}^{B_0}(x,y)
=\left\langle\Xi_{A,B}^{B_0},\mathcal V_{B_0}(x,y)\right\rangle,
\tag{5}
\]

including those exterior chart factors. It is analytic, symmetric, and separately harmonic on the ball product. On a compact subset there is the explicit Hilbert bound

\[
|\mathcal V_{A,B}^{B_0}(x,y)|
\leq\|\Xi_{A,B}^{B_0}\|\,\|\mathcal V_{B_0}(x,y)\|.
\tag{6}
\]

The first norm is a known arbitrary-label four-point Gram value, while the second is fixed by (2). Both are finite for this separated geometry. Their constants need not be uniform as the probe energies increase or as a separating sphere degenerates.

Near \(x=y\), (5) equals the original correlator \(\langle A(a)V(x,y)B(b)\rangle\). Indeed, its finite Taylor coefficient vectors are the original local fields. Pairing them with \(\Xi_{A,B}^{B_0}\) gives their actual three-point functions. The vacuum Taylor series converges in Hilbert norm, so this pairing commutes with its sum; the original literal-OPE construction identifies the same local scalar series.

These ball definitions glue. If two balls both contain the chosen pair and exclude the probes, their intersection is convex and contains both endpoints. Move the endpoints toward a common point of this intersection; the resulting path remains inside both balls and ends in a diagonal neighborhood where both definitions agree with the original local coefficient. Analytic uniqueness on the connected intersection product makes them agree throughout that product. This proves consistency without interchanging two unrestricted OPE sums.

The resulting weak coefficient is therefore unambiguously defined on the union of all such separating-ball configurations. Möbius covariance follows on overlapping local germs from (1), then on the continuation by analytic uniqueness. Finite endpoint and probe derivatives are legitimate on compact subsets of the patch domain. For probes in fixed finite energy spaces, finite-dimensionality makes the estimates uniform over their unit spheres after choosing a finite patch cover.

## Finite probe domain

Put the probe positions at \(0\) and \(\infty\), as for matrix coefficients between finite-energy local states. There is a ball containing \(x,y\neq0\) and excluding zero if and only if the two vectors are not oppositely directed.

Necessity is convexity: a ball containing \(x\) and \(-\lambda x\), \(\lambda>0\), contains the intervening zero. For sufficiency, if \(x,y\) are not antiparallel, choose a vector \(c\) with \(c\cdot x>0\) and \(c\cdot y>0\), and then replace \(c\) by a sufficiently large positive multiple. A radius \(R<|c|\) can be chosen so that

\[
|x-c|<R,\qquad |y-c|<R.
\]

Thus the weak continuation domain is exactly

\[
\boxed{
\mathscr D_{0,\infty}
=\{(x,y):x,y\neq0,\ x\neq-\lambda y\text{ for every }\lambda>0\}.
}
\tag{7}
\]

Coincident endpoints are included: the bilocal coefficient is regular there. The omitted set has codimension three in the eight real endpoint coordinates. On the cylinder, (7) permits arbitrary real relative radial time and every angular separation \(0\leq\theta<\pi\).

For any finite local states \(u,v\), this constructs the analytic function

\[
\langle u|V(x,y)|v\rangle
\tag{8}
\]

on (7), with its original local meaning retained. No assertion that \(V(x,y)v\) is a Hilbert vector on this whole domain is needed. In particular, (8) is a substantial extension beyond the small pair-diagonal region, but not a global Euclidean or Lorentzian bilocal operator.

## Analytic obstruction at the omitted set

Local harmonic extraction and ordinary conformal covariance alone do not remove the exceptional set. A concrete scalar finite-probe example makes the issue visible. In the \(0,\infty\) gauge write

\[
A=x^2,\qquad B=y^2,
\qquad
U(x,y)=\frac{A+B}{(A+2B)(2A+B)}
=\frac13\left(\frac1{A+2B}+\frac1{2A+B}\right).
\tag{9}
\]

This is real analytic on all separated Euclidean configurations with nonzero probes. Its harmonic part about \(x=y\) is

\[
\boxed{
H(x,y)=\frac1{(x+2y)^2}+\frac1{(y+2x)^2}.
}
\tag{10}
\]

To verify the extraction, for \(c>0\) use

\[
\operatorname{HP}_{x=y}\frac1{x^2+c\,y^2}
=\frac{1+c}{(x+cy)^2}.
\tag{11}
\]

The right side is harmonic in \(x\), and the difference is divisible by \((x-y)^2\) with an analytic quotient near the diagonal. Applying (11) to (9) gives (10). The latter is symmetric and separately harmonic, but has genuine separated Euclidean poles at \(x=-2y\) and \(y=-2x\), both lying in the omitted set of (7).

Both functions are homogeneous of degree minus two, rotation invariant, symmetric in \(x,y\), and inversion covariant with endpoint weights \((1,1)\). For arbitrary finite probe positions, put

\[
P=\rho_{13}\rho_{24},\qquad
Q=\rho_{14}\rho_{23},\qquad
R=\rho_{12}\rho_{34}.
\]

For equal scalar probe dimension \(h\), the covariant version is

\[
U_h=\rho_{34}^{1-h}\frac{P+Q}{(P+2Q)(2P+Q)},
\]

\[
H_h=\rho_{34}^{1-h}
\frac{9(P+Q)-4R}
{9(P+2Q)(2P+Q)-18(P+Q)R+4R^2}.
\tag{12}
\]

The probes may have \(h=2\), so this example does not rely on violating dimension-one shortening. The local source expansion of (9) also has its expected direct geometric margin; the real poles in (10) lie outside the direct source balls relative to the probe at zero.

This is an analytic example, **not** a weak-CFT completion or a counterexample to the desired continuation theorem. In fact, it fails a stronger already available finite-probe spectral condition. With \(x=e\), \(y=r\Omega\), its \(U\) is proportional to

\[
\frac{1+r^2}{(1+2r^2)(2+r^2)},
\tag{13}
\]

which has poles at \(r=\pm i/\sqrt2\) inside the radial unit disk. Multiplying by \(\rho_{xy}^{-1}\) to form the corresponding two-\(J\) function does not remove them. The established spectral ordering of a genuine finite-probe two-field function is holomorphic on the universal cover of that punctured disk. Thus this example cannot have all those spectral properties.

The example isolates a concrete remaining implication: the vacuum-kernel and separating-sphere construction reach (7), while the finite-probe radial spectral holomorphy must be used to control the harmonic component's continuation across the antiparallel set. It would be incorrect either to infer global continuation from the local harmonic germ alone or to treat (9) as an obstruction satisfying every weak axiom.

## Fractional-power comparison

A sharper comparison survives radial holomorphy and weak Huygens support, but fails a finite positive conformal-module condition. It therefore identifies an additional ingredient needed in a continuation proof. Put \(A=x^2\), \(B=y^2\), \(s=x\cdot y\), and, for \(0<a<1\), define

\[
U_a=A^{-a}B^{a-1}+A^{a-1}B^{-a},
\qquad
L=\sqrt{AB-s^2},\qquad
\zeta_\pm=s\pm iL,
\]

\[
D_p=\frac{\zeta_+^p-\zeta_-^p}{\zeta_+-\zeta_-}.
\tag{F1}
\]

The powers use the branches continued from the positive diagonal. If \(s=\sqrt{AB}\cos\theta\), \(0\leq\theta<\pi\), then

\[
D_p=(AB)^{(p-1)/2}\frac{\sin(p\theta)}{\sin\theta}.
\]

The local harmonic projection is

\[
\boxed{
H_a=(A^{a-1}+B^{a-1})D_{1-a}
 +(A^{-a}+B^{-a})D_a.
}
\tag{F2}
\]

For verification, on the complex null hypersurface \(\rho_{xy}=A+B-2s=0\), the two roots \(\zeta_\pm\) are \(A,B\). Substitution into (F2) gives \(U_a\), so their local analytic difference is divisible by \(\rho_{xy}\). Each summand in (F2) is harmonic in \(x\): the angular function \(\sin(p\theta)/\sin\theta\) on \(S^3\) has eigenvalue \(-(p^2-1)\), and both radial powers \(|x|^{p-1}\) and \(|x|^{-p-1}\) solve the associated harmonic equation. Symmetry gives harmonicity in \(y\).

Both \(U_a\) and \(H_a\) are symmetric, homogeneous of degree minus two, and inversion covariant with endpoint weights \((1,1)\). Under inversion, \(\zeta_\pm\) divide by \(AB\), giving the same overall factor \(AB\) in each term of (F2). A covariant four-point version of \(U_a\), for equal scalar probe dimension \(h\), is
\(\rho_{34}^{1-h}(P^{-a}Q^{a-1}+P^{a-1}Q^{-a})\), with \(P,Q\) as above. Thus the example can use \(h\geq2\) and does not invoke shortened probe modules.

The harmonic coefficient is singular at every antiparallel configuration. With \(A,B>0\) fixed and \(\theta\uparrow\pi\),

\[
H_a\sim\frac{\sin(\pi a)}{L}
\left[
\left(\frac AB\right)^{a/2}+\left(\frac BA\right)^{a/2}
+\left(\frac AB\right)^{(1-a)/2}
+\left(\frac BA\right)^{(1-a)/2}
\right].
\tag{F3}
\]

The coefficient is strictly positive. In particular, at \(A=B\) it is \(4\sin(\pi a)/L\).

### Radial and Huygens property

Consider the exact proposed diagonal finite-probe function

\[
G_{a,\epsilon}(x,y)
=\langle O^\dagger(\infty)J(x)J(y)O(0)\rangle_{\rm proposed}
=\rho_{xy}^{-2}+\epsilon\,\rho_{xy}^{-1}U_a(x,y),
\tag{F4}
\]

where \(O\) is a normalized scalar probe of dimension \(h\geq2\) and \(\epsilon>0\). This is only a proposed mixed function, not a complete CFT datum. Put \(x=\Omega_1\), \(y=r\Omega_2\), \(c=\Omega_1\cdot\Omega_2\), and \(q=1-2rc+r^2\). Then

\[
U_a=r^{2a-2}+r^{-2a},\qquad
r^{h+2}\bigl(G_{a,\epsilon}-q^{-2}\bigr)
=\epsilon\sum_{\ell\geq0}
\left(r^{h+2a+\ell}+r^{h+2-2a+\ell}\right)C_\ell^1(c).
\tag{F5}
\]

This is holomorphic on the universal cover of the punctured radial disk. Every displayed angular kernel \(C_\ell^1\) is positive by the spherical-harmonic addition theorem, and the coefficients are positive. Their outgoing growth is polynomial. Thus the simple finite-input positive radial/angular spectral test that excluded (9) does not exclude (F4).

The cylinder-normalized correction, with \(r=e^{-\tau}\), is

\[
W_a(\tau,c)
=\frac{\cosh((2a-1)\tau)}{\cosh\tau-c}.
\tag{F6}
\]

It is meromorphic in \(\tau\); its two ordered boundary values agree away from \(\cos t=c\). The weak commutator has null support and pole order at most one. Hence radial holomorphy, these positive outgoing coefficients, and weak Huygens support are jointly insufficient to eliminate the antiparallel singularity of its harmonic projection.

At \(a=1/2\), the transition frequencies in (F5) are already integral and \(W_a=1/(\cosh\tau-c)\) is periodic in imaginary cylinder time. The harmonic singularity persists. Rational dependence on the radial variable alone must therefore be distinguished from a rational, positive conformal expansion in all spacetime coordinates.

### Finite descendant obstruction

Full positive conformal-module consistency excludes the **exact positive diagonal correction (F4)**. Set

\[
b=\min(a,1-a)\in(0,1/2],\qquad \Delta=h+2b.
\tag{F7}
\]

Its lowest new output is a scalar primary direction \(A_\Delta\) of energy \(\Delta\). The leading squared OPE coefficient is \(|C|^2=\epsilon\), or \(2\epsilon\) if \(a=1/2\). If several fields share this dimension, take the normalized active scalar combination. The candidate has no scalar angular coefficient at output energy \(\Delta+2\): the two correction towers in (F5) have spin exactly \(\ell\), while the identity contribution \(r^{h+2}q^{-2}\) could meet that energy only at level \(2b=1\), where it has spin one.

Conformal three-point covariance instead forces a nonzero overlap with the scalar Laplacian descendant. With \(\|A_\Delta\|=1\), let
\(\gamma=(\Delta+2-h)/2=1+b\). Differentiating the usual three-point generating factor gives

\[
\langle P^2 A_\Delta|J(x)O(0)\rangle
=4\gamma(\gamma-1)C\,|x|^{\Delta-h},
\qquad
\|P^2 A_\Delta\|^2=32\Delta(\Delta-1)>0.
\tag{F8}
\]

Consequently the scalar norm coefficient at energy \(\Delta+2\) must be at least

\[
|C|^2\frac{b^2(1+b)^2}{2\Delta(\Delta-1)}>0,
\tag{F9}
\]

contradicting its zero value in (F5). This is a finite descendant constraint, not an assumption of integral mixed spectra or a global bilocal algebra. Negative \(\epsilon\) already fails positivity at the lowest new scalar energy. The null-cone identity, harmonic radial equation, cylinder normalization, and coefficient in (F9) were checked by the finite symbolic [calculation](../temp/bilocal-fractional.py), run through uv.

The scope of the exclusion matters. It does **not** exclude the biharmonic germ (F2) from an arbitrary full correlator. Adding \(\rho_{xy}\) times a local analytic regular term to \(U_a\) leaves its harmonic projection unchanged but changes the mixed-channel norm coefficients, potentially supplying the missing descendant contribution. Nor does the positive diagonal argument directly apply to an off-diagonal matrix element between different probes. The comparison isolates a necessary positive conformal-module test for the exact ansatz; no claim of a complete hierarchy, or exclusion of every antiparallel singularity compatible with one, is made.

## Spectral continuation target

The [cylinder-boundary theorem](cylinder-boundary.md) gives, for homogeneous finite probes,

\[
W^>_{u,v}(\tau,\Omega_1,\Omega_2)
=e^{h_u\tau}\sum_Ae^{-E_A\tau}
\overline{M_{Au}(\Omega_1)}M_{Av}(\Omega_2),
\qquad \Re\tau>0,
\tag{14}
\]

and the opposite ordering for \(\Re\tau<0\). The spectral sums have polynomial boundary growth at each fixed input cutoff. They remain valid without an invariant product domain. The known global weak Minkowski Huygens property for \(J\) glues the two boundary distributions at nonnull common-chart pairs; the polynomial-locality identity controls the null singularity order.

A possible next step is to show that these facts force the harmonic coefficient extracted from (14) to be regular at the omitted Euclidean configurations. Merely applying a local harmonic-projection formula to (14) does not establish preservation of its full spectral domain: harmonic projection is not pointwise subtraction of a known global function.

There is a useful conditional route if integral relative transitions for \(J\) can be established separately. Then the finite-probe orderings are periodic in imaginary cylinder time, and may be treated as single-valued functions of \(r=e^{-\tau}\). Huygens gluing would leave only the two null-circle locations \(r=e^{\pm i\theta}\), with pole order at most two, while the finite probe energies bound the orders at zero and infinity. This would give a finite meromorphic problem in the radial variable and a route toward rational mixed four-point functions. Integrality, the requisite full winding identification, and the subsequent harmonic extraction are not proved in this note. Positive energy alone has not been substituted for those statements.

The [pair-cover theorem](pair-cover-positivity.md) also gives the actual Hilbert vectors of words \(A J J\). Locally, the same harmonic extraction can therefore produce a Hilbert-valued \(V\)-with-one-probe vector. This is stronger than a scalar germ but does not by itself extend that vector across the exceptional geometry or bound its norm uniformly in the incoming probe energy. No bilocal Jacobi identity or mode algebra is asserted.

## Local operator transport boundary

The Hilbert-valued \(A J J\) extraction suggests transporting a local bilocal operator by the conformal group. Simultaneous translations and dilations can geometrically move any fixed Minkowski pair into a small coincidence neighborhood. The domain issue is nevertheless different from transporting the already globally defined individual field \(J\).

For a local bilocal test \(f\), finite-input extraction supplies \(V(f)u\) for \(u\in\mathcal D\). To transport it to a distant pair one would need to know that \(V(f)U(g)u\) is a Hilbert vector. The [individual-field orbit proof](conformal-orbit-domain.md) obtained the corresponding statement by identifying it with a transformed test map that was already defined on finite inputs. For \(V\), that transformed test can leave the initial coincidence patch. Its existence is then the continuation conclusion being sought.

Thus local infinitesimal covariance does not, without another argument, supply the missing bilocal orbit domain. It gives finite coefficient identities, while \(U(g)u\) generally has infinitely many radial-energy components. The available local \(A J J\) construction supplies no uniform estimate summing their incoming-energy tails. A proof may still integrate the local covariance by some independent analytic mechanism, but the existing individual-field theorem cannot be applied by changing “one argument” to “two arguments” and omitting this domain step.
