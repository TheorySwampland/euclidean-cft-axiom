# Operator route

Date: 2026-11-15. Status: substantive obstruction and reduction; no proof or counterexample to the fixed proposition.

Subsequent result: the generic open-domain scalar lemma proposed near the end of this initial note is false by [general-seed.md](general-seed.md). [The Schur continuation](schur-route.md) explains how the same construction defeats the associated evaluation-norm bound. The CFT-specific operator-domain question remains open.

## Source and scope

The governing input is [the fixed proposition](../input/108-higher-point-cft-reflection-positivity.md). The baseline used here is Section 3.1–3.2 of [Kravchuk–Qiao–Rychkov v2](../input/arxiv-2104.02090v2/source/paper2.tex), especially the source labels `OPEhilbert`, `HCFTinner`, and the discussion following them. Its Appendix B (`OShigher`) identifies the failure of independently truncated repeated OPEs to be conjugate approximants. The arguments below preserve that distinction; no multipoint Hilbert space is assumed.

## Available Hilbert space

Two-point positivity gives the Hilbert space \(H\) obtained from finite primary/descendant states after quotienting null vectors and completing. Let \(D\subset H\) be the finite-energy span and let \(L\) be the positive radial energy operator. The spectrum of \(L\), including descendants, is locally finite. Section 3 proves that all words of length at most two give vectors in this same \(H\), with their inner products equal to the prescribed correlators.

In particular a two-field OPE produces a sequence \(v_N\in D\) converging in \(H\) to \(v\). Appending a third field is an operator-domain problem: a closed or closable field operator need not act on \(v\), and \(v_N\to v\) does not imply convergence of the images.

An undamped point field on a quantization sphere cannot simply be declared to be an operator on \(D\). Its column norm would involve a coincident reflected insertion. A safe candidate is the annular transfer matrix

\[
T_{a,b}=e^{-aL}\,\varphi(1)\,e^{-bL},\qquad a,b>0,
\]

where the middle expression initially denotes its three-point matrix coefficients in the energy basis. The positive radial margins ensure that each column has a finite norm, represented by a separated four-point function. The reflected conjugate matrix with the margins interchanged has the same property. Consequently, once the geometric normalization is fixed, the resulting densely defined matrix operator has a densely defined adjoint and is closable. This is a useful construction, but it does not show boundedness, a common invariant domain, or that a two-field OPE vector belongs to its closure domain.

The precise remaining estimate is a graph-norm or weak-boundedness estimate, for example

\[
\sup_N\|T_{a,b}v_N\|<\infty
\]

together with scalar convergence against a total family. Such an estimate would put the coordinatewise limiting functional in \(H\). To identify the six-point function with its norm still requires the corresponding two-sided limit argument. Merely knowing the scalar limits against every finite-energy vector is insufficient for the uniform boundedness principle: its hypothesis concerns every vector of the Banach space, not only a dense algebraic domain.

## Elementary domain failure

Even a closed self-adjoint operator illustrates the gap. On \(\ell^2(\mathbb N)\), take \(Te_n=ne_n\) and \(v=\sum_{n\geq1}n^{-1}e_n\). Then \(P_Nv\to v\), and every coordinate of \(TP_Nv\) converges, while

\[
\|TP_Nv\|^2=N.
\]

Thus \(v\notin\operatorname{Dom}(T)\). No application of closability repairs this. Without an energy-growth estimate, damping need not repair the abstract problem either: with \(L e_n=ne_n\), \(T e_n=e^{n^2}e_n\), and \(v=\sum e^{-n}e_n\), the vector \(e^{-tL}v\) lies outside \(\operatorname{Dom}(T)\) for every finite \(t>0\). These examples are operator obstructions, not admissible CFT hierarchies.

## Positive matrix with a negative iterated sum

This explicit calculation isolates the limit-order failure more sharply than the operator example. Let \(c_n>0\), suppose

\[
R=\sum_{n=1}^{\infty}c_n^{-1}<\infty,
\qquad 0<\alpha\leq R^{-1},
\]

and define on finitely supported complex sequences

