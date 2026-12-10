# A local model with no one-sided power-decaying submeasure

For every 2/3<d<1 there is a compactly supported singular probability μ inside (1,2) with

$$\widehat\mu\in L^3(\mathbb R),\qquad
F(R)=\int_0^R|\widehat\mu(\xi)|^2d\xi=R^{1-d+o(1)},$$

such that **no probability τ boundedly dominated by μ** satisfies

$$\operatorname{Re}\widehat\tau(t)\ge-C(1+|t|)^{-\beta}\quad(t\in\mathbb R)$$

for any β>0 and finite C. In particular both the ordinary and the signed triple convolutions of μ have bounded continuous densities, and μ has finite 2/3-energy. This is a countermodel to an inference from local analytic information. It is not a B₃ set or an assertion of realizability as a B₃ scaling limit.

## Base measure and sparse modifications

Use [Shmerkin, Theorem A](https://arxiv.org/abs/1510.07596) to obtain a compact base probability μ₀ supported on a set coverable by O(r⁻ᵈ) intervals of length r and satisfying |μ̂₀(ξ)|≤Cₛ(1+|ξ|)⁻ˢᐟ² for each s<d, s>0. To pass from circle frequencies to the real line, multiply the circle measure by a smooth nonnegative cutoff in a proper coordinate arc of positive mass and normalize. On that arc the multipliers for the fractional frequency ξ−floor(ξ), times the cutoff, have uniformly rapidly decreasing Fourier coefficients. Convolution with those coefficients transfers the integer-frequency bound to the real line. An affine change places the support compactly inside (1,2). The covering bound follows from the regular base support.

Take aⱼ=1/(2+floor(sqrt(j))) for j≥1, so ∑aⱼ² diverges but ∑aⱼ³ converges. Choose integers Nⱼ≥2ʲ recursively, as large as necessary. Put cⱼ(x)=cos(2πNⱼx) and

$$d\mu_j=(1-a_j c_j)\,d\mu_{j-1},\quad
V_j=\sum_{i\le j}a_i^2,\quad
T_j=\sum_{i\le j}a_i(c_i+a_i/2).$$

Use εⱼ=2⁻ʲ⁻⁴ as additive error allowance in each of the following tests. The choice of Nⱼ can satisfy all tests simultaneously; only finitely many are imposed per stage.

* Keep the integrals of 1 and of each Tᵢ², i<j, within εⱼ of their values at the preceding stage. Each test times μⱼ₋₁ is a finite trigonometric polynomial times μ₀, so its Fourier transform tends to zero.
* Require ∫Tⱼ² dμⱼ ≤ ∫Tⱼ₋₁² dμⱼ₋₁ + aⱼ² μⱼ₋₁(ℝ) + εⱼ. Indeed in the limit of arbitrarily large Nⱼ the new phase averages uniformly before tilting. For c=cos θ its tilted average of c+aⱼ/2 with weight 1−aⱼc is zero, and its tilted second moment is 1/2−aⱼ²/4. Expanding the square reduces this assertion to finitely many vanishing Fourier coefficients.
* Write f=μ̂ⱼ₋₁. The new transform is f minus (aⱼ/2) times its two translates by ±Nⱼ. Require its cubed L³ norm to be at most (1+2(aⱼ/2)³) times the old cubed norm plus εⱼ. The base transform belongs to L³ since d>2/3. Translates in L³ separate in the norm calculation as Nⱼ→∞, by approximating f by a compactly supported function.
* For uₗ=1−d+d/(l+1), 1≤l≤j, require the change of transform to have norm at most εⱼ in L²((1+|ξ|)⁻ᵘˡ dξ). At each finite stage |f(ξ)|² ≤ C(1+|ξ|)⁻ˢ for each fixed s<d. Choose 1−uₗ<s<d. The weighted squared norm of a far translate tends to zero: it is bounded by the convolution of the two power envelopes evaluated at ±Nⱼ. They belong to conjugate finite Lᵖ spaces for a suitable pair of exponents because s+uₗ>1. Approximation by compactly supported functions and Hölder give vanishing at infinity.

## The limiting estimates

The masses stay between 1−∑εⱼ and 1+∑εⱼ and the supports stay in the original compact set. Take any weakly convergent subsequence, and normalize its nonzero limit to a probability μ. The L³ norms stay bounded by the summable cubic and error budgets. Each weighted L² norm stays bounded after its test enters the induction. Pointwise convergence of transforms and Fatou transfer all these estimates to μ.

The weighted estimates imply F(R)=Oₗ(Rᵘˡ), and hence the upper logarithmic exponent is at most 1−d. For the lower bound partition the support into O(Rᵈ) grid cells of length at most 1/(2R) (use the covering bound). The sum of the squares of their masses is at least a constant times R⁻ᵈ. Integrating |μ̂|² against the triangular weight (1−|ξ|/R)₊ gives the pair integral with kernel R sinc²(πR(x−y)), where sinc(t)=sin(t)/t. On same-cell pairs the kernel is bounded below by a constant times R. This gives F(R) ≳ R^(1−d). The energy assertion follows from the one-dimensional Fourier formula for Riesz energies, using some uₗ<1/3 at infinity. The triple-density statements follow by Fourier inversion from L³, and singularity follows from the support cover. Triple-density boundedness also gives μ(I)≲|I|^(1/3), by taking three draws in I.

## Why extracting a better tag fails

The moment tests give ∫Tⱼ² dμ ≤ C(1+Vⱼ), with the same C for all j. Indeed the new-stage bound telescopes and subsequent stages change each fixed moment by a summable error. Thus Tⱼ/Vⱼ→0 in L²(μ). For any probability τ≤Mμ, Cauchy–Schwarz transfers convergence of its mean, giving

$$\frac1{V_j}\sum_{i\le j}a_i\operatorname{Re}\widehat\tau(N_i)\longrightarrow-1/2.$$

But a one-sided power lower bound would bound the numerator from below by −C∑aᵢ(1+Nᵢ)⁻ᵝ, a finite constant. This is incompatible with Vⱼ→∞. No uniform bound on M across different tags is needed. The property transfers under positive dilation (there is no translation in shrinking and re-expanding a dyadic tag).

## Scope for the frequency bound

For a model on the positive half-line, put copies of μ on the disjoint dilated supports 2ʲ supp μ with masses 2^(j/3), j running over all integers. The resulting locally finite measure is exactly dyadically homogeneous and its mass on (0,t] is comparable to t^(1/3), by the geometric series of complete shells. At every dyadic tag scale the rescaled shell is exactly μ up to a mass factor. Thus the frequency of tags satisfying the one-sided power bound is zero in this model. The local convolution bounds above are for the individual building block. The mixed global strip counts across distinct shells required of an actual B₃ set have not been proved for the model.

This establishes a limitation of the [signed frequency estimate](budget.md), not a disproof of [Erdős problem 41](https://www.erdosproblems.com/41). The construction uses classical lacunary Riesz-product and Salem-measure ideas. Priority for this combination of local properties has not been established. The companion exact calculation checks the tilted moments and sparse-frequency moment identities in a finite circle model; the limit construction is a mathematical proof without proof-assistant formalization.
