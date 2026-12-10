# Persistent negative phases in an actual infinite integer B₃ set

Fix any function g(x) tending to infinity (as slowly as desired), any probability η compactly supported in (1,2), and any sequence of distinct odd primes qᵢ. There is one infinite B₃ set A and scales Xⱼ→∞ with the following properties.

1. For every i, all but finitely many elements of A are congruent to (qᵢ−1)/2 modulo qᵢ. Thus the mean cosine at the fixed frequency 1/qᵢ tends to −cos(π/qᵢ) over growing initial segments of A.
2. A(t)=o(t^(1/3)), yet A(3Xⱼ) ≥ (3Xⱼ)^(1/3)/g(3Xⱼ) for every j.
3. The probability measure giving equal mass to the rescaled points of A in (Xⱼ,2Xⱼ) converges weakly to η. Moreover for any prescribed sequence of frequencies Nᵢ and tolerances eⱼ↓0 the first j Fourier coefficients at N₁,…,Nⱼ can be matched to η within eⱼ at stage j.

Property 1 concerns fixed rational frequencies of the integers. Property 3 concerns frequencies Nᵢ/Xⱼ of the integers and the empirical probability in a chosen shell. The two conclusions hold simultaneously; these are different observations. At the critical normalization Xⱼ^(-1/3) the shell measures tend to zero.

## Finite residues with unique triple sums

For a prime p>3 put B=3p, L=B³, and for 0≤t<p let
$$b(t)=t+B(t^2\bmod p)+B^2(t^3\bmod p).$$
The residues b(t) form a B₃ set modulo L. Three such numbers sum without any carry in base B, including overflow beyond the third digit. Equal residues therefore give equal sums of each coordinate. Modulo p these are the first three power sums of the parameters. Newton's identities recover the three elementary symmetric polynomials since 2 and 3 are invertible. The monic cubic recovers the multiset, including repetitions. This is the standard finite-field power-sum construction encoded in integer digits; the size is p and the modulus is 27p³.

## Inserting the next block

Suppose the old finite B₃ set lies in [1,U] (take U≥1, also larger than three times the preceding scale). Write Q for the product of the first j prescribed primes. By the Chinese remainder theorem choose r>3U in their prescribed classes and choose D a multiple of Q exceeding 3r+3U. Choose a positive integer M and a prime p as above. Assign to each parameter t an integer c(t) in [M,2M). Form the new points

$$n(t)=r+D\,[b(t)+L c(t)],\qquad X=DLM.$$

All new points belong to (X,2X): indeed b(t)≤L−1 and r<D. Choose p sufficiently large that X>3U. All new points meet the prescribed j congruences.

The union remains B₃. Reducing a putative collision modulo D, a triple with k new points has residue in [kr,kr+3U], for k=0,1,2,3. These intervals are disjoint and below D, so k and then the integer sum of the old points match. Old multisets match by the old B₃ condition (pad shorter sums of equal length by identical points; an empty old set causes no ambiguity). Subtracting old terms and dividing the remaining equality after subtracting kr by D gives equality of the sums of b(t) modulo L. For equal lengths k≤3 the modular B₃ property again applies by padding. Each residue identifies a single new point, irrespective of its assigned c(t). Induction shows uniqueness across all blocks, since any collision occurs at a finite stage.

## Choosing the macroscopic distribution and the rate

Partition [1,2) into M cells of length 1/M. Choose integers counting the p parameters assigned to these cells by rounding p times their η-masses, distributing the remainder, with each error at most one. If the cell is indexed by c in [M,2M), every assigned n(t)/X lies inside that cell. For any test of supremum norm ≤1 with modulus of continuity ω, its integral differs from the target by at most ω(1/M)+M/p. First make M large enough to match the desired j exponential tests with room to spare, also taking M→∞. Then choose p arbitrarily large so M/p tends to zero and is small enough to finish the finite tests. This proves both convergence assertions.

Since (3X)^(1/3)=(81DM)^(1/3)p, choose p still larger if necessary so g(3X)≥(81DM)^(1/3). The scale contains all p new points. Subsequent blocks can be taken above 3X. For each fixed j, eventually A lies in a single class modulo Q. After subtracting its residue and dividing by Q the tail is B₃. The elementary three-sum count on an interval of length t/Q gives limsup A(t)/t^(1/3) ≤ (18/Q)^(1/3). Take j→∞ to get little-o. This explains exactly which density assumption the construction sacrifices.

## A necessary modular bound at positive critical density

For every finite nonempty B₃ subset of [1,T] of size m, let π be its empirical residue probability modulo q. Every integer in [3,3T] has at most six ordered representations. Thus
$$\|\pi^{*3}\|_\infty\le 6\lceil 3T/q\rceil/m^3,\qquad
\sum_{h\bmod q}|\widehat\pi(h)|^6\le 6q\lceil 3T/q\rceil/m^3.$$
Here the transform uses the unnormalized sum of probability masses; Parseval and total mass one give the second inequality. For any set S of residue classes we also have
$$\pi(S)^3\le |S+S+S|\,6\lceil 3T/q\rceil/m^3.$$
These estimates have no assumptions on the frequency phases. At a sequence of scales with m≥δT^(1/3), any finite list of distinct fixed rational frequencies modulo one uses a single common denominator q. The sum of sixth powers over that list has limsup at most 18/δ³. Consequently persistent negative biases bounded away from zero at infinitely many distinct fixed rational frequencies are impossible at positive normalized upper density if the biases hold along the same dense scales. This argument does not rule out biases of sizes aᵢ with ∑aᵢ⁶ finite, including the amplitudes in the [sparse-product model](no-tags.md). There is also a direct moving-grid version. At any integer scale X take the shell sample in (X,2X), m its cardinality, and q=X. Its sums lie in (3X,6X), with at most three integers in each residue class, giving ∑ over h mod X of |π̂(h)|⁶ ≤ 18X/m³. Thus the same constant 18/δ³ controls even moving frequencies Nᵢ/X of distinct residues when m≥δX^(1/3). For Nᵢ integral this directly tests the scaled frequency convention of the sparse-product construction. The exact finite bound becomes weaker if an unrelated denominator is much larger than T.

The construction and the obstruction delimit what discrete uniqueness and these modular tests prove. They do not settle whether an actual B₃ set of positive critical lower density can sustain the weak, moving-frequency bias in the preceding note. [Erdős problem 41](https://www.erdosproblems.com/41) remains open. For a different infinite extension problem, constructions with positive normalized upper limit and zero lower limit are reported in [arXiv:2611.01871](https://arxiv.org/abs/2611.01871). Priority for the simultaneous congruence, approximation and rate formulation here has not been established.

The companion script exhaustively checks repeated-element triple sums in a multiblock example, the modular construction, and the residue-count bounds with integer arithmetic. The infinite induction and asymptotic assertions are ordinary mathematical proofs without proof-assistant formalization.