\[
q(x)=\sum_{n=1}^{\infty}c_n|x_n-x_{n+1}|^2-\alpha|x_1|^2.
\]

For finite support, \(x_1=\sum_n(x_n-x_{n+1})\). Weighted Cauchy–Schwarz gives

\[
|x_1|^2\leq R\sum_n c_n|x_n-x_{n+1}|^2,
\]

so \(q(x)\geq0\). The associated infinite Hermitian matrix \(A\) has

\[
A_{11}=c_1-\alpha,\quad
A_{nn}=c_{n-1}+c_n\ (n\geq2),\quad
A_{n,n+1}=A_{n+1,n}=-c_n,
\]

with all other entries zero. Every finite principal matrix is positive semidefinite. Every row sum is finite, but

\[
\sum_j A_{1j}=-\alpha,
\qquad \sum_j A_{nj}=0\quad(n\geq2).
\]

Hence both iterated sums exist with an absolutely summable sequence of row/column sums, and

\[
\sum_n\left(\sum_j A_{nj}\right)
=\sum_j\left(\sum_n A_{nj}\right)=-\alpha<0.
\]

For the equal finite cutoff \(u^{(N)}=(1,\ldots,1,0,\ldots)\), however,

\[
q(u^{(N)})=c_N-\alpha\geq0.
\]

For \(c_n=2^n\) and \(\alpha=1\), the symmetric finite-cutoff values diverge, although both iterated limits equal \(-1\). Therefore even equality of both iterated scalar sums, their absolute convergence after the inner sum, and positivity of every finite coefficient Gram matrix do not suffice to conclude positivity of the iterated value. This is an abstract example only: it supplies neither conformal covariance nor all-point OPE identities.

## Radial damping in the example

Take \(c_n=2^n\), \(\alpha=1\), and put \(x_n(r)=r^{n-1}\). In the absolute convergence region \(|2rs|<1\), the polarized form is

\[
K(r,s)
=\frac{2(1-r)(1-s)}{1-2rs}-1
=\frac{(1-2r)(1-2s)}{1-2rs}.
\]

On \(|r|,|s|<1/\sqrt2\), this is a positive kernel:

\[
K(r,s)=(1-2r)(1-2s)\sum_{m\geq0}2^m r^m s^m.
\]

The formal iterated value at \(r=s=1\) is \(-1\). The rational continuation has a pole at \(r=s=1/\sqrt2\), so there is no globally real-analytic diagonal path carrying this positive region to the negative value. In particular this example does not defeat the analytic continuation strategy in [the analytic route](analytic-route.md).

There is a second useful failure: for a generic fixed \(s\), the outer weighted row series has geometric convergence condition \(|2rs|<1\). The exceptional cancellation at \(s=1\) does not extend to an open neighborhood. The source OPE is required at every configuration in an open geometric domain. A successful counterexample must accommodate that stronger condition, and a successful proof may exploit it.

## Remaining analytic lemma

A promising reduced question is the following. Let \(A\) be positive semidefinite on finite sequences, and let \(E_k\to\infty\) be a locally finite energy sequence. Suppose a Hermitian jointly real-analytic kernel on an open quadrant is represented in both orders by

\[
K(t,s)=\sum_k e^{-E_kt}\left(\sum_l A_{kl}e^{-E_ls}\right),
\]

with the scalar inner and outer series absolutely convergent in the precise grouped sense at every real point of that quadrant. Does this force positivity on some nonempty open subset, or directly on the quadrant?

No proof is claimed here. This is stricter than the negative-iterated-sum example and weaker than assuming regular or absolute convergence of the full double series. The dedicated Dirichlet-series route investigates it. If a local positive region can be obtained, analytic kernel continuation is the route to arbitrary configurations; an extra global energy estimate may then be avoidable.

## Outcome

The useful results of this route are the explicit positive-matrix obstruction, its exact damped kernel, and identification of the operator-domain gap. Neither the operator construction nor the obstruction settles the CFT proposition. The strongest next target is the open-domain Dirichlet-series lemma, while retaining the source's finite grouping within each primary and descendant level.
