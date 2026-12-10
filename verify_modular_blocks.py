from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod


def digits(t, p):
    base = 3 * p
    return t + base * (t*t % p) + base**2 * (t**3 % p)


def unique_triples(points, modulus=None):
    sums = [sum(s) for s in combinations_with_replacement(points, 3)]
    if modulus is not None:
        sums = [s % modulus for s in sums]
    assert len(set(sums)) == len(sums)


def insert(old, primes, p, cells, previous_scale):
    upper = max([1, 3*previous_scale+1, *old])
    q = prod(primes)
    # (Q-1)/2 satisfies all the requested odd-modulus classes.
    r = (3*upper//q+1)*q + (q-1)//2
    stride = ((3*r+3*upper)//q+1)*q
    modulus = (3*p)**3
    residues = [digits(t, p) for t in range(p)]
    unique_triples(residues, modulus)
    scale = stride*modulus*cells
    block = [r + stride*(b+modulus*(cells + (t*t % cells)))
             for t, b in enumerate(residues)]
    assert all(scale < n < 2*scale for n in block)
    assert all(n % s == (s-1)//2 for n in block for s in primes)
    unique_triples(old + block)
    return old + block, scale


if __name__ == "__main__":
    points, scale = [1, 3], 0
    for i, p in enumerate([5, 7, 11], start=1):
        points, scale = insert(points, [3, 5, 7][:i], p, i+2, scale)
    for p in (5, 7, 11):
        sample = [digits(t, p) for t in range(p)]
        limit = max(sample)
        for q in (3, 11, limit, 3*limit+1):
            counts = Counter((a+b+c) % q for a,b,c in product(sample, repeat=3))
            assert max(counts.values()) <= 6*((3*limit+q-1)//q)
            assert q*sum(v*v for v in counts.values()) <= 6*q*((3*limit+q-1)//q)*p**3
    print(f"Verified all triple sums of {len(points)} points and the residue bounds.")
