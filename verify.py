from fractions import Fraction
from itertools import combinations, combinations_with_replacement


def is_b3(points):
    sums = [sum(t) for t in combinations_with_replacement(points, 3)]
    return len(set(sums)) == len(sums)


def check_injectivity():
    checked = 0
    for size in range(12):
        for points in combinations(range(1, 12), size):
            if not is_b3(points):
                continue
            values = [c - b - a for a, b, c in combinations(points, 3)]
            assert len(values) == len(set(values)), points
            for scale in range(1, 12):
                assert sum(0 < v < scale for v in values) <= scale - 1
            checked += 1
    return checked


def check_overlap():
    # For S=(1, 2), x=1/8 the overlap at shift t equals 1-t.
    x = Fraction(1, 8)
    for k in range(3, 24):
        epsilon = Fraction(1, 2**k)
        integral = epsilon * (1 - x - epsilon / 2)
        assert 2**k * integral >= Fraction(1, 2)


if __name__ == "__main__":
    check_overlap()
    print(f"Checked injectivity on {check_injectivity()} B3 sets.")
