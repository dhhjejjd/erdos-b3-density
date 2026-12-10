from collections import Counter
from itertools import combinations, combinations_with_replacement

from verify_modular_blocks import digits


def check(points):
    triples = [sum(t) for t in combinations_with_replacement(points, 3)]
    assert len(set(triples)) == len(triples)
    u = len(points)//4
    low, high, tail = points[:u], points[u:2*u], points[2*u:]
    pairs = {x+y for x,y in combinations(tail, 2)}
    diff = {x-y for x in points for y in points}
    mult = Counter(p-q for p in pairs for q in pairs)
    targets = {a+b-c for a in high for b in low for c in low if b != c}
    assert len(targets) == len(high)*u*(u-1)
    hits = 0
    for y in targets:
        load = sum(mult[y-a] for a in high)
        assert load <= len(pairs)
        for a in high:
            h = y-a
            if h > 0 and mult[h] and h not in diff and y not in diff:
                hits += 1
    return hits


if __name__ == "__main__":
    hits = sum(check(sorted(digits(t,p) for t in range(p))) for p in (17, 23, 31, 43))
    assert hits > 0
    print(f"Checked target capacities for four B3 sets; {hits} tagged hits outside A-A.")
