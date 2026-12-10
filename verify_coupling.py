from fractions import Fraction as F
from itertools import product


def check():
    # Rational surrogate weights (beta=1); the tail comparison is algebraic
    # for every positive beta, as proved in the note.
    frequencies = [F(0), F(1, 16), F(1, 8), F(2), F(9)]
    a = F(1, 16)
    c = (1 + a) / (1 + a / 2) - 1
    constant = 3
    checked = 0
    for k in range(6):
        for masses in product(range(3), repeat=len(frequencies)):
            current = following = tail = sign_lower = F(0)
            for frequency, mass in zip(frequencies, masses):
                t = frequency / 2**k
                weight = 1 / (1 + t)
                current += mass * weight
                following += mass / (1 + t / 2)
                if t > a:
                    tail += mass * weight
                    sign_lower -= constant * mass * weight
                else:
                    sign_lower += F(mass, 2)
            assert c * tail <= following - current
            assert sign_lower >= current / 2 - (constant + F(1, 2)) * (following - current) / c
            checked += 1
    return checked


if __name__ == "__main__":
    print(f"Verified {check()} finite spectral inequalities.")
