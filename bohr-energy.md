# Recurrent four-term differences in Bohr neighborhoods

Let A be a B₃ set of positive integers; triple sums determine their multisets, repetitions allowed. Call d a proper four-term difference in T if d=u+v−w−z with four distinct elements of T. Every such d lies outside A−A when T⊂A. Indeed equality to a−b would force {u,v,b}={w,z,a}, impossible since u,v are distinct and both would have to match a.

**Multiscale theorem.** Suppose A(x)≥δx^(1/3) for all sufficiently large x. For any fixed rank r, 0<ρ≤1 and arbitrary real frequencies θ₁,…,θᵣ, for every sufficiently large integer H there are ≫ H positive integers d≤H with all ||dθᵢ||≤ρ such that each d is a proper four-term difference in ≫ log H distinct, pairwise disjoint geometric blocks of A. Here ||·|| denotes distance to the nearest integer. The constants can depend on δ,r,ρ; the threshold can also depend on when the lower counting bound starts. They are uniform in the frequencies, which may change with H. The same family of blocks works for all the d at a given H. This is a necessary condition for a counterexample, not a contradiction.

## An unconditional local energy bound

Let T be any finite B₃ set with m≥2 points in an interval of length X≥1. Put P={u+v:u,v∈T, u<v}, M=m(m−1)/2. Pair sums are distinct by padding with an identical third summand. For any finite integer set U, write r_U(d) for the number of ordered pairs with difference d. For d≠0 one has r_P(d)≤m.

To verify the cap, a representation (u+v)−(w+z) with cancellation gives d∈T−T. For d=a−b in T−T, ordered endpoints a,b are unique and the triple-multiset argument above excludes every proper representation. The representations are precisely (a+t)−(b+t) for t∈T other than a,b. Otherwise all representations are proper. Two distinct representations cannot share an element of their positive pairs: cancelling it across the equality of differences gives a triple equality, and the other positive element of the first pair cannot match either of its own negative elements. It must match the other positive element of the second pair, after which the negative pair is determined. Thus the positive pairs of distinct proper representations are disjoint and their number is at most floor(m/2).

Let B be any finite integer test set of size n and diameter at most X. Counting coincidences p+b=p′+b′ and applying Cauchy–Schwarz gives
$$
\sum_{d\ne0} r_B(d)r_P(d)\ge M^2n^2/|P+B|-Mn .
$$
The subtracted term counts the diagonal. Since |P+B|≤3X+1≤4X, if n≥32X/m² then n≥8X/M and
$$
\sum_{d\in(P-P)\setminus\{0\}}r_B(d)
\ge \frac{m^3}{128X} n^2 .
$$
Here M≥m²/4 and we divided the off-diagonal energy by the multiplicity cap m. The test set is completely arbitrary; it need not be an interval, and no averaging of its location or frequencies is involved.

## Reusing the same test set in many disjoint blocks

The elementary triple count gives A(x)≤18^(1/3)x^(1/3) for x≥1. Choose an integer K large enough that 18^(1/3)K^(-1/3)≤δ/2 and write κ=δ/2. Each block T=A∩(X/K,X] at a sufficiently large endpoint X has m≥κX^(1/3).

More generally take any B⊂[1,H] of cardinality n≥H^(1/3+ε) for fixed ε>0. Use endpoints X=KH,K²H,… up to (κ²n/32)³. There are L≫ log H of them (in the nonvacuous range ε≤2/3); their blocks are disjoint and every one satisfies the local bound's size and diameter conditions. Write γ=κ³/128. If h(d) counts the blocks with d∈(P−P)\{0}, then
$$
\sum_d r_B(d) h(d)\ge \gamma L n^2.
$$
Since h≤L and ∑r_B=n², the differences with h≥γL/2 account for at least γn²/2 ordered pairs. As r_B(d)≤n and both signs occur symmetrically, there are at least γn/4 distinct positive such d. For large H they each occur in at least two blocks. If d belonged to A−A, all its representations would cancel and use the same unique two endpoints of d in A; disjoint blocks cannot both contain those endpoints. Hence each selected d lies outside A−A and every counted block gives four distinct elements.

To obtain the stated Bohr conclusion, partition each fractional coordinate {bθᵢ}, for b=1,…,H, into ceil(1/ρ) equal half-open cells. The largest common cell gives a test set B of size at least H/ceil(1/ρ)^r. Its differences all satisfy the required inequalities. The preceding argument applies, for example with ε=1/3 for all sufficiently large H. The conclusion measures the number of distinct d and their multiplicity in blocks, not the number of different quadruples in one block.

## Why recurrence alone does not settle the problem

An actual infinite, sparse B₃ set allows the same d=1 as a proper four-term difference infinitely often. For j≥0 use disjoint triples of decimal places and put w=10^(3j+1), u=10^(3j+2), v=10^(3j+3), t=u+v−w−1. Take all four elements of every block. They are distinct and u+v−w−t=1.

In an equality of two triple sums, denote by nᵤ,nᵥ,n𝓌,nₜ the signed multiplicities in each block. Reduction modulo 10 forces the total signed count of t's to be zero (its absolute value is at most three). Expansion in the reserved powers of ten then gives nᵤ+nₜ=nᵥ+nₜ=n𝓌−nₜ=0 in each block: the coefficients have absolute value at most six, so reducing successively modulo 10 after dividing out the lowest power proves uniqueness. Any nonzero nₜ would require another of opposite sign in a different block. Each such block uses at least two positive multiplicities, impossible with only three on either side. Thus all multiplicities agree. This example explains why a single recurring d fails to give a contradiction. It does not exhibit the linear family of recurring differences at critical density from the theorem.

The proof uses elementary local additive energy, the B₃ property and a Bohr cell partition. For context see [Helm on the distribution of B₃ sequences](https://www.sciencedirect.com/science/article/pii/S0022314X96900694) and [Erdős problem 41](https://www.erdosproblems.com/41). Priority for this combination of estimates has not been established. The independent finite checks cover multiplicities, energy, exclusion from A−A, and the sparse example. They do not formalize the infinite arguments.
