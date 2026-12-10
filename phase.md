# A signed Mellin obstruction for regularly varying spectral mass

Use the dyadic stationary laws of [the scaling-limit note](stationary.md). Fix a nonnegative continuous cutoff f supported on a compact subinterval of (1,2). Whenever ν(f)>0, write σ=fν/ν(f), with Fourier convention exp(−2πixξ), and put

$$F(R)=\int_0^R |\widehat\sigma(\xi)|^2\,d\xi.$$

**Theorem.** With probability one, the following two properties do not hold together for this normalized cutoff:

1. F is regularly varying at infinity with some index α in (0,1), meaning F(Rt)/F(R)→t^α for every t>0.
2. For some β>α and finite C, the transform satisfies |σ̂(ξ)|≤C(1+|ξ|)^(-β).

In particular, for each 2/3<d<1 this excludes a typical cutoff having regular variation of index 1−d and power decay for every β<d/2. The index of regular variation and Fourier dimension are separate hypotheses. No positive lower counting density is required.

## The phase estimate

Let σ be any compactly supported probability whose F satisfies property 1. Fix β>α and C. Uniformly over probabilities τ on [1,2] with |τ̂(t)|≤C(1+|t|)^(-β), one has

$$
\frac{1}{F(R)}\int_0^\infty |\widehat\sigma(\xi)|^2
\operatorname{Re}\widehat\tau(\xi/R)\,d\xi
=
\frac{\Gamma(1+\alpha)\cos(\pi\alpha/2)}{(2\pi)^\alpha}
\int_1^2 x^{-\alpha}\,d\tau(x)+o(1).
$$

The main term is bounded below by a strictly positive constant independent of τ. In particular the large-frequency negative lobes are included with their signs.

To prove the formula, normalize the positive frequency measure at scale R by F(R), obtaining a measure with cumulative function F(Rt)/F(R). On compact intervals it converges weakly to αt^(α−1) dt, with no boundary atoms. The tests Re τ̂(t) are bounded by one and uniformly Lipschitz (constant 4π), so convergence of their integrals on each fixed compact interval is uniform by a finite uniform-norm net.

For the tail choose e>0 with α+e<β. For all sufficiently large u, F(2u)/F(u)≤2^(α+e). On the dyadic interval [2ʲ,2ʲ⁺¹], j≥0, the normalized mass is at most 2^((j+1)(α+e)). The absolute tail from j≥J is therefore O(2^(-J(β−α−e))), uniformly in large R and in τ. The limiting measure has the same tail control against the tests. This proves convergence to the integral of Re τ̂(t) against αt^(α−1) dt.

For its value, first insert exp(−ht), h>0. Fubini and the gamma integral give αΓ(α) times the τ-average of Re(h+2πix)^(-α). Let h decrease to zero. On the t side the decay bound supplies an integrable majorant; on the x side x≥1. The displayed formula follows. Positivity uses the phase factor cos(πα/2)>0.

## Applying the estimate to the small tag

If the joint event had positive stationary probability, it would have a positive-probability subset E with a fixed rational β, a fixed finite C, and α<β for each sample in E. We may lower the decay exponent slightly to choose a rational one. The event is measurable: regular variation can be checked at positive rational t by monotonicity, with α determined by the ratio limit at t=2, and the decay test uses only rational frequencies.

On almost every sample in E, backward dyadic scaling returns to E infinitely often by measure-preserving recurrence. For such a sample keep its σ fixed. At a return k use as τ the normalized cutoff of the backward-scaled sample; its exponent and constant obey the common bounds. Under x↦2⁻ᵏx it becomes a tag dominated by a finite multiple of ν supported strictly between 0 and 1 for k≥2. The [mixed-form zero-density argument](coupling.md#zero-density-at-zero-for-the-mixed-form) applies with y,z drawn independently from σ. The mixed Fourier product is absolutely integrable by the dyadic tail estimate for each sufficiently large return. Fourier inversion gives a continuous density at zero for z−y−x, equal to twice the real integral in the display before normalization, with R=2ᵏ. The shell summability bound forces that density to vanish. The uniform positive main term forbids this at every sufficiently large return, a contradiction. The estimate is applied to a single fixed σ, so no uniform rate of regular variation across samples is needed.

## Scope

An upper bound on F(R), or even a limit of log F(R)/log R, does not imply convergence of all its dilation ratios. For instance R^α(1+ε sin(log R)) is increasing for small enough positive ε and has exponent α but fails regular variation. This elementary example illustrates a distinction between hypotheses; it is not asserted to be a realizable spectral mass. No derivation of regular variation for B₃ limits or for arbitrary Salem measures is known from the arguments here. The result therefore does not solve [problem 41](https://www.erdosproblems.com/41).

The [earlier endpoint note](coupling.md) treated index zero via slow growth on many scales. This note uses the actual signed phase for positive indices. The Mellin transform and regular variation arguments are classical; priority for the application to stationary B₃ limits has not been established. The companion numerical check compares the phase formula for a uniform tag with an independently evaluated absolutely convergent Fourier integral. It is a check of constants, not a proof or a formalization of the limiting arguments.
