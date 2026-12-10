# Fourier restrictions on every scaling limit of a B₃ set

Let ν be any vague limit on (0,∞) of the measures R^(-1/3) ∑ δ_(a/R) from a fixed B₃ set, along real R tending to infinity. No lower bound on the counting function and no averaging over scales are needed. For any compact K in the positive half-line let σ be the restriction of ν to K. Write λ for Lebesgue measure and σ̃ for reflection.

## Two convolution bounds

$$\sigma*\sigma*\sigma\le6\lambda,\qquad
\sigma*\sigma*\widetilde\sigma\le2\lambda.$$

To pass to the limit without assumptions on the boundary of K, first weight each point by a continuous compactly supported cutoff between zero and one equal to one on K. The resulting finite measures and their triple convolutions converge weakly. Each ordered triple has mass at most 1/R. An interval of length h accommodates at most Rh+1 grid sums; each integer sum has at most six ordered representations.

For the signed sum a+b−c discard triples with c in {a,b}. There are at most 2m² of these for m points in the cutoff support. Triple-sum counting gives m=O(R^(1/3)), so their total mass vanishes. Among the remaining triples a collision forces {a,b,c′}={a′,b′,c}. Since c differs from both a and b, one has c=c′, followed by equality of the unordered positive pair. Thus the signed multiplicity is at most two. Testing on open intervals in the limit proves both bounds, then restriction to K preserves domination.

The convolution densities are integrable, bounded and compactly supported. By Plancherel and the Riemann–Lebesgue lemma,

$$\int_{\mathbb R}|\widehat\sigma(\xi)|^6\,d\xi<\infty,
\qquad \widehat\sigma(\xi)\longrightarrow0.$$

The second assertion follows by applying the lemma to the triple convolution and taking absolute cube roots. No polynomial rate follows from this argument. Periodizing the compactly supported density of σ*σ*σ to the unit circle gives a bounded density, so Parseval also gives ∑ over integers k of |σ̂(k)|⁶ finite. The same reasoning works after any fixed nonzero affine change of coordinates, with the density bounds rescaled.

## Equidistribution against every fixed sequence of distinct integers

For every fixed sequence of distinct integers n_j, for σ-almost every x the numbers n_j x are uniformly distributed modulo one. The exceptional set may depend on the sequence. This applies the classical mean-square route to [Weyl's criterion](https://www.renyi.hu/~p_erdos/1963-13.pdf).

Fix a nonzero integer h. For the first N indices let r(t) count ordered pairs with h(n_i−n_j)=t. Its sum is N² and its maximum is at most N. Hölder gives

$$\int\left|N^{-1}\sum_{j=1}^N e^{2\pi ihn_jx}\right|^2d\sigma(x)
\le N^{-2}\|\widehat\sigma\|_{\ell^6}\|r\|_{\ell^{6/5}}
\le \|\widehat\sigma\|_{\ell^6}N^{-1/6}.$$

At N=j⁷ the bounds are summable. The Weyl averages thus tend to zero almost everywhere along that subsequence, and the ratio of consecutive sample lengths tends to one, giving convergence at every N by boundedness of the summands. Intersect over the countably many h. Taking n_j=bʲ for each integer base b≥2 shows that almost every point is normal in every integer base. Compact exhaustion gives the same null-set assertion for ν.

Consequently each fixed affine image of a fixed missing-digit set in an integer base has ν-measure zero. Apply the result after the inverse affine map to each compact restriction. Points with an allowed-digit expansion cannot be normal in that base (the countably many ambiguous endpoints are also nonnormal). In particular this rules out every choice of five allowed digits out of eight, even as a positive-mass component of just one subsequential limit. The criterion is unrelated to the numerical value of the dimension and also excludes many digit sets of dimension arbitrarily close to one.

## The signed overlap still needed

Consider the shell event from the [stationary-law proof](stationary.md): x<y<z, y in a bounded geometric shell J, and 0<z−y−x<ε. For ε≤1 all coordinates are bounded above; the lower endpoint x=0 is handled by increasing compact truncations. The signed convolution bound, with the same universal constant under truncation, gives mass at most 2ε. It gives no positive lower bound. Indeed one compact piece supported on [1,1.1] has its signed sums a+b−c in [0.9,1.2], entirely away from zero, regardless of how smooth it is. That example explains why information relating different pieces is needed; it is not a model of a dense B₃ set. The [endpoint energy estimate](energy.md) controls weighted Fourier square mass for localized measures under its hypotheses, whereas the signed overlap depends on the relative phases of transforms from different regions. Neither the argument above nor that energy estimate establishes a positive density at zero for the mixed projection. [Problem 41](https://www.erdosproblems.com/41) remains open.

The conclusions use standard Fourier analysis and uniform-distribution arguments. Priority for this application to B₃ limits has not been established. The companion program checks finite representation bounds, the exceptional signed triples, and the elementary difference multiplicity used in the mean-square estimate. No measure-theoretic or Fourier step has been proof-assistant formalized.
