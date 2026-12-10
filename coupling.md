# Recurring small shifts and the full Fourier-dimension endpoint

Let P be any limiting law of dyadic scaling measures of a B₃ set sampled on long consecutive intervals, as in the [stationary-law note](stationary.md). Fix a nonnegative continuous cutoff f supported on a compact subinterval of (1,2). For a sample ν with positive cutoff mass, write σ=fν/ν(f).

**Theorem.** The following event has P-probability zero: σ exists and for every s<1 with s>0 there is a finite constant Cₛ such that

$$|\widehat\sigma(\xi)|\le C_s(1+|\xi|)^{-s/2}.$$

This excludes full Fourier dimension of this *particular localized measure* at typical scales. It makes no assertion about all measures carried by its support. There is no positive lower density hypothesis. The same proof applies to a fixed cutoff in any dyadic shell. The theorem couples independent draws from the same sample at widely separated spatial scales; stationarity is used to locate the smaller cutoff, not to identify the two profiles.

## Zero density at zero for the mixed form

For almost every ν write Bₘ for its product mass on 0<x<y<z, y in (1,2), 0<z−y−x<2⁻ᵐ. The [shell summability bound](stationary.md#summing-over-scales-under-a-stationary-law) gives 2ᵐ Bₘ→0. Thus if a probability tag ρ is boundedly dominated by ν and supported in a compact subinterval of (0,1), the law of z−y−x for x drawn from ρ and y,z independently from σ has right density zero at zero whenever it has a continuous density. Indeed for positive residual one automatically has z>y>x, so its mass in (0,2⁻ᵐ) is bounded by a fixed multiple of Bₘ. The multiple may depend on the sample and the tag.

## A frequency estimate at a density-one set of indices

Use the Fourier convention exp(−2πixξ). Suppose the cutoff probability σ satisfies the stated decay. Fix β=1/4 and let

$$W_k=\int |\widehat\sigma(\xi)|^2(1+2^{-k}|\xi|)^{-\beta}\,d\xi.$$

These integrals are finite and positive, increase with k, and log Wₖ=o(k). Indeed for every 0<e<β the squared transform is bounded by a constant times (1+|ξ|)^(-1+e). Splitting at 2ᵏ gives Wₖ=Oₑ(2^(ek)); the integral near zero gives a constant lower bound. By telescoping log Wₖ, the indices k with Wₖ₊₁/Wₖ>1+η have natural density zero for each fixed η>0.

Choose a fixed a>0 so small that every probability τ supported in [1,2] satisfies Re τ̂(t)≥1/2 for |t|≤a (a=1/16 works). On |ξ|>a2ᵏ, the ratio of the integrand weights at k+1 and k is at least ((1+a)/(1+a/2))^β>1. Hence, writing c for this last number minus one, the weighted mass of this tail is at most (Wₖ₊₁−Wₖ)/c.

Now fix C≥1. For every probability τ on [1,2] with |τ̂(t)|≤C(1+|t|)^(-β), we obtain

$$\int |\widehat\sigma(\xi)|^2\operatorname{Re}\widehat\tau(2^{-k}\xi)\,d\xi
\ge W_k/2-(C+1/2)(W_{k+1}-W_k)/c.$$

The low-frequency real part is at least 1/2, the weight is at most one, and the negative tail costs at most C times its weighted mass. Thus on a set of k of natural density one the integral is positive **uniformly over this class of tags**. The assertion is positivity on a density-one set, not convergence at all indices.

## Returning to a Fourier-decaying tag

Suppose the event in the theorem has positive probability. Restrict it to a measurable subset E of positive probability on which the β bound for the normalized cutoff has a common finite constant C. This is possible by taking a countable union over integer constants; measurability of all the decay tests follows by using rational frequencies, rational exponents and integer bounds.

Set Tν(D)=2^(-1/3)ν(2D). The law is invariant under the invertible map T. By the pointwise ergodic theorem for T⁻¹, almost every ν in E returns to E under T⁻ᵏ at a set of k of positive natural density. Ergodicity is unnecessary: the limit is the conditional expectation of the indicator given the invariant sigma algebra, which is positive almost everywhere on E.

Choose such a sample satisfying the mixed-form summability bound. At a return, let τ be the normalized cutoff of T⁻ᵏν. Push it forward by x↦2⁻ᵏx to obtain ρ. This is a probability boundedly dominated by ν, supported in (2⁻ᵏ,2¹⁻ᵏ); the domination constant need only be finite for this fixed k. Choose k≥2 in the intersection of the positive-density return times and the density-one frequency indices. The Fourier transform of the law of z−y−x is |σ̂|² times the conjugate of τ̂(2⁻ᵏξ), integrable by CWₖ<∞. Fourier inversion therefore gives a continuous density whose value at zero is the strictly positive real integral above. The zero-density conclusion contradicts this. This proves the theorem.

## Scope

This argument controls the sign of a mixed Fourier integral using subexponential growth of Wₖ. For a Salem-type decay hypothesis only up to an exponent d<1, the same estimates permit exponential growth of order 2^((1−d+o(1))k) when β>1−d. They no longer force a density-one set of nearly unchanged Wₖ. The range below one, and profiles without power Fourier decay, remain possible under this argument. In particular [Erdős problem 41](https://www.erdosproblems.com/41) remains open. The [preceding Fourier note](fourier.md) excluded integer-base missing-digit sets, not all self-similar models.

The companion exact-arithmetic check tests the tail comparison and the resulting sign estimate on finite spectra. The stationarity, recurrence, and Fourier-inversion arguments are mathematical proofs without proof-assistant formalization. Priority for this application has not been established.
