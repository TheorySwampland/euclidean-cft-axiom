# Tube route

Date: 2026-11-15. Status: a proved bound and an explicit obstruction to a proposed complex-extension strategy. The fixed CFT proposition remains unresolved. The general scalar positivity lemma was subsequently refuted in [general-seed.md](general-seed.md), even with full-product holomorphy.

## Question

In the notation of [the OPE reduction](ope-kernel-reduction.md), write the contraction variables logarithmically. The abstract kernel has scalar expansions

\[
F(z,s)=\sum_i e^{-E_i z}h_i(s),\qquad
h_i(s)=\sum_j A_{ij}e^{-E_j s},
\]

initially with \(s>0\) real and \(\operatorname{Re}z>0\). The inner and outer sums are separately absolutely convergent at every real positive pair. The reversed expansion defines the other arm of the holomorphic cross. The matrix \(A\) is positive semidefinite on finite sequences, and the energies are nonnegative and locally finite.

A possible strategy was to use boundedness and almost periodicity in the imaginary directions to extend \(F\) to a full product of right half-planes. The calculation below proves that even a product of sufficiently far-right half-planes need not be available. This failure does not refute positivity on the real domain.

## Bound from Baire category

Fix \(a>0\) and a compact nondegenerate interval \(I\subset(0,\infty)\). Define

\[
M_a(s)=\sum_i e^{-aE_i}|h_i(s)|.
\]

The function is finite by the outer convergence assumption. Every finite partial sum is continuous, so \(M_a\) is lower semicontinuous. The closed sets \(\{s\in I:M_a(s)\leq m\}\), for positive integers \(m\), cover \(I\). Baire's theorem gives a nonempty open subinterval \(J\subset I\) and a constant \(M\) such that

\[
M_a(s)\leq M\quad(s\in J).
\]

Consequently

\[
|F(z,s)|\leq M\qquad
(\operatorname{Re}z\geq a,\ s\in J).
\]

Hermiticity gives the analogous bound on the swapped cross. There is also a useful uniform tail estimate after any further damping \(\delta>0\):

\[
\sum_{E_i>L}e^{-(a+\delta)E_i}|h_i(s)|
\leq e^{-\delta L}M,
\qquad s\in J.
\]

Thus \(F(z+i\tau,s)\) is uniformly almost periodic in \(\tau\), uniformly for \(s\in J\) and \(\operatorname{Re}z\geq a+\delta\). Indeed the finite-energy part is a trigonometric polynomial with coefficients uniformly bounded on this set, and the displayed estimate controls the tail uniformly. Finite collections of real frequencies have relatively dense simultaneous approximate periods, which supplies the usual uniform almost periodicity statement.

This bound does not make \(s\mapsto F(\cdot,s)\) a holomorphic map into \(H^\infty\) of a half-plane. That assertion would need uniform control for complex \(s\) near \(J\). Bounds on real \(s\) and scalar holomorphic continuations do not establish it. The counterexample below shows that a straightforward full-product extension conclusion is actually false, even with positivity already present.

## One positive block

For \(i,j\in\mathbb Z_{\geq0}\), put

\[
B_{ij}=(-1)^{i+j}\binom{i+j}{i}.
\]

This matrix is positive semidefinite because

\[
B_{ij}=\int_0^\infty e^{-u}
\frac{(-u)^i}{i!}\frac{(-u)^j}{j!}\,du.
\]

For \(0<x,y<1\), its iterated sums are

\[
\sum_j B_{ij}y^j
=\frac{(-1)^i}{(1+y)^{i+1}},
\qquad
\sum_i x^i\sum_j B_{ij}y^j
=\frac1{1+x+y}.
\]

The inner sum is absolutely convergent for every fixed \(i\). The outer sum of the already evaluated inner sums is absolutely convergent because \(x/(1+y)<1\). The reverse order has the same properties. The ungrouped absolute double sum, in contrast, only converges when \(x+y<1\).

The real kernel is positive on the full positive interval by

\[
\frac1{1+x+y}
=\int_0^\infty e^{-u}e^{-ux}e^{-uy}\,du.
\]

With \(x=e^{-z}\), \(y=e^{-w}\), however, its continuation has a pole at \(z=w=\log2+i\pi\). Therefore the full product \(\{\operatorname{Re}z>0\}^2\) is already too ambitious.

## Obstruction on every far-right product

The following strengthening was proposed in the main research thread and worked out here. Index the coefficient matrix by pairs \((n,k)\), where \(n\geq1\), \(k\geq0\), and set

