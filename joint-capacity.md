# Joint capacity for all pools and coherent Schur triples

Let A be a B₃ set of positive integers. Fix a finite reservoir V⊂A of old tags and actual outer blocks T₁,…,Tⱼ. No thinning or modification of A is performed. In row i let Zᵢ be a nonempty set of outer triple sums, let zᵢ=|Zᵢ|, and let Iᵢ be an integer interval containing V+Zᵢ. Put ρᵢ=zᵢ/|Iᵢ|, p=∏ρᵢ. Positive differences are denoted by D(G). All finite bounds below are deterministic and simultaneous for the possible choices of pools on these rows.

## Weighted capacity for different pools in different rows

Let cᵢ(d)=|Zᵢ∩(d+Zᵢ)|/zᵢ. Choose any participation weights 0≤wᵢₐ≤1 (in particular, indicators of a∈Fᵢ for arbitrary row pools Fᵢ). The matrix on V with entries

$$
K(a,b)=\prod_i\left[1+w_{ia}w_{ib}\big(c_i(b-a)/\rho_i-1\big)\right]
$$

satisfies K−11ᵀ positive semidefinite. Equivalently ∑ₐ,ᵦ uₐuᵦK(a,b)≥(∑ₐuₐ)² for every real weighting u. For the proof sample an independent uniform output rᵢ from each Iᵢ, and form the random variable for tag a given by

$$X_a=\prod_i\left(1-w_{ia}+w_{ia}\,1_{r_i\in a+Z_i}/\rho_i\right).$$

Each has mean one; their second moment matrix is exactly K. Independence is only in the choice of output coordinates. No independence is imposed on the integers. The product counts joint output vectors, not a sum of possibly duplicated one-window incidences. With zero-one participation a pair contributes a factor cᵢ(d)/ρᵢ only in the rows where both participate. A row where only one participates contributes one.

For common participation in all rows and a pool G of size f, this yields the explicit pair bound
$$\sum_{d\in D(G)}\prod_i c_i(d)\ge (f^2p-f)/2.$$
Unique endpoints of positive differences are used here. Every pool with f>1/p contains a difference present throughout. If fp≥2, at least pf²/8 distinct differences even have product ≥p/4: terms below the threshold contribute at most pf²/8 and the total is at least pf²/4. This is partial coverage for **every** sufficiently large pool on the given blocks; its guaranteed proportion depends on the number and densities of the rows.

## Cubic capacity and coherent Schur triples

For a<b<c in G define
$$t_i(a,b,c)=|(a+Z_i)\cap(b+Z_i)\cap(c+Z_i)|/z_i.$$
One unit of this quantity tests the same output for all three tags. On a common output vector let N be the number of hits in G in all rows. Then
$$\mathbb EN=fp,\qquad \mathbb E\binom N3=p\sum_{a<b<c}\prod_i t_i(a,b,c).$$
The piecewise linear interpolation of n↦binom(n,3) on nonnegative integer n (zero below 3) is convex. If fp≥6, Jensen gives E binom(N,3)≥(fp)³/48, since binom(floor(fp),3)≥(fp)³/48 for fp≥6. Thus at least f³p²/96 triples have product ≥p²/16: triples below that threshold contribute at most f³p²/96, and each other term is at most one. Every such triple gives the three positive differences b−a,c−b,c−a, simultaneously supported with a common output for its tags in each row. No two triples yield the same unordered Schur triple: the positive gaps determine their endpoint edges uniquely and the three successive tags are thereby recovered. This uses the special triangular structure of D(G).

For a hypothetical counterexample and any ε>0, take the [contiguous windows](contiguous.md) across (H,H²]. They have bounded endpoint ratios depending on δ,ε, and p≥H⁻ᵋ. For V=A∩[1,H] the same fixed rows work for every subpool G. In the full reservoir there are ≫H^(2/3−ε) distinct persistent differences and ≫H^(1−2ε) coherent Schur triples (take ε<1/3). For each triple each individual normalized intersection is at least p²/16. These are counts of distinct differences and distinct triangles, respectively; there need not be one output vector serving all counted triangles. Extracting a single pool of size ≫H^(1/3−ε) instead would give only ≫H^(1−3ε) triangles from that pool.

## What partial coverage can say about overlap

