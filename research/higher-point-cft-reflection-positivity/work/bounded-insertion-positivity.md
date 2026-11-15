# Reflection positivity with bounded annular insertions

Status: a restricted all-length consequence of the exact weak axioms, obtained on 2026-11-15; not independently reviewed. Bounded annular field transfers permit arbitrarily many insertions of those fields around two arbitrary fields. The argument identifies the prescribed hierarchy by successive uses of its original single-pair OPE, without assuming a simultaneous OPE or equating a newly constructed positive hierarchy with the original one. Applying the Gaussian radial estimate gives this result for real scalars with exact generalized-free self-four-point functions. The unrestricted proposition remains unresolved.

## Statement

Let \(\mathcal G\) be a collection of primary multiplets, closed under adjoints, for which every component has a bounded canonical annular transfer

\[
\mathcal A_F(R_{\rm out};r,\Omega;R_{\rm in})
=R_{\rm out}^{-D}F(r\Omega)R_{\rm in}^{D},
\qquad R_{\rm in}<r<R_{\rm out}.
\tag{1}
\]

This equation specifies the matrix entries on finite-energy vectors; it does not presume separate domains for its undamped factors. It suffices to have these bounds for all positive margins. They may depend on the field and geometry; no estimate uniform over field labels is required.

**Theorem.** Every finite mixed reflection Gram matrix on words with at most two insertions outside \(\mathcal G\) is positive semidefinite, with arbitrarily many insertions from \(\mathcal G\). Finite descendants of the chosen fields, the empty word, and the compact smearings in the fixed proposition are included. Moreover, all these words have their prescribed Gram products realized in the original one-field Hilbert completion \(\mathcal H\).

The [Gaussian radial bound](gaussian-radial-bound.md) proves (1) for every real scalar with an exact generalized-free self-four-point function, including the free-scalar endpoint by its separate harmonic proof. Thus \(\mathcal G\) may contain any collection of such scalars. Their mixed four-point functions need not themselves be Gaussian, and no mutual commutator assertion is used here.

The [spinning extension](spinning-gaussian-extension.md) adds all components of bosonic multiplets with a fully Gaussian tensor four-point kernel to this controlled class. The theorem below needs no further change for those finite tensor component spaces.

## Reflection ball and nested seed

Use the unit reflection sphere. Conformal covariance transports this form to the requested reflection hyperplane, with the prescribed component and conjugation factors. The source's Section 3 already realizes all words of length at most two in \(\mathcal H\), including their mixed Gram products.

For a word of length \(n\geq3\) with at most two labels outside \(\mathcal G\), select two labels containing all of those exceptional labels. If there is fewer than two, fill the selected pair with labels from \(\mathcal G\). Put this pair at distinct positions inside a ball of radius \(R_0<1\) centered at zero. Place the remaining \(k=n-2\) insertions at \(r_j\Omega_j\), with

\[
R_0<r_1<R_1<r_2<\cdots<R_{k-1}<r_k<R_k=1.
\tag{2}
\]

The selected pair need not contain the origin. These strict inequalities specify a nonempty open set of configurations for every word label. The locked OPE explicitly permits a center distinct from both sources, provided that they are the closest insertions to it; see equation \(\mathrm{OPEgeneral}\) and the ball condition in [the source](../input/arxiv-2104.02090v2/source/paper2.tex).

Let \(u_0\) be the ordinary pair state normalized to the sphere of radius \(R_0\). Its canonical OPE about zero has finite total-energy truncations

\[
u_{0,\Lambda}=P_{\leq\Lambda}u_0
\longrightarrow u_0\quad\text{in }\mathcal H.
\tag{3}
\]

Each such truncation is a finite local-field combination at zero. It respects the source grouping: finitely many primary-and-descendant-level groups occur below each cutoff, and any basis change is within those finite groups. Exact local null decoupling removes any null representative ambiguity.

The product of the bounded maps (1) defines

\[
v_W
=\mathcal A_{F_k}(1;r_k,\Omega_k;R_{k-1})
\cdots
\mathcal A_{F_1}(R_1;r_1,\Omega_1;R_0)u_0.
\tag{4}
\]

The existence of (4) alone is not the positivity proof. The rest of the argument shows that its inner products are the prescribed correlators.

## Induction hypothesis

Let \(\mathcal F_n\) consist of words of length at most \(n\) with at most two labels outside \(\mathcal G\). Maintain the following assertions:

* The prescribed mixed Gram kernel on \(\mathcal F_n\), including finite descendants, is positive and realized in \(\mathcal H\).
* On the nested seed (2), its Hilbert vector is (4).
* When one finite local field is at zero and all other insertions belong to \(\mathcal G\) at successively larger radii, its vector is the corresponding product of the maps (1) applied to that finite local state.

The last assertion allows arbitrary spinning and descendant local states at zero. A finite linear combination is handled by linearity.

These assertions hold for \(n\leq2\). For the centered pair, equality with its canonical annular matrix follows by testing against every finite-energy one-field state: these entries are the prescribed three-point coefficients. Both sides are Hilbert vectors by the two-insertion theorem, so their equality is determined by this dense set of probes. No higher-point input is needed for this initial identification.

## Canonical truncation at the induction step

