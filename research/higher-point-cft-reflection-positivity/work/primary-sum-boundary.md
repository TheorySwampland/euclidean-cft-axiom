# Primary-sum and trace boundary

Status: an explicit admissible positive hierarchy excludes a trace-based shortcut for the remaining primary sum. Recorded 2026-11-15; not independently reviewed. This is not a counterexample to reflection positivity. It shows that summing the Hilbert–Schmidt bounds in [the family-transfer theorem](family-transfer.md) is stronger than the requested operator or actual-source control.

## A locally finite hierarchy with infinite thermal trace

Fix \(d\geq3\), and choose an integer \(n_0>(d-2)/2\). For every integer \(n\geq n_0\), take

\[
m_n=\lceil e^{n^2}\rceil
\]

independent real scalar generalized free fields \(\phi_{n,j}\), \(1\leq j\leq m_n\), of dimension \(n\), with normalized two-point functions. Include their finite Wick composites, primary decompositions, and descendants. Use the ordinary finite-excitation bosonic Fock space over the direct sum of their positive one-particle conformal modules.

This gives one complete hierarchy, not a limit of partially specified correlators. Each local field is a finite Wick polynomial, and every fixed finite tuple of local fields involves only finitely many species. Its correlators and all single-pair OPEs are therefore those of a finite tensor product of standard positive generalized free theories.

The finite-species Fock and composite-field construction is reviewed in [El-Showk–Papadodimas, Sections 4.2–4.3](https://arxiv.org/pdf/1101.4163#page=32). Admissibility here is checked against the locked weak axioms; the additional stress-tensor and thermal-consistency assumptions discussed later in that paper are not premises of the present problem.

The spectrum is locally finite. At any fixed total energy \(L\), only species with \(n\leq L\) can occur, and there are finitely many of them. There are finitely many one-particle descendant states below \(L\), and particle number is at most \(L/n_0\). The full finite-excitation energy space below \(L\) is consequently finite dimensional. Its decomposition into conformal primaries and descendants preserves this property.

The standard positive Fock construction supplies conformal covariance, Hermiticity, separated real analyticity, and all finite-word reflection positivity. Its source OPE also has the required absolute primary-and-level grouping: after choosing a separating sphere, the finite source word and reflected finite spectator word are genuine Fock vectors. Orthogonal projection onto a primary module and descendant level gives the canonical finite group, and Cauchy–Schwarz bounds the sum of absolute scalar pairings by the product of the two vector norms. The source's infinite grouping is therefore respected. The identity is the unique zero-energy state.

Despite local finiteness, for every \(\beta>0\),

\[
\operatorname{Tr}_{\mathcal H}e^{-\beta D}
\geq\sum_{n\geq n_0}m_ne^{-\beta n}
=\infty.
\tag{1}
\]

The lower bound already counts only the fundamental one-particle primaries. No thermal trace-class assumption follows from the weak axioms.

## A bounded damped field which is not Hilbert–Schmidt

Choose one species as a fixed active field \(\psi\), of dimension \(\delta\geq n_0\). Split the Hilbert space and radial generator as

\[
\mathcal H=\mathcal H_{\rm act}\otimes\mathcal H_{\rm sp},
\qquad
D=D_{\rm act}\otimes1+1\otimes D_{\rm sp}.
\tag{2}
\]

The field acts only in the active factor. On the finite-energy core,

\[
e^{-aD}\psi(e)e^{-bD}
=T_{\rm act}(a,b)\otimes e^{-(a+b)D_{\rm sp}},
\qquad a,b>0.
\tag{3}
\]

Here \(e\) is a unit vector and \(T_{\rm act}=e^{-aD_{\rm act}}\psi(e)e^{-bD_{\rm act}}\).

For completeness, this active operator is bounded. Let \(d_1\) be the active one-particle energy and \(h\) the formal evaluation vector at \(e\). Its damped norm is

\[
\|e^{-s d_1}h\|^2
=e^{-2s\delta}(1-e^{-2s})^{-2\delta}<\infty
\qquad(s>0),
\tag{4}
\]

by the scalar two-point kernel. Write the field as \(a^\dagger(h)+a(h)\). With \(c=a+b\),

\[
e^{-aD_{\rm act}}a^\dagger(h)e^{-bD_{\rm act}}
=a^\dagger(e^{-a d_1}h)e^{-cD_{\rm act}}.
\tag{5}
\]

The Fock estimate \(\|a^\dagger(v)(N+1)^{-1/2}\|\leq\|v\|\) and
\(D_{\rm act}\geq\delta N\) bound its norm by

\[
\|e^{-a d_1}h\|\,
\sup_{k\geq0}\sqrt{k+1}\,e^{-c\delta k}<\infty.
\tag{6}
\]

The annihilation term is bounded by taking the adjoint of the same estimate with \(a,b\) exchanged. Thus \(T_{\rm act}\), and hence (3), has a bounded extension for every positive pair of margins.

It is nevertheless never Hilbert–Schmidt. Let \(|n,j\rangle\) run over spectator fundamental primaries and use the orthonormal input states
\(|0\rangle_{\rm act}\otimes|n,j\rangle_{\rm sp}\). Their output squared norms are

\[
\|T_{\rm act}|0\rangle_{\rm act}\|^2e^{-2(a+b)n},
\]

where the first factor is finite and strictly positive by (4). Summing over these inputs gives

\[
\|e^{-aD}\psi(e)e^{-bD}\|_{\rm HS}^2
\geq
\|T_{\rm act}|0\rangle_{\rm act}\|^2
\sum_{n,j}e^{-2(a+b)n}
=\infty.
\tag{7}
\]

Removing the one active species from the spectator count does not affect the divergence.

## Consequence for summing family bounds

Choose \(a\) beyond the common outgoing margin in the family-transfer theorem. Each
\(P_Ae^{-aD}\psi(e)e^{-bD}\) is then Hilbert–Schmidt, including all descendants of \(A\). Orthogonality of the output family projections gives

\[
\sum_A\|P_Ae^{-aD}\psi(e)e^{-bD}\|_{\rm HS}^2
=\|e^{-aD}\psi(e)e^{-bD}\|_{\rm HS}^2
=\infty.
\tag{8}
\]

In contrast, the operator norms of the partial primary projections obey

\[
\|\Pi_Le^{-aD}\psi(e)e^{-bD}\|
\leq\|e^{-aD}\psi(e)e^{-bD}\|<\infty
\tag{9}
\]

uniformly in \(L\). Thus divergence of a summed Hilbert–Schmidt majorant is compatible with the exact uniform operator bound that would be useful for positivity. It is not evidence for a negative kernel.

The source-specific target is weaker still. A fixed pair of local fields in this example uses finitely many species; most of the immense spectator spectrum never appears in that pair's state. An estimate which discards this source structure and counts every primary can fail for a reason unrelated to the target reflection form.

The remaining primary sum therefore needs an operator-norm, actual-source, or distributional estimate that retains the shared channel structure. A thermal partition function, summable family Hilbert–Schmidt norm, or global spectral-density assumption cannot be inserted as an automatic consequence of the stated weak axioms.
