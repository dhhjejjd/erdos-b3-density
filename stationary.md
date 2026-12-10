# Singularity at typical geometric scales

Let A be any B₃ set of positive integers (repetitions allowed in the three-term sums). Fix any real q>1. Write

$$\nu_n=q^{-n/3}\sum_{a\in A}\delta_{a/q^n}$$

as a locally finite measure on the open positive half-line. Choose n uniformly in a consecutive interval of nonnegative integers of length L. The starting index may depend arbitrarily on L. Consider the **law of the random measure**, with the vague topology on measures.

**Theorem.** As L tends to infinity, subsequential limits of these laws exist. Under every such limit law, the random measure is singular with respect to Lebesgue measure almost surely. This includes the zero measure. Neither the individual limiting measures nor the sequence of counting densities need be periodic.

**Consequence.** If K is a compact family of measures in the vague topology and every member has a nonzero absolutely continuous component, then the indices with νₙ in K have upper Banach density zero. More strongly, given any positive frequency threshold, there is an open neighborhood of K for which all sufficiently long index intervals have frequency less than that threshold. This formulation tests proximity to smooth profiles, even though every finite-scale counting measure is itself atomic.

## Compactness and the common counting bound

Writing m=A(X), distinct three-term sums give m³/6 ≤ binom(m+2,3) ≤ 3X for X≥1. For X<1 there are no points. Thus νₙ((0,t]) ≤ (18t)^(1/3). The orbit has compact metrizable closure in the vague topology, by local boundedness and diagonal extraction. Probability laws on this closure are weakly sequentially compact.

Let Tν(E)=q^(-1/3)ν(qE). This map is continuous and Tνₙ=νₙ₊₁. For any continuous test on the orbit closure, its mean over an interval changes by at most twice the supremum norm divided by L under an index shift. Thus every limiting law P is T-invariant.

For U defined by 0<x<y<z and 0<z−y−x<1, every measure ν in the orbit closure satisfies

$$\nu^{\otimes3}(U)\le1.$$

Indeed, positive values of c−b−a with a<b<c never repeat, by the B₃ property. At scale R=qⁿ each such triple has mass 1/R and there are at most R distinct positive integers below R. Vague convergence of product measures and approximation from below on the open set U extend the bound to the closure. See the [integer argument](README.md#a-global-bound-inherited-from-the-integers).

## Summing over scales under a stationary law

Fix any integer j and set J=(qʲ,qʲ⁺¹). Define Bₖ(ν) for k≥0 to be the product mass of

$$0<x<y<z,\qquad y\in J,\qquad 0<z-y-x<q^{-k}.$$

These functions are measurable by approximation on open sets. Exact rescaling gives

$$q^k B_k(T^k\nu)
=\nu^{\otimes3}\{(x,y,z)\in U:y\in q^k J\}.$$

The intervals on the right are disjoint. Summing, integrating, and using invariance for each k gives

$$\mathbb E_P\sum_{k\ge0} q^k B_k(\nu)\le1.$$

In particular the individual terms tend to zero almost surely, simultaneously for all integer j by countability.

For almost every nonzero sample measure, every interval (0,t) has positive mass. To see this, let r be the infimum of its support, using infinity for the zero measure. This measurable quantity transforms as r(Tν)=r(ν)/q. Invariance assigns equal probability to r in each of the intervals [qʲ,qʲ⁺¹). As they are disjoint, their common probability is zero.

Now take a sample satisfying both almost sure conclusions. If it has a nonzero absolutely continuous part, there are a shell J as above, a measurable S in J of positive length, and d>0 with ν ≥ d 1_S dy. Translation continuity in L¹ supplies η with 0<η<inf J and |S ∩ (S−t)| ≥ |S|/2 for |t|<η. The interval I=(0,η/2) has positive mass. For q⁻ᵏ<η/2 integrate x over I, y,z over S, and z−y between x and x+q⁻ᵏ. This gives

$$q^k B_k(\nu)\ge d^2\nu(I)|S|/2>0.$$

This contradicts convergence to zero. The argument uses stationarity only before fixing the sample. It requires no invariance of that sample.

For the neighborhood consequence, work in the compact orbit closure with any compatible metric. If K misses this closure the assertion is immediate. Otherwise take nested closed neighborhoods of its intersection with the closure, shrinking to that intersection. If the consequence failed, one could find arbitrarily long intervals giving a fixed positive frequency to progressively smaller neighborhoods. Extract a weak limit of their laws. By the closed-set bound it gives at least that frequency to every one of the nested closed neighborhoods and hence to K, contradicting the theorem. Relative open neighborhoods can be extended to ambient neighborhoods of K by adding the complement of the orbit closure.

## Scope

The result extends the [single invariant limit argument](README.md) by passing to invariant laws. Helm previously excluded positive constant asymptotic counting density ([1996 paper](https://www.sciencedirect.com/science/article/pii/S0022314X96900694)). Priority for the stationary formulation has not been established. A measure can be singular and still put mass comparable to t^(1/3) on (0,t] for every t, even without atoms. For example choose a singular continuous probability on a compact subinterval of (1,q). For every integer j put a dilated copy on the corresponding subinterval of (qʲ,qʲ⁺¹), with total mass q^(j/3). Summing the geometric series for the completed shells gives the asserted two-sided comparison. This example illustrates only the logical gap and is not claimed to arise from a B₃ set. [Problem 41](https://www.erdosproblems.com/41) remains unresolved.

The proof is mathematical and has no proof-assistant formalization. The companion finite check tests the shell partition and scaling identity at dyadic scales by exact integer counts. It does not check stationarity or almost sure convergence computationally.
