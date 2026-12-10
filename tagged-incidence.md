# Small tags hitting signed triples through recurrent four-term differences

Assume A is B₃ and A(x)≥δx^(1/3) for all sufficiently large x. For large integer H take U and S to be respectively the lower and upper halves of A∩[1,H] in increasing order (discard an unpaired middle element). Write u=|U| and s=|S|, both comparable to H^(1/3). Fix any Bohr rank r, radius 0<ρ≤1 and frequencies θ₁,…,θᵣ. Constants below depend only on δ,r,ρ. The method is discrete throughout.

**Tagged incidence theorem.** There are ≫H distinct integers y in [1,2H] outside A−A with the following properties.

* Each y has a unique labeled representation y=a′+b′−b with a′ in S, b,b′ in U and b≠b′.
* For each such y there are ≫s different tags a in S such that h=y−a is positive, outside A−A, and satisfies ||hθᵢ||≤ρ for all i.
* For every such (y,a), in ≫log H disjoint geometric blocks T above 2H, the same h has ≫|T| representations u₁+v₁−w₁−z₁. In each block one can choose ≫|T| of these representations with pairwise disjoint four-element supports. The ambient list of blocks is common; the successful sublists and matchings may depend on (y,a).

Here ||·|| denotes distance to the nearest integer. In particular the tag a+h hits a specified integer in 2A−A with many independent choices of a. No claim is made that the matchings for different tags are disjoint.

## Why avoidance alone is weak

Write D=A−A. Then |D∩[1,2H]|=Oδ(H^(2/3)). A difference c−b in that range with b≤2H comes from a pair in [1,4H]; the elementary three-sum count gives O(H^(2/3)) such pairs. For the remaining pairs b>2H, append any t in A∩[1,2H]. All integers t+c−b are distinct and lie in [1,4H]: equality forces a triple equality, the unique small entries match, and the ordered pair is then determined. There are at most 4H/A(2H) such pairs. Thus under the counterexample hypothesis avoidance of D alone already holds for almost every h at this scale. Recurrence of the *representations* contains additional information.

## A product test set and the multiplicities it preserves

All s u sums a+b with a in S and b in U are distinct by the B₂ property inherited from B₃. Split the coordinate vectors ({(a+b)θᵢ}) into equal cells of width at most ρ, using ceil(1/ρ) cells per coordinate. Keep the sums in one most populated common cell to obtain B⊂S+U with n=|B|≥s u/ceil(1/ρ)^r. Its diameter is at most 2H. Every ordered pair in B² retains four labels through its unique two decompositions, and every difference is in the desired Bohr neighborhood.

Choose K and κ=δ/2 as in the [local energy proof](bohr-energy.md#reusing-the-same-test-set-in-many-disjoint-blocks). Take X=2HK,2HK²,… up to (κ²n/32)³. For sufficiently large H there are L comparable to log H such endpoints, since n is comparable to H^(2/3). The corresponding disjoint T=A∩(X/K,X] have m=|T|≥κX^(1/3). Let P consist of sums of two distinct elements of T. Write r_P(h) for the number of ordered (p,q) in P² with p−q=h.

The off-diagonal additive-energy estimate **before discarding multiplicity** gives, for each block,
$$\sum_{h\ne0}r_B(h)\frac{r_P(h)}m\ge\gamma n^2,\qquad\gamma=\kappa^3/128.$$
Indeed |P|≥m²/4, |P+B|≤4X and n≥32X/m²; Cauchy–Schwarz on P+B, followed by subtraction of the diagonal, gives the displayed bound. For h≠0, r_P(h)/m≤1 by the B₃ cap proved in the [local note](bohr-energy.md#an-unconditional-local-energy-bound).

Sum over the L blocks and retain only positive h by symmetry, costing a factor two. Write h=(a′+b′)−(a+b). Discard a=a′ or b=b′. Before restriction to B² these coincidences account for at most (su)²(1/s+1/u) ordered pairs, negligible compared with n². The remaining weight is ≥γLn²/4 for large H. Since each block weight is at most one, a positive proportion of all n² ordered pairs has total weight ≫L, and each such pair has r_P(h)≫m on ≫L blocks. Explicitly a sum ≥cLn² gives at least cn²/2 pairs of weight ≥cL/2, each with at least cL/4 blocks of weight ≥c/4.

For these labels h is already a proper difference of four distinct small elements, so h∉D by triple uniqueness. Every representation counted in a successful block is proper for the same reason (a cancellation would put h in D). In different representations the positive pairs are disjoint and the negative pairs are disjoint by the B₃ cap and its sign reversal. Each vertex therefore occurs in at most two representations. Greedily taking one quadruple removes at most five, including itself, giving the stated disjoint subfamily.

## Counting targets rather than four-label tuples

Set y=a′+b′−b=a+h; then 1≤y≤2H since a′>b. A collision of two such signed triples gives {a′,b′,c}={a″,c′,b} in the obvious notation for the second triple a″+c′−c. The entry in S is unique and b′≠b, so all three labels agree. Thus there are at most s u(u−1) possible y, and for each y at most s choices for the remaining tag. The preceding count gives ≫s²u² successful (y,a). By averaging, ≫s u² distinct y have ≫s successful tags each. As s u² is comparable to H, deleting y∈D costs only Oδ(H^(2/3)) targets. This proves the theorem.

## The collision that is actually controlled

For any fixed y and one block one has the exact capacity bound
$$\sum_{a\in S} r_P(y-a)\le |P|.$$
Indeed y+q=a+p, and for a specified q in P the small tag a and positive pair p are uniquely determined by the B₃ property and disjointness of S and T. For the successful y, averaging its tag–block incidences in the opposite order gives ≫log H blocks with ≫s successful tags simultaneously, hence a lower bound ≫s m for the left side there. The upper bound is m(m−1)/2. Since m≳s on these blocks, the two bounds are compatible. The argument neither forces the same negative pair q to be reused nor proves a density decrement. Equal values y with different q cannot simply be cancelled as three-term collisions. [Erdős problem 41](https://www.erdosproblems.com/41) remains open.

This is a refinement of the local four-term argument using standard restricted sumset energy and the B₃ assumption. Priority for this incidence formulation has not been established. The finite script checks label uniqueness, the capacity inequality and nonempty tagged hits on a genuine B₃ set. It does not verify the asymptotic theorem numerically or formalize the proof.