\[
E_{n,k}=n+\frac{k}{n},\qquad c_n=e^{-n^3},
\]

\[
A_{(n,k),(m,l)}
=\delta_{nm}\,c_n(-1)^{k+l}\binom{k+l}{k}.
\]

The coefficient matrix is a direct sum of positive blocks and hence is positive semidefinite on every finite subspace. The energy sequence is locally finite: if \(E_{n,k}\leq L\), then \(n\leq L\) and \(k\leq n(L-n)\), leaving only finitely many pairs. Degenerate energies can be aggregated by finite congruence if desired. All energies are rational, but no single positive-spacing lattice contains them.

For real \(z,w>0\), the iterated kernel is

\[
F(z,w)=\sum_{n=1}^\infty
\frac{c_ne^{-n(z+w)}}{1+e^{-z/n}+e^{-w/n}}.
\]

To verify the exact scalar convergence hypotheses, the row indexed by \((n,k)\) has sum

\[
h_{n,k}(w)
=c_ne^{-nw}\frac{(-1)^k}{(1+e^{-w/n})^{k+1}}.
\]

Its inner defining series is absolutely convergent because \(e^{-w/n}<1\). The absolute sum of its contribution to the outer series over the entire \(n\)-block is

\[
\sum_{k\geq0}e^{-E_{n,k}z}|h_{n,k}(w)|
=\frac{c_ne^{-n(z+w)}}{1+e^{-w/n}-e^{-z/n}}.
\]

Since \(1-e^{-z/n}>0\), the denominator is greater than \(e^{-w/n}\geq e^{-w}\). Therefore the sum over \(n\) is bounded by

\[
e^w\sum_{n\geq1}e^{-n^3-n(z+w)}<\infty.
\]

The reverse iterated convergence follows by interchanging \(z,w\). This verifies absolute convergence at each stated stage throughout the full positive real quadrant, including the precise grouping distinction that matters in the CFT problem.

Each summand is a positive real kernel. Explicitly,

\[
\frac{c_ne^{-n(z+w)}}{1+e^{-z/n}+e^{-w/n}}
=\int_0^\infty e^{-u}
\bigl(\sqrt{c_n}e^{-nz}e^{-u e^{-z/n}}\bigr)
\bigl(\sqrt{c_n}e^{-nw}e^{-u e^{-w/n}}\bigr)\,du.
\]

The convergent sum is therefore positive semidefinite. It is also jointly real analytic on the positive quadrant. More strongly, the displayed series has a meromorphic continuation to \(\mathbb C^2\): on every compact set, the denominators tend uniformly to \(3\) as \(n\to\infty\), and \(e^{-n^3}\) dominates the possible compact-set growth of \(e^{-n(z+w)}\). Its tail thus converges normally there.

Now let

\[
p_n=n(\log2+i\pi).
\]

At \((z,w)=(p_n,p_n)\), the denominator of block \(n\) vanishes. Its numerator is nonzero and the derivative of its denominator with respect to \(z\) is \(-e^{-p_n/n}/n=1/(2n)\), so this is a genuine local pole. No other block is singular at this point. In fact

\[
1+2e^{-p_n/m}=0
\]

would imply, by taking absolute values, \(2\cdot2^{-n/m}=1\), hence \(m=n\). The remaining finite terms and normally convergent tail cannot cancel the pole.

Since \(\operatorname{Re}p_n=n\log2\to\infty\), no product

\[
\{\operatorname{Re}z>a\}\times\{\operatorname{Re}w>a\}
\]

admits a holomorphic extension of this kernel for any finite \(a\). Uniqueness on the positive real quadrant forces any proposed holomorphic extension to agree with the meromorphic expression where both are defined, so the poles cannot be bypassed by choosing another extension.

## Consequence

The separate Dirichlet expansions, local finiteness, Hermiticity, joint real analyticity, positive semidefinite coefficient matrix, and even actual positivity of the real kernel do not force a common product half-plane of holomorphy. Baire bounds and uniform almost periodicity on the real-anchor cross therefore cannot establish such a conclusion without an additional hypothesis.

This obstruction does not settle the desired generalized-series positivity lemma: the example is positive. It instead eliminates a stronger intermediate goal. A viable general proof should work on a suitable non-product complex domain or directly produce positive real kernel germs. The arithmetic-lattice result in [the Dirichlet route](dirichlet-seed.md) remains intact, because this example has unbounded rational denominators and no common lattice spacing.
