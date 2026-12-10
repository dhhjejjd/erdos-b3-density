from collections import Counter
from itertools import combinations, combinations_with_replacement


def differences(values):
    return Counter(x-y for x in values for y in values)


def is_b3(values):
    sums = [sum(t) for t in combinations_with_replacement(values, 3)]
    return len(sums) == len(set(sums))


def check_block(points, test):
    pairs = {x+y for x, y in combinations(points, 2)}
    m, n, size = len(points), len(test), len(pairs)
    assert 2*size == m*(m-1)
    rp, rb = differences(pairs), differences(test)
    original = differences(points)
    for d, count in rp.items():
        if d:
            assert count == m-2 if d in original else 2*count <= m
    translates = Counter(p+b for p in pairs for b in test)
    off = sum(rb[d]*count for d, count in rp.items() if d)
    assert off+size*n == sum(v*v for v in translates.values())
    assert (off+size*n)*len(translates) >= (size*n)**2


if __name__ == "__main__":
    tested = 0
    for m in range(2, 16):
        for points in combinations(range(1, 16), m):
            if is_b3(points):
                check_block(points, [0, 1, 4, 9, 10])
                tested += 1
    blocks = []
    for j in range(10):
        w = 10**(3*j+1)
        blocks.append([w, 10*w, 100*w, 109*w-1])
    joined = sum(blocks, [])
    assert is_b3(joined)
    assert 1 not in differences(joined)
    assert all(b[1]+b[2]-b[0]-b[3] == 1 for b in blocks)
    print(f"Checked {tested} finite B3 blocks and all triple sums on {len(joined)} example points.")

    # Test the positive lower bound where its size hypothesis actually holds.
    from verify_modular_blocks import digits
    points = [digits(t, 11) for t in range(11)]
    X = max(points)-min(points)
    # Even integers in [1,X] form a rational Bohr cell.
    n = X//2
    pair_sums = [a+b for a,b in combinations(points, 2)]
    hits = sum(max(0, n-abs(d)//2) for d in differences(pair_sums) if d and d%2 == 0)
    assert n*len(points)**2 >= 32*X
    assert 128*X*hits >= len(points)**3*n*n
    print(f"Nonvacuous Bohr-cell test: {hits} ordered pairs, test size {n}.")
