"""Numerical check of the signed Mellin constant for a uniform tag on [1,2]."""
from math import cos, gamma, pi, sin

from scipy.integrate import quad


def real_transform(t):
    if t == 0:
        return 1.0
    return (sin(4 * pi * t) - sin(2 * pi * t)) / (2 * pi * t)


def phase_integral(alpha):
    # At zero integrate the algebraic singularity with a weighted rule.
    low, _ = quad(real_transform, 0, 1, weight="alg", wvar=(alpha - 1, 0))
    # The two oscillatory tails are individually absolutely convergent.
    def sine_tail(frequency):
        value, _ = quad(lambda t: t ** (alpha - 2), 1, float("inf"),
                        weight="sin", wvar=frequency, epsabs=1e-11)
        return value
    return alpha * (low + (sine_tail(4*pi) - sine_tail(2*pi)) / (2*pi))


if __name__ == "__main__":
    for alpha in (0.02, 0.1, 0.25, 1/3, 0.6, 0.9):
        avg = (2 ** (1-alpha) - 1) / (1-alpha)
        expected = gamma(1+alpha) * cos(pi*alpha/2) * avg / (2*pi)**alpha
        actual = phase_integral(alpha)
        assert abs(actual - expected) < 1e-9 and actual > 0
        print(f"alpha={alpha:.4f}  integral={actual:.9f}  error={abs(actual-expected):.2g}")
