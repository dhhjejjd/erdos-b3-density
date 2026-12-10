from collections import Counter
from itertools import combinations, product

from verify import is_b3


def check(points):
    ordinary = Counter()
    mixed = Counter()
    removed = 0
    for a, b, c in product(points, repeat=3):
        ordinary[a + b + c] += 1
        if c in (a, b):
            removed += 1
        else:
            mixed[a + b - c] += 1
    m = len(points)
    assert removed == 2 * m**2 - m
    assert max(ordinary.values(), default=0) <= 6
    assert max(mixed.values(), default=0) <= 2
    differences = Counter(a - b for a, b in product(points, repeat=2))
    assert sum(differences.values()) == m**2
    assert max(differences.values(), default=0) <= m


if __name__ == "__main__":
    count = 0
    for size in range(16):
        for points in combinations(range(1, 16), size):
            if is_b3(points):
                check(points)
                count += 1
    print(f"Checked signed and ordinary multiplicities on {count} B3 sets.")
