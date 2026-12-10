# Joint constraints for moving positive difference sets

For a finite F inside a fixed B₃ set A, use only positive differences:
$$D(F)=\{|a-b|:a,b\in F,\ a\ne b\},\qquad f=|F|.$$
The joint nature of this set gives more information than its cardinality alone. The results below concern positive differences of actual tags, not arbitrary signs selected from an interval.

## Turnover and additive structure

Each positive difference of A has a unique ordered pair of endpoints (pad a pair-sum equality to a triple-sum equality). Thus for any two finite pools F,G in A,
$$D(F)\cap D(G)=D(F\cap G),\qquad |D(F)|=\binom f2.$$
With g=|G| and k=|F∩G|, the size of the symmetric difference is binom(f,2)+binom(g,2)−2binom(k,2). For equal sizes, replacing l tags loses exactly l(2f−l−1)/2 old positive differences. These identities apply to pools at adjacent scales, but do not specify how they must be chosen.

There are exactly binom(f,3) unordered Schur triples {d,e,d+e} in D(F), all with d≠e. In a relation d+e=h, orient the unique edges representing d,e upwards and the edge for h downwards. The three head labels and three tail labels have equal sum and hence are equal as multisets. Three directed non-loop edges balanced at all vertices must form a directed triangle. Conversely three increasing tags give the two successive gaps and their sum. Equal successive gaps are excluded by pair-sum uniqueness. Edge uniqueness makes the correspondence one-to-one. In particular the old differences form a constrained family with a prescribed additive-triple count.

Adjacent pools can even be chosen identical in a bounded range of starting scales. Fix C≥1 and 0<ε<1/3. Under positive lower critical density, run the [product-of-windows proof](contiguous.md) once from H to C²H², with tags below H. Take J=floor(log(C²H)/log K), and geometric steps (C²H)^(1/J) between K and K². The common pool has size at least δH^(1/3) (C²H)^(-log(1/ρ₀)/log K), hence ≫ H^(1/3−ε) for large fixed K. For each H′∈[H,CH], retain the complete master windows inside (H′,H′²]. Merge each leftover end piece into the neighboring complete window (there are many complete windows for large H). This covers the desired interval, and the endpoint ratios are at most K⁴. The witnesses in each retained master window still belong to the enlarged window; the assertion here only needs disjoint triple representations, not a fresh split at its median. Thus within this range the pool need not turn over at all. The argument does not keep it fixed indefinitely.

## Capacity shared across all the differences

Let T be an outer block of m elements disjoint from F, and use Z={u+v+w:u<v<w in T}, z=|Z|=binom(m,3). For z>0 let L be the number of integers in any interval containing F+Z. Put k=|D(F)∩(Z−Z)|, counting positive differences. Then
$$ k\ \ge\ \frac f2\left(\frac{fz}{L}-1\right). $$
Indeed let n(r) be the number of translates a+Z containing r for a∈F. The total is fz. The sum of binom(n(r),2) equals the sum over d∈D(F) of |Z∩(d+Z)|, using uniqueness of tag differences. Each of the k nonzero terms is at most z. Cauchy–Schwarz gives 2kz≥(fz)²/L−fz. The same identity applies to every subpool of F.

If all of D(F) is excluded from 3T−3T, even allowing repeated outer elements, the translates a+Z are pairwise disjoint. In particular
$$ f\binom m3\le L,\qquad m\le 2+(6L/f)^{1/3}.$$
At a comparable or larger scale X, with L=O(X) and m≥δ′X^(1/3), a positive fraction of D(F) is forced to occur once f is sufficiently large. A thinning of such a block that excludes *all* differences can retain at most O(1/(δ′ f^(1/3))) of the original points, up to the additive two-point term. This bound uses global B₃ uniqueness and discrete packing only. It supplies no contradiction for differences that do occur: the representation of every member of a selected common pool is already compatible with that inequality. It does not supply a lower bound on turnover for pools that can be reselected.

## One Bohr condition for s prescribed shifts

