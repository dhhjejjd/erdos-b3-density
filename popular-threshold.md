# Popular differences: a same-threshold comparison and a dense finite obstruction

Fix the original B₃ set throughout the bounds below. Let F=A∩[1,H], f≥2. In each of the disjoint geometric windows partition its points into a lower and upper half Sᵢ,Uᵢ. Put Zᵢ=Sᵢ+{v+w:v,w∈Uᵢ,v<w}, zᵢ=|Zᵢ|>0, and take Iᵢ containing F+Zᵢ. Write ρᵢ=zᵢ/|Iᵢ|, p=∏ρᵢ, cᵢ(d)=|Zᵢ∩(d+Zᵢ)|/zᵢ. For 0<τ<1 write qτ for the fraction of positive old differences with minᵢ cᵢ(d)≥τ.

## The same τ on both sides

Let Cᵢ=min(f,|Sᵢ|,floor(|Uᵢ|/2)), C=minᵢ Cᵢ. Then

$$
\max\left(0,\frac{(fp-1)/(f-1)-\tau}{1-\tau}\right)
\ \le q_\tau\le\
\min\left(1,\frac{C-1}{(f-1)\tau}\right).
$$

The lower bound uses the [joint capacity inequality](joint-capacity.md): the average over D(F) of ∏cᵢ(d) is at least (fp−1)/(f−1). Off the threshold set the product is at most τ, and on it at most one. For the upper bound form in each row the Gram matrix Gᵢ(a,b)=cᵢ(b−a). It has row sums at most Cᵢ: conditional on hitting tag a, each output hits at most Cᵢ tags, by disjointness of the outer triples at a common output. The spectral radius is at most Cᵢ. If Eτ is the adjacency matrix on the old tags of pairs above threshold in *all* rows, I+τEτ≤Gᵢ entrywise, giving the same bound also for the spectral radius of Eτ, namely (C−1)/τ. Applying the all-ones test and positive-difference uniqueness gives the stated fraction. The upper estimate is for the original, unmodified integer set.

**Threshold mismatch.** In each row fρᵢ is the expected tag occupancy and is ≤Cᵢ. Hence fp≤C. Whenever this lower bound is positive, τ<(fp−1)/(f−1)≤(C−1)/(f−1), and the upper bound is exactly the trivial one. Applying the same cap to tensor products of rows replaces τ by τ raised to the number of those rows and cannot repair this. The dense-window hypothesis supplies lower bounds on ρᵢ; it does not reverse this inequality.

As a precise limitation of this occupancy calculation, an abstract row can choose a uniformly random k-subset of f labels (2≤k≤f). Then every tag has marginal k/f, each off-diagonal conditional overlap is (k−1)/(f−1), and its Gram matrix attains the row-sum cap k. Independent rows can all have this law, so qτ=1 for every τ≤(k−1)/(f−1). At each outcome disjoint triples can be assigned to the hit labels with k lower and 2k upper slots. This is an incidence model, not a claim of integer realizability. The following separate construction checks what happens for genuine integer windows.

## Fixed-depth integer theorem

For any fixed J≥1, there are positive constants δⱼ,τⱼ and arbitrarily large H with a finite integer B₃ set A for which:

* F=A∩[1,H] and each of the J **consecutive** windows (2ⁱH,2ⁱ⁺¹H], 0≤i<J, have critical size, at least δⱼ times the cube root of their right endpoint;
* all but Oⱼ(1) of the positive differences of the entire F satisfy minᵢ cᵢ(d)≥τⱼ.

In particular, for any fixed depth the proportion tends to one at a positive constant threshold, not just at one representation per difference. The same examples satisfy this conclusion at arbitrarily smaller thresholds, including ones giving a positive joint-capacity lower bound (the row densities are bounded below for fixed J). No constants uniform in J are claimed.

### Finite-field estimate for one row

Take arbitrarily large primes l>3. In G=(ℤ/lℤ)³ use the moment curve v(t)=(t,t²,t³). Its unordered triple sums are unique by Newton's identities. Fix three small axis-parallel open cubes in the unit torus, with side less than 1/20, contained inside (0,1)³. The positive and negative triples will each use one point from each cube. For each cube choose a fixed smooth periodic bump w between zero and one, supported in the cube, bounded below on a smaller cube about its center. Coordinates of group elements are represented in {0,…,l−1}.

