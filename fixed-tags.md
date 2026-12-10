# Fixed old elements and common outputs in distant windows

Let A be an infinite B₃ set (all unordered triple sums with repetitions are distinct). Write its elements in increasing order. Suppose only that limsup A(x)/x^(1/3)>0. There are K>1, a sequence of pairwise disjoint windows (Hⱼ,KHⱼ] tending to infinity, and a **single** subset B of A of positive upper relative density in that enumeration with the following property.

For every finite nonempty F⊂B there is c(F)>0 such that, for **every sufficiently large j on this same sequence**, at least c(F)Hⱼ integer outputs r have simultaneous representations
$$r=b+a_b+v_b+w_b\qquad (b\in F).$$
Here a_b is chosen from the lower half Sⱼ of the window's A-elements and v_b<w_b from the upper half Tⱼ. For a fixed r the three outer elements are uniquely determined by b, and the triples for different b are pairwise disjoint. Thus even arbitrarily many *fixed* old elements can participate in the same outputs, repeatedly and at positive output frequency for each finite pattern. The number c(F) and the threshold for j may depend on F.

## The count in one window

Fix an integer K and a window (H,KH] with at least κ H^(1/3) elements. Split them into ordered halves S,T of sizes s,m (discard at most one middle point). Set P={v+w:v<w in T}, Z=S+P. Every z in Z has a unique such decomposition. Hence |Z|=s binom(m,2)≥c H for sufficiently large H, with c>0 depending on κ. Write I=[1,(3K+1)H]∩ℤ and ρ=|Z|/|I|. This ratio is bounded below by a constant ρ₀>0 depending only on K and κ.

For any nonempty set V of old elements in [1,H], all translates b+Z for b in V lie in I. The exact average of the number of hits per output is ρ|V|. Thus at least ρ|I|/2 outputs have at least ρ|V|/2 hits. For a fixed output, two different old tags cannot reuse an outer element. If they did, cancelling it would leave an equality of triple sums; the two remaining multisets have different unique old elements. This gives the row cap min(|V|,s,floor(m/2)) and, in particular,
$$ |V|\,|Z|\le |I|\min\{|V|,s,\lfloor m/2\rfloor\}. $$
There is no assumption on the Fourier behavior or on the distribution of V inside [1,H]. Under positive critical *lower* density, K and κ can be chosen to make this count work for every sufficiently large integer H: apply the upper triple count A(H)≤18^(1/3)H^(1/3) and the hypothesized lower bound at KH. The identities of the popular outputs may change with the window.

## Keeping the old tags fixed

Positive critical *upper* density suffices to find arbitrarily large windows with the preceding lower count. Take arbitrarily large x with A(x)≥δ x^(1/3), take an integer K large enough to make 18^(1/3)K^(-1/3)<δ/2, and use H=ceil(x/K). The endpoint KH≥x and rounding costs o(x^(1/3)). Pass to disjoint windows.

In window j sample r uniformly from Iⱼ. Record a zero-one coordinate for every b∈A according as r−b belongs to Zⱼ. For any fixed b the probability is |Zⱼ|/|Iⱼ|≥ρ₀ once Hⱼ≥b. Pass to a subsequence along which all finite pattern probabilities converge. This is weak compactness of probabilities on the compact metrizable space {0,1}^A, or equivalently diagonal extraction of consistent finite distributions. Call the limit P. Every coordinate has marginal at least ρ₀.

For a P-sample, take its occupied coordinates as a subset B. The expected limsup of its fractions among the first n coordinates is at least ρ₀ by reverse Fatou for bounded variables. Hence there are samples with upper relative density at least ρ₀/2. Almost every sample avoids all zero-probability finite cylinders simultaneously because there are only countably many cylinders. Choose a sample with both properties. For every finite F⊂B the event of containing F has strictly positive P-probability. Along the **one already chosen subsequence**, its probabilities in the windows converge to that value. Multiplying by |Iⱼ| proves the output lower bound. No separate scale subsequence for each finite F is used.

In particular, for any different b,b′∈B, the fixed difference b′−b is the difference of two disjoint outer triple sums in ≫_{b,b′}Hⱼ ways for all sufficiently large j. Among these one can even choose ≫_{b,b′}Hⱼ^(1/3) solutions with mutually disjoint six-element supports: a specified outer vertex occurs in O((s+m)²) candidate triples on either side, and once one triple is known its output and the other triple are determined. Greedy removal of intersecting supports therefore costs O((s+m)²) outputs per choice. The elementary upper count gives s+m=O_K(Hⱼ^(1/3)).

## What condition would distinguish a counterexample?

[Wang and Yang, arXiv:2611.01871v2](https://arxiv.org/abs/2611.01871) give infinite B₃ sets with prescribed positive normalized upper limit (up to 3^(-2/3)) and zero normalized lower limit. The theorem above applies to those actual integer sets. Consequently persistent reuse of the same old labels along an extracted sequence, even with positive upper relative tag density, linear many outputs and disjoint outer supports, is compatible with lower limit zero. This does not settle whether the stronger all-window condition is possible with positive lower density. In the all-window count, the average ρ|V| need not exceed the row cap. No argument here bounds the gaps between joint successes of a fixed F. [Erdős problem 41](https://www.erdosproblems.com/41) remains open.

The proof uses elementary density intersection and the B₃ cancellation rule. Priority for this formulation has not been established. The finite script checks representation uniqueness, the exact column total, disjointness at common outputs and the row cap; it does not test the compactness argument or formalize the infinite proof.