For a nonempty finite set E of s positive integers put
$$\Delta(E)=\max_{\theta\in\mathbb R/\mathbb Z}\min_{d\in E}\|d\theta\|.$$
Every 0<λ<Δ(E)/3 is a relative density attainable on an arbitrary infinite input set A by one arc filter which excludes E from the signed triple differences. Indeed the slopes with min||dθ||>3λ contain a nonempty open set. For almost all slopes and intercepts the arc condition has relative density λ along A, by the [pairwise independence argument](gap-thinning.md#a-single-bohr-condition). The phase difference of two triple sums from the arc has norm <3λ. The cost uses one slope for all shifts.

Unconditionally Δ(E)≥1/(2s), by the union bound on the s exceptional arcs in slope space: for each d the bad slopes ||dθ||≤t have measure 2t for t<1/2. In particular any λ<1/(6s) works. Conversely for E={1,…,s} and input A=ℕ even an arbitrary non-Bohr subset excluding E from 3B−3B has successive elements at least s+1 apart (B−B⊂3B−3B for nonempty B). Its upper density is at most 1/(s+1). Hence the worst-case guaranteed order for arbitrary s-element lists and arbitrary input is 1/s up to absolute constants. This upper example is not a B₃ input. In the interval-phase method the conjectured uniform improvement Δ(E)≥1/(s+1) is the classical [lonely runner speed problem](https://arxiv.org/abs/2610.23790), not an established general input used here.

There is also a finite version for moving lists, avoiding any asymptotic equidistribution threshold. For any one finite nonempty block, pick a good slope then average over the intercept: some intercept retains at least λ of its points. To use a *single* slope and intercept on finitely many blocks of sizes nᵢ, take λ=1/(12s). Under a random slope the probability of some bad shift with ||dθ||≤3λ is at most 1/2. Pairwise independence bounds the probability of retaining less than λnᵢ/2 in block i by 4/(λ nᵢ). Thus if ∑ᵢ 1/nᵢ < 1/(96s), one common filter excludes E and retains at least 1/(24s) in every block. For E=D(F), s=binom(f,2), so this gives a retention guarantee of order f⁻² when the block-size condition holds, far below uniform positive retention. It need not be optimal for structured E.

## Forcing turnover of a designated old pool at constant retention

Partial exclusion has a different cost from complete exclusion. Fix an integer k≥8 and a designated old pool F of f≥2 tags. Let Tᵢ be finitely many new blocks of sizes nᵢ. If
$$ k^2/f+24k\sum_i 1/n_i<1,$$
there is one Bohr arc filter retaining at least 1/(12k) of every block. Write T′ for the union of the retained points. Then

* at most 2f²/k positive differences of F belong to 3T′−3T′;
* for any next pool G whose positive differences all belong to 3T′−3T′, one has |F∩G|≤4f/k, hence |D(F)∩D(G)|≤binom(floor(4f/k),2).

Indeed choose a uniform random slope and intercept. Split the circle into k equal half-open bins. In each bin the number of old phases has mean f/k and variance ≤f/k, by pairwise independence. With failure probability ≤k²/f all bins contain at most 2f/k old phases. Use the first subarc of length λ=1/(6k) as the filter. The probability of some new block retaining fewer than λnᵢ/2 points is at most 24k∑1/nᵢ by the same variance calculation. A joint good choice exists.

For a surviving positive difference of two old tags, their phases are at circular distance strictly less than 3λ=1/(2k). For each fixed tag, its potential partners lie in an open arc of length 1/k, meeting at most two bins. This gives at most 4f/k partners, hence the difference bound by counting unordered pairs. Fixing any one old element in F∩G puts that entire intersection in the same arc; this proves the turnover bound. These statements continue to hold if more outer points in the same filter are added.

For fixed k this retains a constant independent of f while deleting at least a 1−4f/(k(f−1)) fraction of the old differences as possible outer triple differences. For instance k=32 forces the overlap of old and next tag pools to be at most f/8 and retains at least 1/384 of each new block under the size condition. The list of excluded differences is chosen by the filter; there is no guarantee of deleting an adversary's prescribed list at this retention. On successive geometric windows with nᵢ≫Xᵢ^(1/3) the sum of the reciprocals is dominated by a constant times the inverse cube root of the first scale. Thus the construction applies on long outer bands for large enough starting scales. It is a construction by thinning, not a claim that unmodified successive pools must have small overlap; compatible pool choices in a single family of windows were given above.

## The scope of the constant 1/6

For a single shift Δ({d})=1/2. The supremum certified by a connected single-arc *phase separation* is therefore 1/6. More generally let S be a measurable mask in any finite-dimensional torus with Haar measure λ, and require (3S) and its translate by the shift phase to be disjoint. For compact subsets of S, the connected-group [Macbeath–Kneser inequality](https://link.springer.com/content/pdf/10.1134/S0081543818080163.pdf) gives measure at least min(3λ′,1) for their triple sums when the subset has measure λ′. Disjointness gives min(3λ′,1)≤1/2. Inner regularity yields λ≤1/6. This is a bound for disjointness of the phase sets themselves. It need not bound relative retention on an input concentrated on exceptional phases or on a finite quotient.

Likewise for E=D(F), if the f translates of 3S by the tag phases are pairwise disjoint then λ≤1/(3f) for f≥2. Coincident tag phases cannot certify exclusion of their nonzero difference. None of these statements determines the optimal universal retention for a single shift among all methods on arbitrary integer inputs; for example parity retains half of ℕ for an odd shift. The earlier switching construction achieves a limiting fraction 1/6 with changing masks, whereas a fixed generic arc gives the supremum by approximation.

These are finite capacity, turnover, and filtering results for the moving-difference question. They use standard sumset packing, the elementary Bohr bound and the cited connected-group inequality. Priority for their combination is not established. [Erdős problem 41](https://www.erdosproblems.com/41) remains open. The companion script checks the exact discrete identities and exclusions on finite inputs, without proof-assistant formalization.
