# The same old differences in every block from H to H²

Suppose A is an infinite B₃ set with A(x) ≥ δ x^(1/3) for all sufficiently large x. Fix 0<ε<1/3. There is an integer K=K(δ,ε) such that **for every sufficiently large integer H** one can partition (H,H²] into consecutive windows with successive endpoint ratios in [K,K²], find a set F_H ⊂ A∩[1,H] with

$$|F_H|\ge \delta H^{1/3-\varepsilon},$$

and choose **one integer output rᵢ per window** such that for every b∈F_H and every window i,

$$r_i=b+a_{i,b}+v_{i,b}+w_{i,b}.$$

All three outer elements lie in window i, a in its lower half by rank and v<w in its upper half. In each row the triples for distinct tags have disjoint supports. Across different rows their supports are disjoint by construction.

Thus there are at least binom(|F_H|,2) distinct positive old differences, each represented as the difference of two disjoint outer triple sums in **every single row**. The number of rows is asymptotic to log(H)/log(K). No rows are omitted. F_H can change with H. The theorem makes no assertion of syndetic returns for any prescribed old difference on the infinite tail.

## A uniform density bound independent of the chosen window ratio

Without loss of generality decrease δ to at most 1 in the estimates below (alternatively use the original δ, which is at most 18^(1/3)). For endpoints L<X with X/L≥K the elementary bound A(L)≤18^(1/3)L^(1/3) shows

$$m=A(X)-A(L)\ge(\delta-18^{1/3}K^{-1/3})X^{1/3}\ge(\delta/2)X^{1/3}$$

once K is large enough. Split these m elements into S,T in increasing order with |S|=floor(m/2). The set Z=S+{v+w:v<w in T} has exactly |S|binom(|T|,2) elements by B₃. For sufficiently large m this is at least m³/64. For every old b≤H, all of b+Z lies in I=[1,floor(4X)]∩ℤ. Hence the success probability for an output uniform on I is

$$\rho_i=|Z|/|I|\ge\rho_0=\delta^3/2048.$$

This lower bound involves δ alone. In particular enlarging K to reduce the number of rows does not dilute ρ₀. The original δ can be retained throughout since the triple-count upper bound gives ρ₀<1.

## Multiplying output choices, not independence assumptions about A

Take J=floor(log(H)/log(K)) and endpoints xᵢ=H·H^(i/J) for i=0,…,J. For large H the common step is between K and K², and xⱼ at j=J is exactly H². In the J deterministic windows choose independent uniform integers rᵢ in their output intervals Iᵢ. For every fixed old b its survival probability in all rows is exactly the product of the ρᵢ. Consequently

$$\mathbb E\,\#\{b\in A\cap[1,H]: r_i-b\in Z_i\ \forall i\}
=A(H)\prod_{i=1}^J\rho_i
\ge A(H) H^{-\log(1/\rho_0)/\log K}.$$

No independence between old elements, or between the arithmetic structures of the windows, is invoked. Choose K also to satisfy log(1/ρ₀)/log K ≤ ε. Some deterministic output vector meets the expectation. Equal outputs for different b in one row cannot reuse an outer element: cancellation would leave an equality of triple sums with different unique old elements. Finally A is Sidon by padding, so the positive differences of the surviving tags are distinct. In particular one gets ≫H^(2/3−2ε) *common* differences, rather than a different list in each window.

For a shorter tag range A∩[1,H^θ] with 0<θ≤1 the identical calculation gives ≥δH^(θ/3−ε) common tags (choose ε<θ/3). Their differences are ≤H^θ even in the outermost window near H².

## A tradeoff if several outputs per row are permitted

With a fixed K large enough for the density bound, sample t independent outputs in each row and call a tag covered when it hits at least one of the t there. Its probability of missing any row is at most J(1−ρ₀)^t by the union bound. For t=ceil(log(2J)/ρ₀), some choice covers at least half the old tags in **every row simultaneously** (the same half throughout). This costs Oδ(log log H) outputs per row; it does not assign a single common output to that half. With t=1 the previous theorem gives a single common output at the cost of a power loss in the number of tags and a larger fixed K.

## Scope

The finite product argument applies whenever every row has the stated density, without any asymptotic hypothesis. The positive lower limit ensures those row-density bounds on every large starting interval; a positive upper limit alone does not guarantee them. The [Wang–Yang constructions](https://arxiv.org/abs/2611.01871) have prescribed positive upper limit and zero lower limit. Their examples with large interblock gaps illustrate the difference in quantifiers. A property that distinguishes a hypothetical counterexample from these examples is not a contradiction: the B₃ property permits many disjoint four-element representations of one integer. In particular a successful row only forces |F_H|≤min(|S|,floor(|T|/2)), and this capacity can already be of order H^(1/3) or larger in the first window. Whether the same tags in all rows force further collisions between different outputs remains open. [Erdős problem 41](https://www.erdosproblems.com/41) is unresolved.

The [earlier fixed-tag result](fixed-tags.md) kept old labels permanent along an extracted sequence. Here the windows are contiguous and the common pool grows polynomially, but the pool is reselected at each H. The averaging principle is elementary; priority for this formulation is unverified. The companion finite program counts joint output vectors by their tag masks in three disjoint windows of an integer B₃ example and checks the product identity exactly. It is not a proof-assistant formalization.
