# A critical pair-energy bound for a hypothetical counterexample

Suppose A is a B₃ set of positive integers and A(t) ≥ δ t^(1/3) for all sufficiently large t, for some δ>0. Let P be any limiting law obtained by sampling the normalized counting measures at dyadic scales over consecutive intervals of indices of lengths tending to infinity, as in the [stationary-law theorem](stationary.md).

**Theorem.** For P-almost every sample ν and every compact interval K in the positive half-line,

$$\iint_{K^2}|u-v|^{-2/3}\,d\nu(u)d\nu(v)<\infty.$$

The expectation is finite as well, for each fixed K. In combination with the singularity theorem, typical limits are singular measures of locally finite critical energy. In particular they give zero mass to every Borel set of Hausdorff dimension strictly below 2/3. The exponent here is attained in the energy estimate, not merely approached from below.

## A finite column bound

Use integer n≥0, and write R=2ⁿ. For k≥0 define p(n,k) to be the number of pairs b,c in A with R<b<2R, b<c and c−b<2⁽ⁿ⁻ᵏ⁾. The larger element need not lie in the shell. At H=2ᵐ, m≥0, the pairs in p(m+k,k) for different k have disjoint ranges for b. To each pair attach every a in A with a≤H. The integers a+c−b lie between 1 and 2H. They are distinct: a collision gives equality of the multisets {a,c,b′} and {a′,c′,b}; the unique small terms a,a′ match, and then c>b forces equality of the pairs. Thus

$$ A(2^m)\sum_{k\ge0}p(m+k,k)\le 2\cdot 2^m. $$

For all m sufficiently large the column sum after multiplication by 2^(-2m/3) is at most 2/δ. The normalization matches the square of the point mass at scale n times the energy weight 2^(2k/3).

## Passing the endpoint estimate to the limit

Let J=(1,2) and let Cₖ(ν) be the product mass with u in J and 0<v−u<2⁻ᵏ. For the finite-scale measure νₙ it equals 2^(-2n/3)p(n,k). For any fixed cutoff M, sum 2^(2k/3) Cₖ(νₙ) over 0≤k≤M and over n in an interval of L consecutive nonnegative indices. Group terms by m=n−k. The sufficiently large columns each contribute at most 2/δ, and there are at most L+M columns. For fixed M the remaining initial columns contribute a bounded amount independent of the location and length of the interval (only finitely many terms are involved). Divide by L and take a limiting law P. Each Cₖ is lower semicontinuous by vague product convergence on open sets, so the closed upper bound on these averages gives

$$\mathbb E_P\sum_{k\ge0}2^{2k/3}C_k(\nu)\le 2/\delta.$$

Here the finite cutoff is removed by monotone convergence. The sum of weights for which 0<h<2⁻ᵏ is comparable to h^(-2/3) for 0<h<1, including dyadic h, by the geometric sum formula.

To include the diagonal, every subsequential limit at scales R tending to infinity is atomless. Indeed an interval of length rR containing m points gives m³/6 distinct-sum lower bound and all sums fit in an interval of length 3rR, hence m³≤6(3rR+1). After normalization this gives every limiting measure an interval mass bound (18r)^(1/3), by testing on open intervals. Every limiting law is supported on the intersection of the closures of all orbit tails, since fixed initial indices have vanishing frequency.

Thus the estimate controls the near-diagonal integral with the smaller coordinate in J. By stationarity under dyadic scaling the corresponding integral with the smaller coordinate in any shell 2ʲJ and gap less than 2ʲ has the same finite expectation: the scaling factors for the two measure coordinates and for the critical kernel cancel. Negative as well as positive shifts preserve the law since the scaling map on Radon measures is invertible. A fixed compact K meets finitely many such shells and their null endpoints. Larger gaps on K have a bounded kernel, and the local masses are uniformly bounded by triple-sum counting. Symmetry gives the claimed integral over K². A countable compact exhaustion gives the simultaneous assertion.

For the dimension consequence one can avoid a capacity theorem. Finite energy implies that the potential of the restricted measure is finite almost everywhere relative to that measure. On the subset where the potential is bounded by L, balls centered there have mass at most L times their radius to the power 2/3. The covering definition of Hausdorff measure then makes every Hausdorff-(2/3)-null set null for this restricted measure. Take a countable union over L and a compact exhaustion.

## Scope and checks

This is a necessary condition for a counterexample to [Erdős problem 41](https://www.erdosproblems.com/41). For example, the singular shell model described in the [earlier note](stationary.md#scope) with a middle-thirds Cantor probability in each shell has dimension log(2)/log(3)<2/3 and is excluded as a typical limit. Singular shell models of dimension strictly between 2/3 and 1 can have finite 2/3-energy, so singularity and this energy bound together do not settle the problem. Such models have not been realized as B₃ limits here. Helm's [earlier distribution theorem](https://www.sciencedirect.com/science/article/pii/S0022314X96900694) excludes constant positive normalized asymptotics. No priority claim is made for the critical energy statement.

The companion script checks the tagged integers, shell indices, and their shared column bound exactly on finite B₃ sets. The limiting argument is proved above and is not proof-assistant formalized.
