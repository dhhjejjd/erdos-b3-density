from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from sympy import Matrix
from verify_modular_blocks import unique_triples


def construct(p=1009, centers=(2,7)):
    omega = next(t for t in range(p) if t*t % p == p-1)
    params, used = [], set()
    f = p//(4*(1+3*len(centers))**2)
    for t in range(p):
        images = [t] + [(c+(t-c)*pow(omega,k,p)) % p
                        for c in centers for k in (1,2,3)]
        if len(set(images)) == len(images) and used.isdisjoint(images):
            params.append(images)
            used.update(images)
            if len(params) == f:
                break
    assert len(params) == f
    unused = iter(sorted(set(range(p))-used))
    B = 1 << (20*p-1).bit_length()
    H0 = 8*B**3
    def low(x):
        return [pow(x,l,p) for l in (1,2,3)]
    def pack(v,high):
        assert all(0 <= n < 6*p for n in v)
        return 1+2*(high+sum(n*B**l for l,n in enumerate(v)))
    H = 2*H0
    old = [pack(low(row[0]),H0//2) for row in params]
    blocks, outputs = [], []
    for i,c in enumerate(centers):
        block, totals = [], []
        for b,row in zip(old,params):
            xs = row[1+3*i:4+3*i]
            ds = [low(x) for x in xs]
            for l in range(3):
                adjust = 4*p+(4*pow(c,l+1,p))%p-low(row[0])[l]-sum(v[l] for v in ds)
                assert adjust >= 0 and adjust % p == 0
                ds[0][l] += adjust
            partners = [pack(v,2**i*H0+h*B**3) for v,h in zip(ds,(0,2,3))]
            block += partners+[pack(low(next(unused)),2**i*H0+B**3)]
            totals.append(b+sum(partners))
        assert len(set(totals)) == 1
        assert all(2**i*H < v <= 2**(i+1)*H for v in block)
        blocks.append(sorted(block))
        outputs.append(totals[0])
    return old,blocks,outputs


def check():
    old,blocks,outputs = construct()
    unique_triples(old+sum(blocks,[]))
    histograms = []
    for i,(block,r) in enumerate(zip(blocks,outputs)):
        half = len(block)//2
        zs = {x+y+z for x in block[:half] for y,z in combinations(block[half:],2)}
        assert all(r-a in zs for a in old)
        active = set(range(len(old))) - {i}
        counts = Counter()
        support = {a+z for a in old for z in zs}
        for value in support:
            mask = sum(1<<j for j,a in enumerate(old)
                       if j not in active or value-a in zs)
            counts[mask] += 1
        length = max(support)-min(support)+1
        counts[1<<i] += length-len(support)
        histograms.append(counts)
    combined = Counter()
    for (x,v),(y,w) in product(*[d.items() for d in histograms]):
        combined[x & y] += v*w
    f = len(old)
    total = sum(combined.values())
    def prob(indices):
        mask = sum(1<<j for j in indices)
        return Q(sum(v for x,v in combined.items() if x & mask == mask),total)
    # Congruence avoids square roots in testing the normalized matrix bound.
    prices = [j+1 for j in range(f)]
    limit = sum(prices)  # full reservoir feasible for these rows
    mat = Matrix(f,f,lambda i,j:(limit*prob([i])/prices[i] if i==j else 0)
                 -prob({i,j}))
    for size in range(1,f+1):
        for subset in combinations(range(f),size):
            assert mat.extract(subset,subset).det()>=0
    print(f"{f} original tags, {len(blocks)} rows, all {f*(f-1)//2} positive differences supported; exact PSD checks passed.")
    # Check a genuine order-three extension bound with full row participation.
    block=blocks[0]; half=len(block)//2
    zs={x+y+z for x in block[:half] for y,z in combinations(block[half:],2)}
    shifts=[{a+z for z in zs} for a in old]
    for subset in combinations(range(f),3):
        shared=set.intersection(*(shifts[i] for i in subset))
        assert sum(len(shared & shifts[i]) for i in range(f) if i not in subset) <= (half//2-3)*len(shared)


if __name__=="__main__":
    check()