Suppose the assertions hold through \(n-1\). Take a length-\(n\) word in the seed (2), and replace its inner pair by its finite local OPE truncation. Call the resulting finite sum of reduced words \(V_\Lambda(W)\). Each reduced word has length \(n-1\), contains one local output at zero, and has only \(\mathcal G\) fields outside it. The centered assertion at length \(n-1\) therefore gives its exact Hilbert vector as the outer product in (4) applied to the corresponding finite local state. Consequently

\[
v_{V_\Lambda(W)}
=\mathcal A_{F_k}\cdots\mathcal A_{F_1}P_{\leq\Lambda}u_0
\longrightarrow v_W
\quad\text{in }\mathcal H.
\tag{5}
\]

This is the norm estimate that was missing for arbitrary insertions. It uses only bounded outer transfers and the known pair convergence (3); it does not differentiate or jointly resum a higher-point OPE.

For an ordinary word \(Q\in\mathcal F_{n-1}\), all its reflected points are outside the unit ball. The selected ket pair therefore has its literal single-pair OPE against \(Q\) and against all uncontracted ket insertions. By the induction hypothesis and (5),

\[
\begin{aligned}
B(Q,W)
&=\lim_{\Lambda\to\infty}B(Q,V_\Lambda(W))\\
&=\lim_{\Lambda\to\infty}\langle v_Q,v_{V_\Lambda(W)}\rangle
=\langle v_Q,v_W\rangle.
\end{aligned}
\tag{6}
\]

The already positive analytic kernel on \(\mathcal F_{n-1}\) has Hilbert-valued analytic configuration maps. Differentiate the established identity (6) in \(Q\)'s positions to obtain it also for its finite descendants. This differentiates an identity of actual analytic functions, not the infinite source OPE. In particular, (6) applies to every finite reduced word appearing in another \(V_\Lambda\).

Now take another new word \(W'\), with its own nested seed and the same reflection sphere. All-point Hermiticity and (6) imply

\[
B(W',V_\Lambda(W))
=\langle v_{W'},v_{V_\Lambda(W)}\rangle.
\tag{7}
\]

The left side tends to \(B(W',W)\) by one ordinary single-pair OPE in \(W\). The right side tends to \(\langle v_{W'},v_W\rangle\) by (5). Hence

\[
\boxed{B(W',W)=\langle v_{W'},v_W\rangle}
\tag{8}
\]

on the mixed seed, together with the old words. In particular, every finite Gram matrix there is positive. The two limits were used successively with a finite local output at each intermediate step; no absolute double-series convergence was presumed.

## Centered word and analytic propagation

For a centered length-\(n\) word with one arbitrary local field at zero and all other fields in \(\mathcal G\), select that field and the innermost outer field as the initial pair. The preceding construction applies. Its pair vector equals the first annular map applied to the finite central state, by the two-word identification described above. Formula (4) therefore equals the full sequence of annular maps on that state. This proves the centered assertion needed at the next induction step. A descendant central field can be obtained by finite differences of its insertion near zero, or by the already established finite-source descendant OPE theorem; its pair norm and finite local coefficients have the same identification.

For each fixed list of primary labels, the distinct-point configuration space inside a ball is connected for \(d\geq3\). Its reflection Gram kernel is jointly real analytic, including all mixed blocks between different labels and word lengths. The [analytic-kernel propagation theorem](analytic-route.md) extends the seed positivity to every configuration. Applying it to arbitrary finite collections of labels proves full mixed positivity on \(\mathcal F_n\).

There is also no new orthogonal Hilbert component hidden by this continuation. Form the positive kernel Hilbert space just obtained; it contains the original \(\mathcal H\) through its one- and two-field subfamily. Its point-word feature maps are real analytic, as follows from the convergent double Taylor series of the positive analytic kernel. The projection of each feature map onto \(\mathcal H^\perp\) vanishes on the seed by (8). Testing that projection against any fixed Hilbert vector and using analytic uniqueness on the connected configuration space shows it vanishes everywhere. Thus every new word is still represented in \(\mathcal H\), and its identification on the seed is preserved.

Finite differences then give the corresponding assertion for all finite descendants, jointly with primary words. This establishes every induction assertion at length \(n\). Since a finite Gram test has a finite maximum word length, induction proves the theorem at arbitrary length.

Finally, transport from the reflection ball to the reflection half-space. The tensor reflection and conformal factors act by the prescribed finite linear transformations on components and preserve positivity by congruence. Compactly supported smearings follow by Riemann approximation of the already positive point kernel on the separated compact supports in the fixed proposition, exactly as in the earlier pair-cover theorem.

## Consequence and limitation

For a scalar with an exact generalized-free self-four-point function, the earlier pair-cover argument only reached four scalar insertions per word, and one arbitrary field together with two scalar insertions. The present result removes that length restriction: every word with any number of these scalars and at most two other insertions belongs to one positive mixed family.

In particular, all scalar-only reflection tests at every insertion number are positive. A negative test in an admissible completion must include a word with at least three insertions whose annular transfer bounds have not been established. This is a restriction on a possible counterexample, not a proof that all other fields possess such bounds.

The theorem alone is a positivity result. The subsequent [Gaussian rigidity proof](gaussian-rigidity.md) uses the c-number Minkowski commutator, its invariant domain, and a direct radial spectral identification to show that the scalar-only hierarchy is Gaussian. Its forced Wick composites also belong to the restricted mixed positive family by point-splitting limits. Neither result controls arbitrary words containing three or more unrestricted fields, which remain central to the original six-point milestone.
