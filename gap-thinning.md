# A density-preserving thinning with arbitrarily long gaps for every fixed shift

**Theorem.** Every infinite set A of positive integers contains a subset B satisfying

$$ B(x)/A(x)\longrightarrow 1/6 $$

with the following property. For each positive integer d and integer M≥2 there are arbitrarily large integers H such that, with T=B∩(H,Hᴹ],

$$ d\notin 3T-3T. $$

Here 3T denotes all three-element sums, with repetitions allowed. The assertion excludes representations anywhere inside the whole band, including ones that mix different scales in it. Hereditary assumptions such as B₃ are preserved. Thus if A is a counterexample to [problem 41](https://www.erdosproblems.com/41), B is another counterexample and has the stated gaps for every fixed shift. The theorem does not assert that a counterexample exists.

## A single Bohr condition

Write A={a₁<a₂<…}. Given 0<λ<1/6 and d≥1 there is a set

$$C=\{n:\{n\theta+\phi\}\in[0,\lambda)\}$$

such that ||dθ||>3λ and the fraction of the first N elements of A in C tends to λ. Here braces denote fractional part and ||·|| denotes distance to the nearest integer.

For a short proof choose θ and φ independently uniformly modulo one. For distinct integers m,n, the two phases mθ+φ and nθ+φ are independent uniform variables modulo one: the first is uniform and independent of θ, and their difference is (n−m)θ, uniform modulo one. The hit count for the first N elements therefore has mean λN and variance Nλ(1−λ). Chebyshev's inequality at N=k² and the summability of k⁻² give convergence of the fraction almost surely along the squares (apply this at countably many positive error thresholds). Monotonicity of the count and (k+1)²/k²→1 fill the intervening indices. The condition ||dθ||>3λ has positive probability, so a choice meeting both requirements exists.

For any six elements in C, the difference of the two three-term sums has phase of norm less than 3λ after multiplication by θ: the six fractional parts are in [0,λ), and the intercept φ cancels. Hence d is excluded from 3C−3C. No equidistribution assumption on A is used.

## Switching conditions while controlling every prefix

Choose an infinite list dⱼ in which each positive integer occurs infinitely often. For instance concatenate the lists (1), (1,2), (1,2,3), …. Let λⱼ=(1−1/(j+1))/6 and eⱼ=2⁻ʲ. Choose one condition Cⱼ as above for (λⱼ,dⱼ), and let Eⱼ(n) count its hits among the first n original elements. Choose increasing indices Nⱼ sufficiently large that

* |Eⱼ(n)−λⱼn|≤eⱼ n for all n≥Nⱼ;
* Nⱼ₊₁≥2Nⱼ and a_(Nⱼ₊₁)>a_(Nⱼ)^(j+1).

This is possible recursively: once the conditions have been fixed, both the required convergence thresholds and the preceding endpoint are known. Use Cⱼ on indices Nⱼ<i≤Nⱼ₊₁ to decide which elements to keep. The initial finite segment is immaterial.

For a prefix ending at n in stage j, the absolute difference between the retained count and the sum of the prescribed λᵢ times their covered stage lengths is at most an initial constant plus
$$\sum_{i<j} e_i(N_{i+1}+N_i)+e_j(n+N_j).$$
This is o(n). Indeed split off finitely many old stages, then bound the errors of the remaining ones by their supremum times O(n), since doubling gives ∑_{i<j}N_{i+1}≤2Nⱼ≤2n. The prescribed average tends to 1/6 since λᵢ→1/6. Taking n=A(x) proves the density conclusion on all prefixes, including ones in the interior of a long stage.

At any occurrence j of d choose H=a_(Nⱼ). Since H^(j+1)<a_(Nⱼ₊₁), every original element in (H,H^(j+1)] has index strictly between the two stage endpoints and is tested by Cⱼ. All retained elements there belong to Cⱼ. Restriction to (H,Hᴹ] works as soon as j+1≥M. This proves the gap assertion for one and the same B and for all d,M.

## Consequence for the quantifiers in problem 41

If A(x)≥δx^(1/3) eventually, the thinning satisfies B(x)≥(δ/7)x^(1/3) eventually, hence also has dense geometric windows for a sufficiently large fixed endpoint ratio. But no permanent nonzero old difference of B has bounded-gap returns as a difference of two outer triple sums on all sufficiently large comparable scales. Precisely, fix d and any constants K>1 and L>1. On arbitrarily large bands (H,Hᴹ] with M≥2, every window (X,KX] fully inside the band fails for d. For large H the failed starts include [H,LH], and their multiplicative extent can be arbitrarily large. This conclusion applies even if K and L are chosen after B and d. It excludes joint returns for any permanently fixed set of at least two tags when a common output would yield that fixed difference.

This does not contradict the [uninterrupted-window theorem](contiguous.md): there the common old tags are chosen anew at each starting H. On a gap band, any surviving difference h must satisfy ||hθⱼ||<3λⱼ; that permits many moving h while forbidding the designated dⱼ. Nor does it contradict the [fixed-tag subsequence theorem](fixed-tags.md), which imposes no gap bound. [Wang and Yang](https://arxiv.org/abs/2611.01871) exhibit sparse regions in particular B₃ sets of zero lower normalized density. The present gaps are gaps in *representations of a prescribed difference*, compatible conditionally with positive lower normalized element density.

The thinning is elementary and applies to arbitrary integer sets. No optimality of 1/6 or literature priority is claimed. The exact finite check exercises the Bohr exclusion and moving stages, including repeated summands. The infinite density and diagonal argument are given above, without proof-assistant formalization.
