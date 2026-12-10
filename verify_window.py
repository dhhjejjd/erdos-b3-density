"""Exact target/negative-pair incidence and overlapping-grid checks."""
from collections import Counter
from itertools import combinations

from verify_modular_blocks import digits, unique_triples


def examine(prime):
    assert prime % 3 == 2
    base = 3 * prime
    H = prime * base**2 // 4
    points = sorted(digits(t, prime) for t in range(1, prime))
    small = [v for v in points if v <= H]
    split = len(small)//2
    U, S = small[:split], small[-split:]
    T = [v for v in points if H < v <= 2*H]
    m = len(T)
    unique_triples(points)
    pairs = {x+z:(x,z) for x,z in combinations(T,2)}
    owner = {a+p:(a,p) for a in S for p in pairs}
    assert len(owner) == len(S)*len(pairs)
    targets = {a+b-c:a for a in S for b in U for c in U if b != c}
    assert len(targets) == len(S)*len(U)*(len(U)-1)
    original = {x-z for x in points for z in points}
    # Two overlapping subblocks of T, specified by their endpoints in sorted order.
    windows = [set(T[:(2*m+2)//3]), set(T[m//3:])]
    members = {p:{i for i,B in enumerate(windows) if x in B and z in B}
               for p,(x,z) in pairs.items()}
    col = {q:[] for q in pairs}
    maximum = weighted = 0
    for y, ap in targets.items():
        count = repeated = capacity = 0
        for q in pairs:
            if y+q not in owner:
                continue
            a,p = owner[y+q]
            assert a != ap
            count += 1
            repeated += len(members[q] & members[p])
            capacity += len(members[q])
            if y not in original and y>a:
                col[q].append(y)
        assert repeated <= capacity
        assert count <= min(len(pairs), (len(S)-1)*(m//2))
        maximum = max(maximum, count)
        weighted += repeated
    codegree = Counter(pair for ys in col.values() for pair in combinations(sorted(ys),2))
    return H,len(S),m,len(pairs),maximum,max(map(len,col.values())),max(codegree.values(),default=0),weighted


if __name__ == "__main__":
    print("p H s m M max_row max_positive_targets_per_q max_codegree grid_hits")
    for p in (47,83,131):
        print(p, *examine(p))