For each bump use the group measures μ=l⁻¹ ∑ₜ w(v(t)/l)δᵥ₍ₜ₎ and ν=l⁻³ ∑ₓ w(x/l)δₓ. Their Fourier transforms (no normalization on the sum of measure masses) differ uniformly by O(l⁻¹ᐟ²). Indeed the unweighted curve probability has transform one at zero and at most 2/√l elsewhere by the classical complete additive-character bound for polynomials of degree at most three, with linear phases vanishing exactly. The sampled bump has uniformly bounded Fourier ℓ¹ norm under probability-normalized counting, by aliasing its absolutely summable torus Fourier series. Multiplication by the bump convolves its coefficients with the curve transform, giving the estimate. See the [classical Weil bound as stated by Wan and Wang](https://www.math.uci.edu/~dwan/IndexChar.pdf).

Let g(x) be l³ times the mass at x of the convolution of the three μ's and their three reflections, and g₀ the analogous reference density for the ν's. In the frequency product expand each factor as ν̂ plus its error (and conjugate for reflections). Every nonconstant error term that has at least one reference factor contributes O(l⁻¹ᐟ²) uniformly in physical space: place a reference factor in ℓ¹, an error in ℓ∞, and all others in ℓ∞. The term with six errors has squared L² norm on G with *probability* counting at most O(l³·l⁻⁶)=O(l⁻³) by Parseval. These normalizations correspond to physical densities g,g₀, not point masses. Thus outside O(1) group elements the six-error contribution has absolute value less than any given fixed positive constant.

The reference density g₀ is bounded below by a fixed positive constant whenever the centered coordinates of x/l are sufficiently close to zero. For example, restrict the first five summands to smaller cubes around their respective centers; the balancing sixth point then lies inside the positive core of its bump, since the signed sum of all six centers is zero. Each of the five choices has ≫l³ possibilities and g₀ normalizes the count by l¹⁵. Consequently g(x)≥c>0 throughout a fixed neighborhood of zero except at O(1) group elements. In unweighted integer counts this gives at least c l³ ordered-by-role pairs of triples, since g is the count weighted by the six bumps divided by l³.

### Integer placement and the actual old pool

For fixed J take five pairwise disjoint equal cubes per row, with all 5J cubes disjoint and away from the coordinate boundaries. Reserve another disjoint small cube for the old points. Use the estimate above on cubes numbered 1,4,5 of each row; make the old cube sufficiently small that every difference of its points is in the good *neighborhood* of every row (the finite exceptional sets are handled below). Each fixed cube contains (volume+o(1))l curve points by the same Fourier estimate, using smooth approximation to its indicator. This includes the possibly much smaller old cube.

Encode each selected parameter by its three standard digits in integer base B=4l, in positions 1,B,B². Put H=8B³. Use only parameters in the old cube or the designated row cubes. Put the old points below H with common high part H/2. For row i add 2ⁱH+(j−1)B³ to the code in cube j=1,…,5. The low codes are positive and less than B³; the prescribed windows and the old pool are exact. Equality of three encoded sums implies equality of the three low-digit sums modulo l, since the digit sums are below B. Newton's identities and the use of distinct parameters prove the B₃ condition. Every cube has positive limiting point density on the parameter line; each row has asymptotically equal counts in its five cubes. Its lower half contains all of cube 1 and its upper half contains cubes 4 and 5. It follows that zᵢ is comparable to l³ while H is comparable to l³. All constants may depend on J.

For any two old parameters the group difference is nonzero and identifies its ordered endpoints by the B₂ property. Thus Oⱼ(1) exceptional group shifts cost at most Oⱼ(1) old differences. For every other positive old difference, the six counts in each row lift to its **exact integer value**: coordinate differences between matching roles lie in intervals of width controlled by the cube side, and the sum of three such signed coordinate differences differs from an old coordinate difference by strictly less than l in absolute value. Congruence therefore gives equality in each coordinate. High parts cancel because the two triples use the same role pattern. The ordered-by-role triples label distinct pair-sum choices in Zᵢ and each integer triple sum has its unique multiset. Hence the numerator defining cᵢ is ≥cⱼ l³, while zᵢ≤l³. Taking the minimum over finitely many rows proves the theorem.

## Boundary and checks

The fixed-depth result is a finite obstruction, not a critical-density construction across log H rows. It supplies no uniform τⱼ or δⱼ as J increases. The [earlier infinite example](support-saturation.md) covers the unbounded-depth support question but loses critical outer counts. Neither result settles the present positive-lower-density hypothesis on the whole interval [H,H²]. An upper estimate that counts positive but very small multiplicities differently would still have to use additional arithmetic dependence between many genuinely dense rows, beyond the above Gram and disjointness caps. [Problem 41](https://www.erdosproblems.com/41) remains open. Priority for this application of finite-field estimates has not been established.

The companion tests check exact same-threshold inequalities, the uniform-subset comparison, and the group-to-integer lift on finite data. The asymptotic exceptional-set estimate is proved above, not certified by small examples or formalized in a proof assistant.