Write R for a symmetric representation support, using its positive part in counts. Suppose G has size g and |D(G)∩R|≥η binom(g,2). For another pool F and t=|F∩G|,
$$\binom t2\le(1-\eta)\binom g2+|D(F)\cap R|.$$
Indeed, the missing differences on the overlap consume the same missing-difference budget as those in G. If each vertex of F has at most Δ partners in F whose difference is in R, replace the last term by tΔ/2. Thus t(t−1−Δ)≤(1−η)g(g−1). For F=G with high coverage, partial coverage alone cannot imply small overlap. An upper bound on coverage in the *old* pool is genuinely additional information; a thinning argument does not establish it in the original A.

Two quantifiers are distinct. Every large pool contains some difference from the common support; no individual difference is mandatory in every freely selectable pool. In fact a synchronized pool from the contiguous-window theorem can be split into two disjoint halves, still comparable in size and both valid in every row. Their positive difference sets are disjoint by endpoint uniqueness. The same pool may instead be retained in all rows. Neither compulsory turnover nor a drop in normalized element density follows from this freedom.

## Energy and an upper obstruction for the Bohr parameter

The additive energy of D=D(F) satisfies E(D)≤6f⁵. Each solution d₁+d₂=d₃+d₄ injects via its unique oriented endpoints into an equality between two ordered four-term sums of elements of F (keep slots in the fixed order determined by the equation). For a fixed sum there are at most 6f ordered representations: choose the first summand and the remaining triple is unique up to order. There are f⁴ ordered quadruples in all. The order f⁵ is attained up to constants in finite critical-size examples: if F has diameter O(f³), then |D+D|=O(f³) and E(D)≥|D|⁴/|D+D|≫f⁵. Such examples are supplied by the [power-sum construction](modular-blocks.md). In particular for a finite set U with |U+U|≤K|U| one has |D∩U|≤(6f⁵ K|U|)^(1/4) by the same lower-energy inequality. This is useful only when stronger than the trivial bounds.

Even restricting to B₃ pools, for every sufficiently large f there exists one of cardinality f with
$$\Delta(D(F))\ll \frac{\log f}{f^2}.$$
Here Δ denotes the maximum over slopes θ of the minimum circular distance ||dθ|| for d∈D(F). A probabilistic proof controls *all* slopes. Draw f independent uniform integers from [1,N], N=ceil(f⁷). With failure probability O(f⁶/N)=o(1) their values are distinct and B₃: after cancelling common indices in a nontrivial equality of two index triples, condition on all but one surviving index, giving probability at most 1/N. The same argument covers duplicates.

Take t=200 log(f)/f². At a fixed slope put the f phases in m=ceil(1/t) equal bins. Even for a highly nonuniform bin law, the chance of all distinct bins is at most (m)_{f}/m^f, where the numerator is the falling factorial. Indeed it is f! times the elementary symmetric polynomial of degree f in the bin probabilities, maximized at the uniform vector (pairwise averaging, or Maclaurin's inequality). For large f this is at most exp(−f(f−1)/(2m))≤exp(−f²t/8). A grid of O(N/t) slopes has mesh at most t/(2N). If any slope separates every pair by more than 2t, a grid slope separates every pair by more than t since all integer differences have absolute value less than N. This requires distinct bins. The union bound O((N/t)exp(−f²t/8)) is o(1). Some B₃ outcome therefore has Δ≤2t. It can be extended to an infinite B₃ set by successively adjoining an integer greater than three times the preceding maximum; the count of new terms in a triple then determines disjoint sum ranges. No critical-density extension is asserted.

The [Hu–Jing preprint](https://arxiv.org/abs/2610.23790) reports a general lower bound (1+c)/(2s) for s distinct positive integer speeds, slightly stronger than the elementary union bound. For s=binom(f,2) the example above rules out a universal power improvement f^(−2+κ), for any fixed κ>0, from the B₃ assumption alone. It leaves a logarithmic gap and does not address pools additionally known to have critical size relative to their diameter. No general lonely-runner conjecture is assumed.

The covariance and counting arguments are finite identities. The program checks them by exact enumeration of output vectors, including different row pools and fractional participation, and evaluates the discrete energy bound. It does not serve as a verification of asymptotic density or of the probabilistic existence proof. Literature priority for this combination is unestablished. [Erdős problem 41](https://www.erdosproblems.com/41) remains open.
