# Target overlaps and constants in a single comparable window

Consider disjoint blocks U,S,T of a B₃ set, with U<S in [1,H] (every element of U below every element of S) and T in (H,CH] for fixed C. Assume u=|U|, s=|S| and m=|T| are all comparable to H^(1/3), with fixed comparison constants. These are finite local hypotheses. Positive critical lower density supplies such blocks for a sufficiently large fixed C, by taking U,S as the lower and upper halves below H. It need not supply the particular window (H,2H].

Write P={v+w:v,w in T, v<w}, M=m(m−1)/2 and Y={a′+b′−b:a′ in S, b′≠b in U}. A target y determines the three labels uniquely. Its load L(y) counts q in P for which y+q=a+p with a in S and p in P. Each q determines at most one (a,p) by B₃ uniqueness. Let Q(y) be this set of q. We give the exact row bound, a simultaneous overlap theorem, and an explicit finite family illustrating their compatibility.

## One factor of two already disappears

For each y in Y,
$$L(y)\le\min\left\{M,(s-1)\lfloor m/2\rfloor\right\}.$$
At a=a′ one has y−a=b′−b, which cannot be in P−P: a cancelling representation would use those same unique endpoints inside T; a proper four-term difference cannot be a difference of two A-elements. At every other a, y−a is a proper four-term difference in the small blocks. Any representation inside T is then proper, and the positive pairs from distinct representations are mutually disjoint. This gives at most floor(m/2) hits per tag. In particular s m/M near one does not mean that a single target is close to saturating M. The lower bound from local energy also has a density-dependent constant.

## Common negative pairs for many different targets

Use only edges with y outside A−A and y>a. Even after this restriction there are ≫HM edges (y,q). To see this apply the [tagged energy argument](tagged-incidence.md) to the single block T, with B=S+U, n=su. More explicitly the off-diagonal energy of P+B is at least M²n²/|P+B|−Mn ≫ m n², since |P+B|=O_C(H) and M n/H tends to infinity. Half comes from positive differences. Label coincidences a=a′ or b=b′ cost O(m n²(1/s+1/u)) by the off-diagonal multiplicity bound. Every remaining witness gives a different (y,q) because y determines (a′,b′,b) and y+q determines (a,p). To discard y in A−A costs O(H^(2/3) M) edges, by the short-difference argument in the tagged note: it needs only A(2H)≫H^(1/3) and the universal triple-count upper bound. Thus the lower bound follows from m n² comparable to HM. It also holds if the B test is restricted to the largest cell of a fixed rank and radius Bohr partition, with constants depending on the partition.

There exist k≫log H targets with pairwise disjoint three-element supports, sharing ≫H^(1/6) negative pairs q whose two-element supports in T are also pairwise disjoint. The bounds are asymptotic; their constants can be small.

Indeed, ≫M columns q have at least ηH neighbors for a fixed η>0. Any single small element occurs in O(H^(2/3)) target triples. When choosing an ordered tuple of k=O(log H) targets from one such neighborhood, avoiding all previously used elements thus leaves at least ηH/2 choices at each step for sufficiently large H. There are at most (2H)^k ordered target tuples overall. Double counting gives a tuple with ≫M(η/4)^k common columns. Decrease η if necessary and take k=floor(log M/(4 log(4/η))); the common neighborhood has size ≫M^(3/4). Viewing its columns as edges on m elements, a greedy matching loses at most 2m edges per choice and retains ≫m^(1/2) disjoint columns. These choices enforce disjointness on the target and column axes; they do not impose disjointness of the output pairs p across cells of the incidence array. At fixed q, distinct y necessarily produce different sums y+q, so this forced intersection does not violate uniqueness.

## Overlapping grids and their capacity

Let Tᵢ be arbitrary subsets of a common T, with restricted pair-sum sets Pᵢ and nonnegative weights wᵢ. For fixed y and q∈Q(y) write p(y,q) for its unique positive pair sum. The exact repeated count is
$$
\sum_i w_i L_i(y)
=\sum_{q\in Q(y)}\sum_{i:q,\ p(y,q)\in P_i}w_i
\le\sum_{q\in Q(y)}\sum_{i:q\in P_i}w_i.
$$
Thus if a summed argument keeps the original unit capacity of each q, it must account for its multiplicity in the grid; weights with column coverage at most one suffice. Raw addition of overlapping-window lower bounds against the single original capacity does not justify a contradiction. This observation does not exclude arguments using extra information about which p accompanies q.

## A finite family exactly in the proposed constant window

Use primes p congruent to 2 modulo 3 tending to infinity, let B=3p, and take
$$A_p=\{t+B(t^2\bmod p)+B^2(t^3\bmod p):1\le t<p\}.$$
The [power-sum digit proof](modular-blocks.md#finite-residues-with-unique-triple-sums) proves B₃ including repetitions. Cubing permutes the nonzero residues modulo p, so each high-digit interval [jB²,(j+1)B²), 1≤j<p, has exactly one point. Counts on any subinterval of [0,pB²] therefore differ from interval length divided by B² by O(1), uniformly in the subinterval endpoints.

Set H=floor(pB²/4). Use the equally sized lower and upper halves below H, discarding at most one middle point, and T=Aₚ∩(H,2H]. Then s=u=p/8+O(1), m=p/4+O(1). Consequently
$$\frac{s m}{\binom m2}\longrightarrow1,\qquad
\max_{y\in Y}\frac{L(y)}{\binom m2}\le\frac12+o(1).$$
These actual finite B₃ sets have the common neighborhoods above, even with the disjointness conditions. They also permit arbitrary finer overlapping grids. Thus the candidate scale balance, target overlap and dense local counts in this one annulus coexist with exact uniqueness. The examples do not satisfy a uniform lower-density hypothesis at all smaller scales; for instance they have no elements below B². No density decrement for infinite sets is proved here. [Erdős problem 41](https://www.erdosproblems.com/41) remains open.

The companion script computes all row loads, selected column degrees and two-target common-neighbor counts for three finite examples and checks multiplicity accounting for two overlapping subblocks. The asymptotic argument is not proof-assistant formalized. Priority for the overlap formulation has not been established.
