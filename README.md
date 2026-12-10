# Scaling limits of infinite B₃ sets

A research note on [Erdős problem 41](https://www.erdosproblems.com/41). The question asks whether every infinite B₃ set has lower counting density zero at exponent 1/3. Here B₃ means that equality of two sums of three elements implies equality of the multisets, with repetitions allowed. [Helm (1996)](https://www.sciencedirect.com/science/article/pii/S0022314X96900694) ruled out a positive constant asymptotic coefficient. We give a scaling-limit obstruction that allows periodic dependence on the logarithm of scale. Priority for this formulation has not been established.

## Statement

For a B₃ set A of positive integers put

$$\mu_R=R^{-1/3}\sum_{a\in A}\delta_{a/R}.$$

Suppose along some sequence of real scales tending to infinity these measures converge vaguely on the positive half-line to a Radon measure μ. If for some q>1 the limit satisfies

$$\mu(qE)=q^{1/3}\mu(E)$$

for every Borel set E, then μ is singular with respect to Lebesgue measure. In particular this holds whenever the full sequence of measures at scales qⁿ converges, by shifting n by one.

## A global bound inherited from the integers

Let U be the open set of triples (x,y,z) satisfying 0<x<y<z and 0<z−y−x<1. Then

$$\mu^{\otimes3}(U)\le 1.$$

Indeed the positive integers c−b−a arising from a<b<c are pairwise distinct. A collision gives equality of the triples as multisets after moving negative terms across. Since c>a,b, the only possible match for c is c′, and the remaining ordered pair is determined. Thus the number of such triples with 0<c−b−a<R is at most R. Each triple has product mass 1/R. Products converge vaguely on the product of the positive half-lines (approximate compactly supported continuous tests by sums of products on compact boxes). Testing from below on U by compactly supported continuous functions proves the bound, including for unbounded U.

## Proof of singularity

Suppose μ has a nonzero absolutely continuous component. There are 0<u<v<qu, a measurable set S in (u,v) of positive Lebesgue measure, and d>0 such that μ dominates d times Lebesgue measure restricted to S. This follows by partitioning the half-line into countably many short multiplicative intervals and taking a positive level set of the density. Translation continuity in L¹ gives η in (0,u) such that

$$|S\cap(S-t)|\ge |S|/2\quad (|t|<\eta).$$

Shrink a copy of (u,v) by an integer power of q to obtain an interval I inside (0,η/2) with μ(I)>0. For 0<ε<η/2 consider x in I and y,z in S with x<z−y<x+ε. Their product mass is at least

$$d^2\int_I\int_x^{x+\varepsilon}|S\cap(S-t)|\,dt\,d\mu(x)
\ \ge\ D\varepsilon,\qquad D=d^2\mu(I)|S|/2>0.$$

Take ε=q⁻ᵏ and dilate all three coordinates by qᵏ. The product mass is multiplied by qᵏ. Hence for every sufficiently large k the resulting triples contribute at least D inside U. The middle coordinates lie in disjoint intervals (qᵏu,qᵏv). Summing any number of these contributions contradicts the global bound. This proves the assertion.

## Consequence for counting functions

If A(t) = t^(1/3) p(log_q t) + o(t^(1/3)) with positive, continuously differentiable, period-one p, then at scales qⁿ the limiting cumulative function is F(x)=x^(1/3)p(log_q x). Indeed the normalized count up to x converges to F(x) for each fixed x>0. Thus μ=dF is nonzero and absolutely continuous on the positive half-line, and F(qx)=q^(1/3)F(x). The theorem excludes every such asymptotic. More generally it suffices for dF to have any nonzero absolutely continuous component.

Positive lower density alone gives neither dilation invariance of a subsequential limit nor an absolutely continuous component. The general conjecture remains open. The argument is an ordinary mathematical proof. The companion script exhaustively checks the finite injectivity step for subsets of a small interval and checks an example of the overlap calculation. The limiting and measure-theoretic steps have no proof-assistant formalization here.

[Singularity at typical geometric scales](stationary.md) extends the result to laws obtained by sampling arbitrary long intervals of scales.

[Critical pair energy](energy.md) gives a local 2/3-energy bound for typical limits under positive lower counting density.

[Fourier restrictions and normality](fourier.md) exclude every fixed affine missing-digit set from carrying mass in any scaling limit.

[Recurring small shifts](coupling.md) exclude a fixed localized measure of full Fourier dimension with positive frequency in a stationary scaling law.

[A signed Mellin obstruction](phase.md) treats positive spectral growth indices under regular variation and recurrent power-decaying tags.

[A signed phase budget](budget.md) bounds tag frequencies under logarithmic spectral growth alone.

[A local model with no admissible power-decaying tag](no-tags.md) separates the spectral growth and triple-density conditions from the single-shell phase hypothesis.

[Persistent modular biases in integer blocks](modular-blocks.md) gives an infinite construction and a modular obstruction at positive critical density.

[Local additive energy in Bohr neighborhoods](bohr-energy.md) forces many short differences to recur in disjoint four-term configurations under positive critical lower density.

[Tagged four-term incidences](tagged-incidence.md) couples small-element tags to recurrent signed triples via a product test set.

[Comparable-window constants and shared negative pairs](window.md) gives a one-block overlap theorem and finite examples at the critical nominal ratio.

[Fixed old elements in distant windows](fixed-tags.md) separates subsequential persistence of common outputs from the uniform lower-density question.

[Common tags throughout a continuous scale range](contiguous.md) gives polynomially many shared old differences in every geometric window from H to H².

[Density-preserving thinning with fixed-shift gaps](gap-thinning.md) separates element density from permanent bounded-gap return of individual triple differences.

[Joint constraints for moving differences](moving-differences.md) gives exact turnover and Schur counts, translate-packing bounds, and simultaneous Bohr filters.

[Joint capacity for all moving pools](joint-capacity.md) treats fractional row participation, persistent Schur triples and a worst-case obstruction for the Bohr parameter.

[Near-saturation of original-pool support](support-saturation.md) constructs common outputs via four-root orbits and gives a spectral upper bound for the weighted joint kernel.

[Popular differences at a common threshold](popular-threshold.md) compares the two capacities and treats genuinely dense windows at fixed depth.
