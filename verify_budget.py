from fractions import Fraction
from itertools import combinations
from math import expm1, log, log1p, log2

from verify import is_b3


def check_signed_strips():
    count = 0
    for size in range(16):
        for points in combinations(range(1, 16), size):
            if not is_b3(points):
                continue
            values = [c - b - a for a, b, c in combinations(points, 3)]
            assert len(values) == len(set(values))
            for radius in range(1, 16):
                assert sum(abs(v) < radius for v in values) <= 2 * radius - 1
            count += 1
    return count


if __name__ == "__main__":
    a = Fraction(1, 16)
    ratio = (1 + a) / (1 + a/2)
    assert ratio == Fraction(34, 33)
    for j in range(1, 501):
        t = a * j
        assert (1 + t) / (1 + t/2) >= ratio
    beta = 0.25
    gain = expm1(beta * log(float(ratio))) / 5
    deficit = 0.5 * log1p(gain) / log(2)
    assert 0 < deficit < 1 - beta
    print(f"{check_signed_strips()} B3 sets; d <= {1-deficit:.10f}")
