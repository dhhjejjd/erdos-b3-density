from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

from verify_modular_blocks import digits, unique_triples


def same_threshold():
    a = sorted(digits(t,41) for t in range(1,41))
    unique_triples(a)
    f = a[:8]
    rows = []
    for start in (8,24):
        block = a[start:start+16]
        z = {s+u+v for s in block[:8] for u,v in combinations(block[8:],2)}
        rho = Q(len(z),max(f)+max(z)-min(f)-min(z)+1)
        rows.append((z,rho,4))
    ds = [b-a for a,b in combinations(f,2)]
    assert len(ds)==len(set(ds))
    overlaps = [[Q(sum(t+d in z for t in z),len(z)) for d in ds] for z,_,_ in rows]
    lower_mean = (len(f)*prod(r for _,r,_ in rows)-1)/(len(f)-1)
    cap = Q(min(c for _,_,c in rows)-1,len(f)-1)
    for tau in (Q(1,10000),Q(1,100),Q(1,4),Q(3,4)):
        q = Q(sum(min(v)>=tau for v in zip(*overlaps)),len(ds))
        assert max(0,(lower_mean-tau)/(1-tau)) <= q <= min(1,cap/tau)


def occupancy_model():
    f,k=9,4
    outcomes=list(combinations(range(f),k))
    for a,b in combinations(range(f),2):
        c=Q(sum(a in s and b in s for s in outcomes),sum(a in s for s in outcomes))
        assert c==Q(k-1,f-1)


def lift():
    p=503
    base=4*p
    curve=[(t,t*t%p,t**3%p) for t in range(p)]
    roles=[[v for v in curve if all(lo<=x<lo+p//5 for x in v)] for lo in (0,170,340)]
    vectors={tuple(sum(q) for q in zip(*triple)) for triple in product(*roles)}
    assert len(vectors)==prod(map(len,roles))
    def code(v):
        return sum(t*base**i for i,t in enumerate(v))
    codes=set(map(code,vectors))
    group={tuple(t%p for t in v) for v in vectors}
    shifts={tuple(y-x for x,y in zip(u,v)) for u,v in product(vectors,repeat=2)
            if all(abs(x-y)<p//5 for x,y in zip(u,v))}
    tested=0
    for shift in sorted(shifts)[:400]:
        actual=sum(x+code(shift) in codes for x in codes)
        modular=sum(tuple((x+d)%p for x,d in zip(v,shift)) in group for v in group)
        assert actual==modular and actual>0
        tested+=1
    assert tested>1
    return tested


if __name__=="__main__":
    same_threshold()
    occupancy_model()
    print(f"Same-threshold and capacity identities passed; checked {lift()} exact modular lifts.")
