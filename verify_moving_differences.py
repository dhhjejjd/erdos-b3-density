from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb

from verify_modular_blocks import digits, unique_triples


def positive(points):
    return {b-a for a,b in combinations(sorted(points), 2)}


def check_sets(points):
    F, G, T = set(points[:9]), set(points[4:14]), points[10:]
    D = positive(F)
    assert D & positive(G) == positive(F & G)
    assert len(D) == comb(len(F),2)
    assert sum(d+e in D for d,e in combinations(D,2)) == comb(len(F),3)
    assert not any(2*d in D for d in D)
    Z = {sum(t) for t in combinations(T,3)}
    z = len(Z)
    assert z == comb(len(T),3)
    loads = Counter(a+t for a in F for t in Z)
    correlations = [sum(t+d in Z for t in Z) for d in D]
    k = sum(v>0 for v in correlations)
    assert sum(comb(v,2) for v in loads.values()) == sum(correlations)
    length = max(loads)-min(loads)+1
    assert 2*k*length >= len(F)*(len(F)*z-length)
    print(f"p={len(points)+1}, f={len(F)}, surviving positive differences={k}/{len(D)}")


def finite_filter():
    shifts = [1,3,11,20]
    q, width = 257, 9
    norm = lambda x:min(x%q,(-x)%q)
    slope = next(t for t in range(q) if min(norm(t*d) for d in shifts)>3*width)
    points = sorted(digits(i,23) for i in range(1,23))
    kept = max(([x for x in points if (x*slope+b)%q<width] for b in range(q)),key=len)
    assert len(kept)*q >= width*len(points)
    triples = {sum(t) for t in combinations_with_replacement(kept,3)}
    assert all(t+d not in triples for d in shifts for t in triples)
    print(f"One modular mask excluded {len(shifts)} shifts.")


if __name__ == "__main__":
    for p in (23,31,43):
        pts = sorted(digits(i,p) for i in range(1,p))
        unique_triples(pts)
        check_sets(pts)
    finite_filter()

    # Same slope on an old pool and two disjoint outer blocks of a B3 set.
    from fractions import Fraction
    k, modulus = 16, 10007
    pool = sorted(digits(t,5003) for t in range(1,5003))
    F, blocks = pool[:600], (pool[600:2800],pool[2800:])
    assert Fraction(k*k,len(F))+24*k*sum(Fraction(1,len(B)) for B in blocks)<1
    for slope in range(1,modulus):
        phase = lambda x:(x*slope)%modulus
        residues = [phase(x) for x in F]
        occupancy = Counter(t*k//modulus for t in residues)
        kept = [[x for x in B if 6*k*phase(x)<modulus] for B in blocks]
        if max(occupancy.values())*k<=2*len(F) and all(12*k*len(C)>=len(B) for C,B in zip(kept,blocks)):
            break
    else:
        raise AssertionError("No witness in deterministic search")
    close = lambda a,b:2*k*min((a-b)%modulus,(b-a)%modulus)<modulus
    assert all(k*sum(close(a,b) for b in residues)<=4*len(F) for a in residues)
    assert k*sum(close(a,b) for a,b in combinations(residues,2))<=2*len(F)**2
    print("Turnover witness:",len(F),"old tags, kept",*[len(B) for B in kept])
