from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from verify_modular_blocks import digits, unique_triples


def outputs(tags,z):
    positions = range(min(tags)+min(z),max(tags)+max(z)+1)
    occupied = {a+y for a in tags for y in z}
    hist = Counter(tuple(int(r-a in z) for a in tags) for r in occupied)
    hist[(0,)*len(tags)] += len(positions)-len(occupied)
    return [(mask,Q(count,len(positions))) for mask,count in hist.items()], Q(len(z),len(positions))


def check(tags,sets,weights):
    rows = [outputs(tags,z) for z in sets]
    rates = [rate for _,rate in rows]
    f = len(tags)
    common_pairs = common_tris = Q(0)
    gram = [[Q(0) for _ in tags] for _ in tags]
    for joint in product(*(hist for hist,_ in rows)):
        masks = [mask for mask,_ in joint]
        probability = prod(p for _,p in joint)
        values = [prod(1-w[a]+w[a]*mask[a]/rate
                       for w,mask,rate in zip(weights,masks,rates)) for a in range(f)]
        n = sum(all(mask[a] for mask in masks) for a in range(f))
        common_pairs += probability*comb(n,2)
        common_tris += probability*comb(n,3)
        for a,b in product(range(f),repeat=2):
            gram[a][b] += probability*values[a]*values[b]
    def overlap(z, selected):
        return Q(len(set.intersection(*(set(y+v for y in z) for v in selected))),len(z))
    for a,b in product(range(f), repeat=2):
        expected=prod(1+w[a]*w[b]*(overlap(z,[tags[a],tags[b]])/rate-1)
                      for z,rate,w in zip(sets,rates,weights))
        assert gram[a][b]==expected
    for size, moment in [(2,common_pairs),(3,common_tris)]:
        normalized = sum(prod(overlap(z,subset) for z in sets)
                         for subset in combinations(tags,size))
        assert moment == prod(rates)*normalized
    return common_tris


if __name__ == "__main__":
    tags=[1,5,25,125]
    unique_triples(tags)
    # Arbitrary output sets exercise nonzero triple intersections exactly.
    sets=[{r-a for r in rr for a in tags} for rr in [(160,167),(280,295)]]
    w=[[1,Q(1,2),0,1],[0,1,Q(2,3),1]]
    assert check(tags,sets,w)>0
    points=sorted(digits(t,17) for t in range(1,17))
    unique_triples(points)
    sets=[{sum(v) for v in combinations(block,3)} for block in (points[4:10],points[10:])]
    # Use residue-free integer positions; enumerate occupied outputs only
    # and account for empty positions in a single histogram bin.
    check(points[:4],sets,w)
    d=[b-a for a,b in combinations(points,2)]
    counts=Counter(x+y for x in d for y in d)
    assert sum(v*v for v in counts.values())<=6*len(points)**5
    print("Exact joint pair, triangle, fractional covariance and energy checks passed.")
