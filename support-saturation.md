# When nearly every original old difference persists

Write D(F) for the positive differences of F. In an outer window T split the elements by rank into equal lower and upper halves S,U (we use even sizes). Let Z consist of sums of one point of S and two distinct points of U. On windows indexed by i, let R be the intersection of the supports Zᵢ−Zᵢ. This is the unweighted support, not a lower level set of normalized representation multiplicity.

**Construction.** There is one infinite integer B₃ set A and arbitrarily large powers of two H with the following properties. Take the **entire** old pool F=A∩[1,H] and all dyadic windows (2ⁱH,2ⁱ⁺¹H] up to H². Then

$$ |F|\gg H^{1/3}/(\log H)^3,\qquad
 |D(F)\cap R|/\binom{|F|}{2}\longrightarrow1.$$

In fact there is F₀⊂F with |F₀|/|F|→1 and one output rᵢ per window such that rᵢ−b∈Zᵢ for **every** b∈F₀ simultaneously. Each row attains its disjoint-support capacity for this one output. For each fixed high order k, a proportion tending to one of all k-subsets of F consequently have a common output in every row. The scheme uses an actual growing integer set, with no thinning of the old pool when measuring the ratios.

The construction has zero normalized lower density and its last windows are sparse. It rules out a fixed upper fraction γ<1 under just B₃, a near-critical old exponent, and consecutive nonempty windows. It does **not** rule out such an upper fraction under uniform critical lower counts in every window. On any fixed finite number J of comparable windows the finite construction below can have all counts at the critical order; the constants in that statement depend on J.

## A field array of four-sum identities

Use a prime p≡1 mod 4 and a primitive fourth root ω modulo p. For J distinct centers cᵢ take the identity map and the three affine maps per row
$$t\longmapsto c_i+\omega^k(t-c_i),\qquad k=1,2,3.$$
There are L=1+3J different maps: for a fixed nonidentity slope, different centers give different intercepts. Exclude the at most binom(L,2) parameters at which two maps agree. Greedily select base parameters so that their L images never repeat across selected parameters. Each choice forbids at most L² parameters since every map is invertible. For p sufficiently large compared to L² we may take f=floor(p/(4L²)) base parameters. Keep another Jf unused parameters for padding, one group of f per row; Lf+Jf<p.

Encode a parameter x by three nonnegative low digits initially given by the standard residues of x,x²,x³ modulo p. In each row i and for each base parameter t, the sums of the l-th digits over t and its three row partners are congruent to 4cᵢˡ modulo p for l=1,2,3. This follows by expanding the l-th powers around cᵢ and summing powers of the four fourth roots of unity. Fix the desired integer digit total to be 4p+(4cᵢˡ mod p). Add the required nonnegative multiple of p to that digit of the **first partner**. Its parameter occurs in no other quartet except as part of this one prescribed row relation, so edits do not conflict. The old parameters are never edited. Each resulting digit is less than 6p.

Use a power-of-two base B with 20p≤B<40p and encode the digits in positions 1,B,B². Arbitrary nonnegative multiples of B³ may now be added separately. The resulting set is B₃: three digits never carry, equality of integer triple sums gives the same first three power sums modulo p, and Newton's identities recover the multiset of the three parameters. Each parameter identifies just one point. This uses the standard power-sum encoding from the [earlier construction](modular-blocks.md); the four-root orbits and the integer digit corrections arrange the common outputs.

## Placing the old pool and the outer rows

Put H₀=8B³. Give every base parameter the high part H₀/2. In row i, indexed from zero, assign high parts 2ⁱH₀ plus 0, 2B³, 3B³ respectively to the three partners, and 2ⁱH₀+B³ to each padding point. After a common positive offset less than one base unit in the rescaled construction below, the 4f row points lie strictly inside their dyadic window. The lower half consists of the first partners and the padding; the upper half consists of the second and third partners. In a row the integer sum of a base point and its three partners is independent of the base parameter: the high parts are fixed and all three low-digit totals were fixed. The row therefore supports one output for every old base tag. Its upper half has 2f vertices, exactly enough for the f disjoint upper pairs.

