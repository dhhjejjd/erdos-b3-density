from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod
from verify_modular_blocks import digits, unique_triples


def histogram(tags, block):
    split = len(block)//2
    triples = {a+v+w:(a,v,w) for a in block[:split]
               for v,w in combinations(block[split:],2)}
    assert len(triples) == split*len(block[split:])*(len(block[split:])-1)//2
    outputs = {}
    for i,b in enumerate(tags):
        for z in triples:
            outputs[b+z] = outputs.get(b+z,0) | (1<<i)
    for r,mask in outputs.items():
        vertices = [v for i,b in enumerate(tags) if mask & (1<<i) for v in triples[r-b]]
        assert len(vertices) == len(set(vertices))
    length = max(tags)+max(triples)-min(tags)-min(triples)+1
    hist = Counter(outputs.values())
    hist[0] += length-len(outputs)
    return hist, Fraction(len(triples),length)


if __name__ == "__main__":
    points = sorted(digits(t,101) for t in range(1,101))
    unique_triples(points)
    tags = points[:10]
    hist = Counter({(1<<len(tags))-1:1})
    rates = []
    for start in (10,40,70):
        next_hist,rate = histogram(tags,points[start:start+30])
        rates.append(rate)
        joined = Counter()
        for a,v in hist.items():
            for b,w in next_hist.items():
                joined[a & b] += v*w
        hist = joined
    actual = Fraction(sum(k.bit_count()*v for k,v in hist.items()),sum(hist.values()))
    assert actual == len(tags)*prod(rates)
    print("Exact product identity verified; largest common tag set:",
          max(k.bit_count() for k,v in hist.items() if v))
