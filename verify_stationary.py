from itertools import combinations

from verify import is_b3


def shell_check(points, n, j, depth):
    """Use R=2**n. Multiply every product mass by R."""
    radius = 2**n
    triples = [(b, c - b - a) for a, b, c in combinations(points, 3)]
    underlying = [(b, v) for b, v in triples if 0 < v < radius]
    in_shells = 0
    for k in range(depth):
        factor = 2**k
        # At scale R the middle coordinate is in 2**k J.
        left = sum(radius * factor * 2**j < b < radius * factor * 2**(j+1)
                   for b, v in underlying)
        # At scale R*factor it is in J and the form is below 1/factor.
        larger = radius * factor
        right = sum(larger * 2**j < b < larger * 2**(j+1)
                    and 0 < v * factor < larger for b, v in triples)
        assert left == right
        in_shells += left
    assert in_shells <= len(underlying) <= radius - 1
    return in_shells


if __name__ == "__main__":
    total = 0
    for size in range(13):
        for points in combinations(range(1, 13), size):
            if is_b3(points):
                for n in range(1, 4):
                    total += shell_check(points, n, 0, 3)
    assert total > 0
    print(f"Dyadic identities checked; counted {total} shell triples.")
