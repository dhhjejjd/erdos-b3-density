from collections import defaultdict
from itertools import combinations

from verify_modular_blocks import digits, unique_triples


def check(prime):
    points = sorted(digits(t, prime) for t in range(1, prime))
    unique_triples(points)
    cut = len(points)//3
    old = points[:cut]
    outer = points[cut:]
    s = outer[:len(outer)//2]
    t = outer[len(s):]
    triples = {a+v+w:(a,v,w) for a in s for v,w in combinations(t,2)}
    assert len(triples) == len(s)*len(t)*(len(t)-1)//2
    outputs = defaultdict(list)
    for b in old:
        for z, support in triples.items():
            outputs[b+z].append(support)
    assert sum(map(len,outputs.values())) == len(old)*len(triples)
    for supports in outputs.values():
        assert len({v for support in supports for v in support}) == 3*len(supports)
    maximum = max(map(len,outputs.values()))
    assert maximum <= min(len(old),len(s),len(t)//2)
    return sum(len(supports)>=2 for supports in outputs.values()), maximum


if __name__ == "__main__":
    for p in (23,41,59):
        shared, maximum = check(p)
        assert shared > 0
        print(f"p={p}: {shared} shared outputs; maximum occupancy {maximum}")
