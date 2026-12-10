from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt


def multiply(p, q):
    out = defaultdict(Q)
    for i, x in p.items():
        for j, y in q.items():
            out[i+j] += x*y
    return dict(out)


def check(stages=6):
    product = {0: Q(1)}
    centered = defaultdict(Q)
    expected_variance = Q(0)
    for j in range(1, stages+1):
        a = Q(1, 2+isqrt(j))
        n = 8**j
        product = multiply(product, {0: Q(1), n: -a/2, -n: -a/2})
        centered[n] += a/2
        centered[-n] += a/2
        centered[0] += a*a/2
        expected_variance += a*a*(Q(1, 2)-a*a/4)
        assert product[0] == 1
        assert sum(v*product.get(-i, 0) for i, v in centered.items()) == 0
        square = multiply(centered, centered)
        assert sum(v*product.get(-i, 0) for i, v in square.items()) == expected_variance
    print(f"Exact tilted means and variances verified through {stages} stages.")


if __name__ == "__main__":
    check()