For J fixed the same layout (with e.g. a common integer offset after scaling by two) gives finite examples with f comparable to p and H comparable to p³. Thus the full original pool can have fraction exactly one in R even in several consecutive windows whose individual counts are critical. This does not give constants uniform in J.

## A single infinite set

Suppose previous stages lie in [1,U], including their previously tested windows in this bound. Set r=4U+1 and take a power of two D>3r+3U. Map all fresh encoded points n to r+Dn. At this stage set H=DH₀ and J=log₂ H, so all dyadic windows to H² are included. Once D is fixed we may choose p≡1 mod 4 arbitrarily large; J=O(log p+log D). In particular arrange D^(1/3)≤log p, f arbitrarily large compared to the old cardinality (say by a factor of the stage index), and H/2>U. The procedure starts with any fixed finite nonempty B₃ seed.

The union is B₃. Modulo D a triple with k fresh terms has residue in [kr,kr+3U] for k=0,1,2,3. These intervals are disjoint and below D, so equality fixes k and the old integer sum. The old multisets agree by padding to length three; subtract and use the fresh B₃ property with equal lengths. All new base points are between H/2 and H and all fresh row points in their assigned windows. At the next stage include H² in U, so later points never change these observations.

At a stage the original old pool consists exactly of the previous set and the f base tags, while each outer block consists of exactly 4f points. Positive differences have unique endpoints, so coverage is at least binom(f,2)/binom(|F|,2)→1. The parameter choices give f≫H^(1/3)/(log H)³. At H² the total count is O(f log H), hence o((H²)^(1/3)). The late-block density loss is real: the construction does not realize an Erdős counterexample or resolve [problem 41](https://www.erdosproblems.com/41).

## An upper spectral constraint in the original set

For any original reservoir and blocks, use the uniform independent output coordinates rᵢ of the [joint-capacity note](joint-capacity.md). Allow a different hard participation pool Fᵢ per row. Let Eₐ be the event of hitting a+Zᵢ in all rows in which a participates; πₐ=P(Eₐ)>0. Put
$$M_{ab}=P(E_a\cap E_b)/\sqrt{\pi_a\pi_b}.$$
This is the diagonally normalized second moment matrix with diagonal one. For each realized output vector let S* be the set of hit labels. In every row at most Cᵢ=min(|Sᵢ|,floor(|Uᵢ|/2)) participating labels can hit, since different old tags cannot reuse any outer vertex without colliding after cancellation. For any positive tag prices hₐ define
$$ L(h)=\max\{\sum_{a\in W} h_a: W\subseteq V,\ |W\cap F_i|\le C_i\ \forall i\}. $$
Then
$$ M\preceq L(h)\,\operatorname{diag}(1/h_a). $$
Indeed apply weighted Cauchy–Schwarz to ∑ over a∈S* of uₐ/√πₐ and take expectations. With unit prices the top eigenvalue is at most L(1); since the trace is |V|, the participation ratio (tr M)²/tr(M²) is at least |V|/L(1). This is a bound on weighted joint occupancy; it does not turn small positive entries into zeros.

For common participation write P(Q) for the probability that all tags of a fixed subset Q hit. When P(Q)>0 one has the conditional capacity
$$\sum_{b\notin Q}P(Q\cup\{b\})\le(\min_i C_i-|Q|)P(Q).$$
Multiply the number of additional hits by the indicator of the event for Q and average. Taking |Q|=3 specifically bounds extensions of a coherent Schur triangle to a fourth tag. The constructed array realizes a full old-tag output of order f in every row, showing why merely raising the order or testing nonempty support cannot force a uniqueness contradiction. It makes no assertion that this output is frequent. An upper bound using uniform density of the *entire sequence* of blocks, or a sharper threshold on multiplicity, remains missing.

The finite program checks the array by exact triple-sum enumeration, validates the fixed common outputs and the full-pool support, and checks the spectral and conditional-capacity bounds on a finite incidence distribution. No infinite argument is proof-assistant formalized. Priority for the construction and the application is unverified.
