from itertools import combinations_with_replacement
from verify_modular_blocks import digits, unique_triples


def check_stage(points, shift, modulus, width):
    def norm(t):
        r = t % modulus
        return min(r, modulus-r)

    slope = next(t for t in range(modulus) if norm(t*shift)>3*width)
    # Choose an intercept with at least the average number of retained points.
    choices = ([n for n in points if (slope*n+offset)%modulus < width]
               for offset in range(modulus))
    kept = max(choices, key=len)
    assert modulus*len(kept) >= width*len(points)
    triples = {sum(t) for t in combinations_with_replacement(kept,3)}
    assert all(v+shift not in triples for v in triples)
    return kept


if __name__ == "__main__":
    points = sorted(digits(t,131) for t in range(1,131))
    result = []
    for j,shift in enumerate((1,2,1,3,2)):
        result += check_stage(points[26*j:26*(j+1)],shift,257,35+j)
    unique_triples(result)
    print(f"Five exact Bohr exclusions verified; union is B3 ({len(result)} points).")
