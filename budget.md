# A frequency budget for negative phases without regular variation

Fix a dyadic stationary scaling law of a B₃ set as in [the stationary note](stationary.md). The following estimates hold for almost every sample ν, simultaneously for the tags in the argument. Fix a cutoff probability σ boundedly dominated by ν in a compact subinterval of (1,2). Put F(R)=∫₀ᴿ |σ̂(ξ)|² dξ. Assume just

$$ F(R)=R^{\alpha+o(1)},\qquad 0\le\alpha<1.$$

For a given β>α write w(t)=(1+|t|)^(-β) and Δ(t)=w(t/2)−w(t). For k≥2 call a probability τ on [1,2] admissible at k if its pushforward by x↦2⁻ᵏx is dominated by a finite multiple of ν. Constants of domination need not be uniform. If for such a tag and numbers b,D>0 we have the signed minorant

$$\operatorname{Re}\widehat\tau(t)\ge b w(t)-D\Delta(t)\quad(t\in\mathbb R),$$

assign the scale the gain b/D. Let gₖ be the supremum of these gains, or zero if none exists. This formulation also permits combining several tags by positive mixtures before testing the minorant. It needs no upper bound on the positive part of the transform.

**Budget theorem.** Without any regular variation of F,

$$\limsup_{N\to\infty}\frac1N\sum_{k=2}^N\log_2(1+g_k)\le\alpha.$$

Thus the upper natural density of scales with gain at least g>0 is at most α/log₂(1+g). For F(R)=R^(1−d+o(1)) the right hand side of the budget is 1−d, regardless of oscillations of F(2R)/F(R). The result permits zero gains and does not give a universal positive lower bound on them.

## From the discrete count to a symmetric zero-density bound

In the [stationary summation argument](stationary.md#summing-over-scales-under-a-stationary-law) replace 0<z−y−x<h by |z−y−x|<h, retaining x<y<z and y in (1,2). The integer c−b−a is injective on a<b<c for every sign. Thus the number lying in (−R,R) is at most 2R+1. Disjoint middle-coordinate shells give the same convergent stationary series as before, now with constant at most 3 for R≥1. In particular the shell mass in this symmetric strip is o(h) along h=2⁻ᵐ and hence at arbitrary h↓0 by monotonicity.

For each fixed k and admissible τ, draw x from its shrunk copy and y,z independently from σ. Write π for the law of z−y−x. For all sufficiently small h, |z−y−x|<h implies x<y<z (use x≥2⁻ᵏ and x≤2¹⁻ᵏ). Domination therefore gives π((−h,h))=o(h). This is a pathwise assertion for all these choices once the sample satisfies the shell summability statement.

## The gain at a single scale

Put Wₖ=∫ w(2⁻ᵏξ)|σ̂(ξ)|² dξ over the full real line. These are positive and finite, and

$$\log_2 W_k=\alpha k+o(k).$$

Indeed Wₖ dominates a constant times F(2ᵏ). Given any e>0 with α+e<β, use F(R)≤Cₑ R^(α+e) for R≥1 and split the tail beyond 2ᵏ into dyadic intervals. The geometric sum yields Wₖ≤C′ₑ 2^((α+e)k). No individual spectral ratio is estimated.

To use only a *lower* bound on the signed transform, smooth π with the triangular probability kernel h⁻¹(1−|x|/h)₊ at zero. The result tends to zero by the symmetric strip bound. Its Fourier representation is the integral of |σ̂(ξ)|² Re τ̂(2⁻ᵏξ) times sinc²(πhξ), where sinc(u)=sin(u)/u. This multiplier is integrable for each h, nonnegative, bounded by one and tends pointwise to one. Substitute the signed minorant. Both weighted terms on the lower side are integrable, so dominated convergence gives

$$0\ge bW_k-D(W_{k+1}-W_k).$$

Hence 1+gₖ≤Wₖ₊₁/Wₖ, including when the supremum is not attained. Summing logarithms telescopes and proves the theorem. The smoothing step avoids assuming absolute integrability of the unsmoothed mixed Fourier product.

## Explicit frequency bound

Suppose on a set of scales of upper natural density p one can choose tags with the one-sided bound Re τ̂(t)≥−C w(t), C≥1. Put a=1/16 and

$$c_\beta=((1+a)/(1+a/2))^\beta-1=(34/33)^\beta-1.$$

For |t|≤a, support in [1,2] gives Re τ̂(t)≥1/2. For |t|≥a one has Δ(t)≥cᵦw(t). Consequently b=1/2 and D=(C+1/2)/cᵦ work, and

$$ p\log_2\left(1+\frac{(34/33)^\beta-1}{2C+1}\right)\le\alpha. $$

For example, if such tags with β=1/4 and C=2 exist on at least half the scales in upper density, then d=1−α is bounded strictly below one by the displayed formula. This is a conditional exclusion in the open interval d<1 under just a logarithmic spectral growth law. It does not require even occasional near constancy of the spectral mass. The numbers are illustrative, not properties established for every counterexample.

The unconditional part of the argument is the discrete signed strip bound and its per-scale inequality whenever the corresponding W values are finite. To rule out an arbitrary counterexample the missing ingredient is a lower bound for the gain budget exceeding 1−d. Neither mere polynomial spectral growth nor the B₃ counts used here supply that inequality. [Problem 41](https://www.erdosproblems.com/41) remains open. The formulation refines the [endpoint argument](coupling.md); priority has not been established. The script checks signed finite multiplicities and the explicit constant and frequency example. The analytic arguments are not proof-assistant formalized.
